#!/usr/bin/env python3
r"""Paragraph-by-paragraph review of proposed edits to a LaTeX file.

  python3 thesis/review/review.py blocks <file.tex>
      Print the block segmentation (ids, line ranges, first line) and the
      file hash. Used when writing a proposals file.

  python3 thesis/review/review.py serve <name|proposals-file> [--port 8765]
      Open the review UI. <name> resolves to thesis/review/proposals/<name>.txt.
      Decisions are saved next to it as <name>.decisions.json.
      Mermaid blocks (\begin{mermaid}{name} ... \end{mermaid}) are drawn below each card
      with mermaid.js (from a CDN) and thesis/mermaid/config.json, the config of the PDF build.

Proposals file format (plain text, LaTeX written verbatim, no escaping):

    source: thesis/latex/editaveis/methodology.tex
    sha: <hash printed by `blocks`>

    === P1 | B05 | modify
    >>> why
    Reason for the change.
    >>> text
    New LaTeX for block B05.

    === P2 | after B05 | add        (or: before B05)
    >>> why
    ...
    >>> text
    ...

    === P3 | B09 | remove
    >>> why
    ...
"""
import argparse
import difflib
import hashlib
import json
import os
import re
import sys
import threading
import time
import webbrowser
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
MERMAID_CONFIG = HERE.parent / "mermaid" / "config.json"  # same config as the PDF rendering
LIST_ENVS = ("enumerate", "itemize", "description")
HEADING = re.compile(r"\\(chapter|section|subsection|subsubsection)\*?(?:\[[^\]]*\])?\{([^}]*)\}")


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()[:12]


def strip_comment(line):
    return re.sub(r"(?<!\\)%.*", "", line)


# ---------------------------------------------------------------- segmenting

def segment(text):
    """Split into blocks at blank lines and before every non-first top-level \\item.

    Returns (prefix, blocks, trailing) such that
    prefix + sum(b.text + b.sep) == text, with the last block's sep == trailing.
    """
    lines = text.split("\n")
    ranges, cur = [], None
    stack = []  # one entry per open list env: has its first \item been seen?
    for i, line in enumerate(lines):
        s = line.strip()
        if not s:
            if cur is not None:
                ranges.append((cur, i))
                cur = None
            continue
        code = strip_comment(line)
        if s.startswith("\\item") and len(stack) == 1:
            if stack[-1] and cur is not None:
                ranges.append((cur, i))
                cur = None
            stack[-1] = True
        if cur is None:
            cur = i
        for m in re.finditer(r"\\(begin|end)\{(\w+)\}", code):
            if m.group(2) in LIST_ENVS:
                if m.group(1) == "begin":
                    stack.append(False)
                elif stack:
                    stack.pop()
    if cur is not None:
        ranges.append((cur, len(lines)))

    if not ranges:
        return text, [], ""
    prefix = "\n".join(lines[: ranges[0][0]] + [""]) if ranges[0][0] > 0 else ""
    blocks, context = [], ""
    width = max(2, len(str(len(ranges))))
    for k, (s, e) in enumerate(ranges):
        nxt = ranges[k + 1][0] if k + 1 < len(ranges) else None
        body = "\n".join(lines[s:e])
        sep = "\n".join([""] + lines[e:nxt] + ([""] if nxt is not None else []))
        h = HEADING.search(body)
        if h:
            context = h.group(2)
        blocks.append({
            "id": f"B{k + 1:0{width}d}",
            "start": s + 1,
            "end": e,
            "text": body,
            "sep": sep,
            "context": context,
        })
    trailing = blocks[-1]["sep"]
    assert prefix + "".join(b["text"] + b["sep"] for b in blocks) == text, "segmentation is not lossless"
    return prefix, blocks, trailing


# ---------------------------------------------------------------- proposals

PROP_HDR = re.compile(r"^===\s*(P\w+)\s*\|\s*(.+?)\s*\|\s*(modify|remove|add)\s*$")


