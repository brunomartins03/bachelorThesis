"""Unpacking of arXiv source files and detection of the main TeX file.

What arXiv serves as "source" depends on what the author uploaded: a
(gzipped) tarball for multi-file submissions, a single gzipped TeX file, or
the PDF itself when there is no TeX at all. The file is untrusted input, so
its format is read from its content and tarballs are extracted defensively.
"""

from __future__ import annotations

import gzip
import logging
import os
import re
import shutil
import tarfile
import zlib
from pathlib import Path
from typing import Literal

log = logging.getLogger(__name__)

SourceFormat = Literal["tar", "tex", "pdf", "other"]
# The formats that contain TeX.
TEX_FORMATS: tuple[SourceFormat, ...] = ("tar", "tex")

MAX_UNPACKED_BYTES = 500 * 1024 * 1024
SINGLE_FILE_NAME = "main.tex"

_GZIP_MAGIC = b"\x1f\x8b"
_NOT_TEX_PREFIXES = (b"%!ps", b"<!doctype", b"<html", b"<?xml")
_DOCUMENT_CLASS = re.compile(rb"^[^%\n]*\\document(?:class|style)\b", re.MULTILINE)
_BEGIN_DOCUMENT = re.compile(rb"^[^%\n]*\\begin\s*\{document\}", re.MULTILINE)


class SourceError(Exception):
    """The source file is corrupt or unreasonably large."""


def _extract_tar(archive: Path, dest: Path, max_bytes: int) -> None:
    total = 0
    with tarfile.open(archive) as tar:
        for member in tar:
            total += member.size
            if total > max_bytes:
                raise SourceError(f"{archive.name} unpacks to more than {max_bytes} bytes")
            try:
                # The "data" filter refuses paths and links that leave ``dest``,
                # device files, and strips setuid bits and ownership.
                tar.extract(member, dest, filter="data")
            except tarfile.FilterError as exc:
                log.warning("Skipped unsafe member of %s: %s", archive.name, exc)


def _read_single_file(path: Path, max_bytes: int) -> bytes:
    with path.open("rb") as f:
        gzipped = f.read(2) == _GZIP_MAGIC
    opener = gzip.open if gzipped else open
    with opener(path, "rb") as f:
        data: bytes = f.read(max_bytes + 1)
    if len(data) > max_bytes:
        raise SourceError(f"{path.name} unpacks to more than {max_bytes} bytes")
    return data


def _sniff(data: bytes) -> SourceFormat:
    head = data[:8192]
    if head.startswith(b"%PDF"):
        return "pdf"
    if b"\0" in head or head.lstrip().lower().startswith(_NOT_TEX_PREFIXES):
        return "other"
    return "tex"


def unpack(archive: Path, dest: Path, *, max_bytes: int = MAX_UNPACKED_BYTES) -> SourceFormat:
    """Unpack a downloaded source file into ``dest`` and return its format.

    A tarball is extracted as-is; a single TeX file is written as
    ``dest/main.tex``. For ``"pdf"`` and ``"other"`` there is no TeX to unpack
    and ``dest`` is not created. An existing ``dest`` is replaced.

    Raises:
        SourceError: the file is corrupt or exceeds ``max_bytes`` unpacked.
    """
    part = dest.with_name(dest.name + ".part")
    shutil.rmtree(dest, ignore_errors=True)
    shutil.rmtree(part, ignore_errors=True)
    try:
        fmt: SourceFormat
        if tarfile.is_tarfile(archive):
            part.mkdir(parents=True)
            _extract_tar(archive, part, max_bytes)
            fmt = "tar"
        else:
            data = _read_single_file(archive, max_bytes)
            fmt = _sniff(data)
            if fmt == "tex":
                part.mkdir(parents=True)
                (part / SINGLE_FILE_NAME).write_bytes(data)
        if part.exists():
            os.replace(part, dest)
        return fmt
    except (tarfile.TarError, gzip.BadGzipFile, EOFError, zlib.error) as exc:
        raise SourceError(f"Corrupt source file {archive.name}: {exc}") from exc
    finally:
        shutil.rmtree(part, ignore_errors=True)


def find_main_tex(root: Path) -> str | None:
    """Path, relative to ``root``, of the TeX file that the others are included from.

    That is the file declaring a document class; among several, one with a
    document body wins, then the largest. A lone ``.tex`` file without a
    document class (plain TeX) is also accepted. Returns ``None`` when there
    is no clear candidate.
    """
    contents = {
        path: path.read_bytes()
        for path in sorted(root.rglob("*"))
        if path.suffix.lower() == ".tex" and path.is_file() and not path.is_symlink()
    }
    candidates = [p for p, text in contents.items() if _DOCUMENT_CLASS.search(text)]
    if not candidates:
        return next(iter(contents)).relative_to(root).as_posix() if len(contents) == 1 else None
    with_body = [p for p in candidates if _BEGIN_DOCUMENT.search(contents[p])]
    main = max(with_body or candidates, key=lambda p: len(contents[p]))
    return main.relative_to(root).as_posix()
