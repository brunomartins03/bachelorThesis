# arxiv-scraper: implementation plan

Status: **implemented**. Section 10 lists where the code departs from this plan.

## 1. Goal

A command-line tool and importable package that, for any selection of arXiv
papers, fetches:

1. the **metadata** (everything arXiv exposes),
2. the **PDF**,
3. the **LaTeX source** (the e-print archive, extracted).

Math is the first use case, but nothing in the code is math-specific: the
selection is a parameter (categories, dates, free query, or explicit ids).

It follows the conventions of the sibling `codes/unb_scraper` package (uv,
`src/` layout, frozen dataclasses, resumable JSONL log, ruff, strict mypy,
pytest with `responses`), so both scrapers read and behave the same way.

## 2. arXiv access: facts the design depends on

Endpoints (all three probed on 2026-10-13 and working):

| Need | Endpoint | Notes |
|---|---|---|
| Search and metadata | `https://export.arxiv.org/api/query` | Atom XML. Query by category, date range, author, title, free text, or `id_list`. Pages of up to 2000. |
| Full metadata, bulk harvest | `https://oaipmh.arxiv.org/oai` | OAI-PMH. Sets per archive/category (`math`, `math:math:AG`). Formats `arXiv` and `arXivRaw`. Resumption tokens, incremental by date. |
| PDF | `https://arxiv.org/pdf/<id>v<n>` | |
| Source | `https://arxiv.org/src/<id>v<n>` (`/e-print/` redirects here) | Format varies, see below. |

Constraints:

- **Rate limit.** arXiv asks for at most one request every 3 seconds over a
  single connection, with a descriptive `User-Agent`. This is a hard design
  constraint: no parallel downloads, and the delay has a floor of 3 s.
- **Volume.** `math.AG` alone has about 62,000 papers. At two downloads per
  paper (PDF and source) that is roughly 4.5 days of continuous running. All
  of `math` is on the order of 700,000 papers, which is months over HTTP. The
  target here is up to about 10,000 papers (roughly 17 hours), so polite HTTP
  is enough, provided the run is resumable.
- **The API pages poorly past about 30,000 results** per query. Large
  selections are split into date windows automatically.
- **The two metadata sources are complementary.** The API has flexible search
  but omits some fields. OAI-PMH has no free-text search but gives the full
  record: licence, MSC and ACM classes, report number, submitter, and the full
  version history (date, size, source type per version).
- **Source format is not uniform.** The response may be a gzipped tarball
  (multi-file submission), a single gzipped `.tex` file, a bare PDF (the author
  uploaded no TeX), or something else (HTML, docx, PostScript). Some papers
  have no source available at all. Old ids look like `math/0501001`, so ids
  need sanitising before becoming paths.
- **Licences.** Metadata is CC0. Each paper carries its own licence, and many
  use arXiv's non-exclusive licence, which does not permit redistribution. The
  tool records the licence per paper so a dataset built from it can be filtered.

## 3. Metadata record

One `Paper` dataclass, the union of both sources. Fields absent for a given
paper are `None` or empty.

| Field | Source |
|---|---|
| `arxiv_id`, `version`, `abs_url`, `pdf_url` | API |
| `title`, `abstract` | API |
| `authors` (name and affiliation when present) | API |
| `published` (v1 date), `updated` (this version's date) | API |
| `primary_category`, `categories` | API |
| `comment`, `journal_ref`, `doi` | API |
| `license`, `msc_class`, `acm_class`, `report_no`, `submitter` | OAI-PMH, only with `--enrich` |
| `versions` (version, date, size, source type) | OAI-PMH `arXivRaw`, only with `--enrich` |

Plus the per-paper outcome written by the pipeline: `status`, `pdf_file`,
`source_dir`, `source_format`, `main_tex`, `error`.

## 4. Selecting papers

Two ways to say what to download, combinable with `--limit`:

```bash
# by query: categories, date range, and optionally a raw API query
arxiv-scraper search --category math.AG --category math.NT \
    --from 2024-01-01 --to 2024-12-31 -o data/math

arxiv-scraper search --query 'ti:"Tate conjecture" AND cat:math.AG' -o data/tate

# by explicit ids (arguments or a file, one id per line)
arxiv-scraper ids 1706.03762 math/0501001v2 -o data/misc
arxiv-scraper ids --from-file ids.txt -o data/misc
```

`--category math` (an archive rather than a category) expands to `cat:math.*`.

## 5. Output layout

```
<out-dir>/
  papers.jsonl                 append-only log, one record per paper (resume state)
  papers.csv                   same data flattened; lists joined with "; "
  pdfs/<id>v<n>.pdf
  sources/<id>v<n>/            source tree, extracted as uploaded (nothing rewritten)
  sources/<id>v<n>.src         source file as downloaded (only with --keep-archives)
```

Ids are made filesystem-safe (`math/0501001` becomes `math_0501001`).

Statuses: `ok`, `metadata_only`, `no_source` (no TeX exists; the PDF is still fetched),
`error`. On re-run, final statuses are skipped and `error` is retried.
`--no-resume` reprocesses everything. Exit code 1 if any record failed.

## 6. Architecture

```
src/arxiv_scraper/
  __init__.py
  __main__.py
  cli.py          argparse, subcommands `search` and `ids`
  config.py       frozen Settings dataclass, derived paths
  models.py       Paper, Author, Version
  identifiers.py  parse/validate/normalise arXiv ids (new and old style), safe names
  http.py         session with retries, backoff, Retry-After, enforced min delay
  api.py          arXiv API client: query builder, pagination, date windowing, Atom parsing
  oai.py          OAI-PMH client: GetRecord, arXivRaw parsing
  downloader.py   atomic, idempotent streaming download (.part then rename)
  source.py       detect source format, safe extraction, main .tex detection
  storage.py      Result, ResultStore (JSONL), CSV export
  pipeline.py     orchestration: select -> enrich -> download -> extract -> persist
tests/
  fixtures/       saved Atom and OAI responses, tiny tarball / gzip / PDF samples
  test_*.py       one per module
```

Design points:

- **Each module has one job and no knowledge of the others' internals.**
  `api.py` and `oai.py` both yield `Paper` objects; the pipeline does not care
  which one produced them. A new metadata source or a bulk backend can be added
  without touching the rest.
- **The HTTP client is injected**, so every test runs offline against recorded
  fixtures. No test touches the network.
- **Downloads are atomic and idempotent**: stream to `.part`, validate the
  first bytes, rename. An interrupted run never leaves a truncated file under
  its final name, and existing files are not re-fetched.
- **Source extraction is defensive.** Archives are untrusted input: extraction
  uses `tarfile`'s `data` filter (rejects path traversal, absolute paths, links
  escaping the directory, device files) with a total-size cap against
  decompression bombs. Format is detected from magic bytes, not from headers.