def parse_proposals(path):
    meta, props, cur, section = {}, [], None, None
    for raw in path.read_text().split("\n"):
        m = PROP_HDR.match(raw)
        if m:
            target = m.group(2).split()
            where, block = (target[0], target[1]) if len(target) == 2 else ("at", target[0])
            cur = {"id": m.group(1), "where": where, "block": block, "action": m.group(3),
                   "why": [], "text": []}
            props.append(cur)
            section = None
            continue
        if cur is None:
            mm = re.match(r"^(\w+):\s*(.*)$", raw)
            if mm:
                meta[mm.group(1)] = mm.group(2).strip()
            continue
        if raw.startswith(">>> "):
            section = raw[4:].strip()
            continue
        if section in ("why", "text"):
            cur[section].append(raw)
    for p in props:
        for k in ("why", "text"):
            p[k] = "\n".join(p[k]).strip("\n")
        p["hash"] = sha(p["action"] + p["where"] + p["block"] + p["text"])
    return meta, props


class Session:
    def __init__(self, proposals_path):
        self.ppath = proposals_path
        self.dpath = proposals_path.with_suffix(".decisions.json")
        self.lock = threading.Lock()

    def load_decisions(self):
        if self.dpath.exists():
            return json.loads(self.dpath.read_text())
        return {"decisions": {}}

    def save_decisions(self, data):
        tmp = self.dpath.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False))
        os.replace(tmp, self.dpath)

    def source_path(self, meta):
        p = Path(meta["source"])
        return p if p.is_absolute() else REPO / p

    def state(self):
        meta, props = parse_proposals(self.ppath)
        src = self.source_path(meta)
        text = src.read_text()
        prefix, blocks, _ = segment(text)
        data = self.load_decisions()
        dec = data["decisions"]
        ids = {b["id"] for b in blocks}
        problems = [f"{p['id']}: unknown block {p['block']}" for p in props if p["block"] not in ids]
        for p in props:
            d = dec.get(p["id"])
            if d and d.get("phash") != p["hash"]:
                # proposal was revised after the decision: back to pending, keep the note as history
                p["previous"] = {"status": d.get("status"), "note": d.get("note", "")}
                dec.pop(p["id"])
        return {
            "name": self.ppath.stem,
            "source": meta.get("source"),
            "sha_expected": meta.get("sha"),
            "sha_actual": sha(text),
            "applied": data.get("applied"),
            "prefix": prefix,
            "blocks": blocks,
            "proposals": props,
            "decisions": dec,
            "problems": problems,
        }

    def build(self, st):
        dec = st["decisions"]
        mod, before, after = {}, defaultdict(list), defaultdict(list)
        for p in st["proposals"]:
            if p["action"] == "add":
                (before if p["where"] == "before" else after)[p["block"]].append(p)
            else:
                mod[p["block"]] = p

        def added(p):
            d = dec.get(p["id"], {})
            if d.get("status") == "accepted":
                return p["text"] + "\n\n"
            if d.get("status") == "edited" and d.get("text", "").strip():
                return d["text"].rstrip("\n") + "\n\n"
            return ""

        out = st["prefix"]
        blocks = st["blocks"]
        for i, b in enumerate(blocks):
            out += "".join(added(p) for p in before[b["id"]])
            final = b["text"]
            p = mod.get(b["id"])
            d = dec.get(p["id"], {}) if p else {}
            own = dec.get(b["id"], {})
            if d.get("status") == "accepted":
                final = None if p["action"] == "remove" else p["text"]
            elif d.get("status") == "edited":
                final = d.get("text", "")
            elif own.get("status") == "edited":
                final = own.get("text", "")
            last = i == len(blocks) - 1
            if final is not None and final.strip():
                out += final.rstrip("\n") + b["sep"]
            elif last:
                out += b["sep"]
            out += "".join(added(p) for p in after[b["id"]])
        return out

    def set_decision(self, body):
        with self.lock:
            st = self.state()
            data = self.load_decisions()
            dec = data["decisions"]
            key = body["id"]
            phash = next((p["hash"] for p in st["proposals"] if p["id"] == key), None)
            status = body.get("status", "pending")
            note = body.get("note", "")
            if status == "pending" and not note:
                dec.pop(key, None)
            else:
                dec[key] = {"status": status, "text": body.get("text", ""), "note": note,
                            "phash": phash, "updated": time.strftime("%Y-%m-%d %H:%M:%S")}
            self.save_decisions(data)

    def preview(self):
        st = self.state()
        src = self.source_path({"source": st["source"]})
        new = self.build(st)
        old = src.read_text()
        diff = difflib.unified_diff(old.splitlines(), new.splitlines(),
                                    fromfile="current", tofile="after review", lineterm="", n=1)
        return {"diff": "\n".join(diff), "changed": old != new}

    def apply(self):
        with self.lock:
            st = self.state()
            if st["sha_expected"] and st["sha_expected"] != st["sha_actual"]:
                return {"ok": False, "error": "The .tex file changed since these proposals were written; not overwriting it."}
            src = self.source_path({"source": st["source"]})
            new = self.build(st)
            src.write_text(new)
            data = self.load_decisions()
            data["applied"] = {"at": time.strftime("%Y-%m-%d %H:%M:%S"), "sha": sha(new)}
            self.save_decisions(data)
            return {"ok": True, "path": str(src)}


# ---------------------------------------------------------------- server

def make_handler(session):
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def send(self, code, payload, ctype="application/json"):
            body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            try:
                if self.path == "/":
                    self.send(200, (HERE / "review.html").read_bytes(), "text/html; charset=utf-8")
                elif self.path == "/api/state":
                    self.send(200, session.state())
                elif self.path == "/api/preview":
                    self.send(200, session.preview())
                elif self.path.startswith("/fonts/") and (HERE / self.path.lstrip("/")).is_file() \
                        and (HERE / self.path.lstrip("/")).resolve().parent == HERE / "fonts":
                    self.send(200, (HERE / self.path.lstrip("/")).read_bytes(), "font/otf")
                elif self.path == "/mermaid-config.json":
                    cfg = MERMAID_CONFIG.read_bytes() if MERMAID_CONFIG.exists() else b"{}"
                    self.send(200, cfg)
                else:
                    self.send(404, {"error": "not found"})
            except Exception as e:  # surface errors in the UI instead of a dead page
                self.send(500, {"error": f"{type(e).__name__}: {e}"})

        def do_POST(self):
            try:
                n = int(self.headers.get("Content-Length", 0))
                body = json.loads(self.rfile.read(n) or b"{}")
                if self.path == "/api/decision":
                    session.set_decision(body)
                    self.send(200, {"ok": True})
                elif self.path == "/api/apply":
                    self.send(200, session.apply())
                else:
                    self.send(404, {"error": "not found"})
            except Exception as e:
                self.send(500, {"error": f"{type(e).__name__}: {e}"})

    return H


def resolve_proposals(arg):
    p = Path(arg)
    if p.exists():
        return p.resolve()
    p = HERE / "proposals" / f"{arg}.txt"
    if p.exists():
        return p
    sys.exit(f"No proposals file found for {arg!r} (looked for {p})")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("blocks")
    b.add_argument("tex")
    s = sub.add_parser("serve")
    s.add_argument("name")
    s.add_argument("--port", type=int, default=8765)
    s.add_argument("--no-open", action="store_true")
    a = ap.parse_args()

    if a.cmd == "blocks":
        text = Path(a.tex).read_text()
        _, blocks, _ = segment(text)
        print(f"sha: {sha(text)}")
        for blk in blocks:
            first = blk["text"].split("\n")[0].strip()
            print(f"{blk['id']}  L{blk['start']}-{blk['end']}  {first[:90]}")
        return

    session = Session(resolve_proposals(a.name))
    session.state()  # fail fast on a broken proposals file
    srv = ThreadingHTTPServer(("127.0.0.1", a.port), make_handler(session))
    url = f"http://127.0.0.1:{a.port}/"
    print(f"Reviewing {session.ppath.name} at {url}  (Ctrl+C to stop)")
    if not a.no_open:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