- **Main `.tex` detection** is a heuristic: the file with `\documentclass` (or
  `\documentstyle`), ties broken by `\begin{document}` and then size. The
  result is recorded in `main_tex`; when unsure it is left empty rather than
  guessed.
- **Failures are per paper.** One bad paper is logged and recorded as `error`;
  the run continues.

Dependencies: `requests`, `tqdm`. Dev: `pytest`, `responses`, `ruff`, `mypy`
and type stubs. Python >= 3.12.

## 7. CLI options

Common to both subcommands:

| Option | Default | Meaning |
|---|---|---|
| `-o, --out-dir` | `data` | Output directory |
| `--no-pdf` / `--no-source` | off | Skip one of the downloads |
| `--metadata-only` | off | Skip both |
| `--keep-archives` | off | Keep the original source archive next to the extracted tree |
| `--require-source` | off | Do not download the PDF of papers without TeX source |
| `--enrich` | off | Add the OAI-PMH fields (licence, MSC/ACM class, version history); one extra request per paper |
| `--limit N` | none | Stop after N papers |
| `--delay S` | 3.0 | Seconds between requests; values under 3 are rejected |
| `--retries N` | 5 | Retries on 429/5xx with backoff |
| `--contact EMAIL` | none | Added to the `User-Agent`, as arXiv requests |
| `--no-resume` | off | Reprocess finished records |
| `-v` | off | Debug logging |

## 8. Build order

Each step is a commit with its tests, in the style of the `unb_scraper` history.

1. Project scaffold: `pyproject.toml`, `.gitignore`, package skeleton, tooling config.
2. `identifiers.py` and `models.py`.
3. `http.py` (rate limiting, retries).
4. `api.py`: query builder, Atom parsing, pagination, date windowing.
5. `oai.py`: record parsing and enrichment.
6. `downloader.py`: PDF and source downloads.
7. `source.py`: format detection, safe extraction, main-file detection.
8. `storage.py`: JSONL store and CSV export.
9. `config.py` and `pipeline.py`: resumable orchestration.
10. `cli.py`, `__main__.py`.
11. `README.md`, then one small live smoke run (a handful of papers) to check
    the fixtures match reality.

## 9. Decisions

Settled on 2026-10-13:

1. **Scale: up to about 10,000 papers.** Polite HTTP only. No S3 bulk backend.
   The metadata-source split in section 6 leaves room to add one later.
2. **Versions: latest only.** One PDF and one source per paper. The id of the
   version actually fetched is recorded, so a dataset stays reproducible even
   after authors post revisions. An id given with an explicit version
   (`math/0501001v2`) is honoured as written.
3. **LaTeX: extract as-is and record the main file.** No flattening, no
   rewriting of the author's source.
4. **Metadata: API only by default**, `--enrich` adds the OAI-PMH fields.

Assumed, say so if wrong:

- A standalone package, not sharing code with `unb_scraper`. The HTTP and
  download modules are similar but small, and a shared library for two
  scrapers costs more than it saves.
- No PDF page rendering here; `unb_scraper` has it and it can be ported later.
- Figures and other non-TeX files in the source archive are kept.

## 10. Departures from the plan

Decided during implementation:

- **XML is parsed with the standard library**, not `lxml`. It is fully typed
  and one dependency fewer; the responses are small.
- **Python >= 3.12** instead of 3.10, because safe tar extraction (the `data`
  filter) is only guaranteed from there.
- **OAI-PMH is used for per-paper enrichment only.** Bulk harvesting with
  `ListRecords` is not needed at the chosen scale and was left out.
- **`--require-source` still records the paper** as `no_source`, so a resumed
  run does not ask for it again. What it skips is the PDF download.
- **The kept archive is named `<id>.src`**, not `.tar.gz`, because the file is
  not always a tarball.
- **Resuming looks at what each run asks for**, not only at the status: a
  paper is fetched again when arXiv has a newer version, or when the earlier
  run skipped something this one wants.
