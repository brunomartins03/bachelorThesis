# arxiv-scraper

Downloads arXiv papers: the metadata, the PDF and the LaTeX source. Papers are
selected by category, date range and/or query, or by explicit id, so it works
for any subject.

## Usage

```bash
uv sync
uv run arxiv-scraper search -c math.AG --from 2024-01-01 --to 2024-01-31 -o data/ag \
    --contact you@example.org
```

### Selecting papers

`search` selects by category, submission date and/or a query. All parts given
are combined with AND; several `-c` are combined with OR.

```bash
# two categories, one year
uv run arxiv-scraper search -c math.AG -c math.NT --from 2024-01-01 --to 2024-12-31 -o data/math

# a whole archive: "math" means every math.* category
uv run arxiv-scraper search -c math --from 2024-03-01 --to 2024-03-07 -o data/week

# any arXiv API query (ti: title, au: author, abs: abstract, all: everything)
uv run arxiv-scraper search -q 'ti:"Ricci flow" AND au:Perelman' -o data/ricci
```

Categories are listed at <https://arxiv.org/category_taxonomy>, the query
syntax at <https://info.arxiv.org/help/api/user-manual.html#query_details>.
Dates are submission dates and both ends are inclusive.

`ids` selects explicit papers. An id without a version means the latest
version; an id with one (`v2`) is fetched as written. URLs and `arXiv:`
references are accepted too.

```bash
uv run arxiv-scraper ids 1706.03762 math/0211159v1 -o data/misc
uv run arxiv-scraper ids --from-file ids.txt -o data/misc   # one id per line, # comments
```

### Output

In `--out-dir`:

| Path | Content |
|---|---|
| `papers.jsonl` | Append-only log, one JSON record per paper (also the resume state) |
| `papers.csv` | Same data as CSV; lists are joined with `; ` |
| `pdfs/<id>.pdf` | The PDF |
| `sources/<id>/` | The source tree, exactly as the author uploaded it |
| `sources/<id>.src` | The source file as downloaded (only with `--keep-archives`) |

`<id>` includes the version, and `/` in old-style ids becomes `_`
(`math/0211159v1` is stored as `math_0211159v1`).

Each record holds the metadata plus:

| Field | Meaning |
|---|---|
| `status` | `ok`, `no_source`, `metadata_only` or `error` |
| `pdf_file`, `source_dir` | Paths relative to the output directory |
| `source_format` | `tar` (several files), `tex` (a single file, saved as `main.tex`), `pdf` or `other` (no TeX) |
| `main_tex` | The main TeX file, relative to `source_dir`; empty when it is not clear which one it is |
| `error` | The failure message when `status` is `error` |

Not every paper has LaTeX: some authors upload only a PDF. Those get the
status `no_source` and still have their PDF downloaded, unless
`--require-source` is given.

The CSV is a convenience view. Author affiliations and the details of each
version are only in the JSONL.

### Metadata

By default, from the arXiv API: `arxiv_id`, `version`, `title`, `abstract`,
`authors` (with affiliations when given), `published` (date of the first
version), `updated` (date of this version), `primary_category`, `categories`,
`comment`, `journal_ref`, `doi`, `abs_url`, `pdf_url`.

With `--enrich`, one more request per paper adds what the API leaves out:
`license`, `msc_class`, `acm_class`, `report_no`, `submitter` and `versions`
(the full submission history).

Papers carry different licences, and many do not allow redistribution. Use
`--enrich` and check `license` before publishing anything built from the
downloaded files.

### Resuming

Re-running the same command continues where it stopped: finished papers are
skipped and failed ones are retried. A paper is fetched again when arXiv has a
newer version of it, or when the new run asks for something the earlier one
left out (for instance the source, after a `--no-source` run). `--no-resume`
reprocesses everything.

The exit code is 1 if any paper failed or a requested id does not exist.

### Options

| Option | Default | Meaning |
|---|---|---|
| `-o, --out-dir` | `data` | Output directory |
| `--no-pdf`, `--no-source` | off | Skip one of the downloads |
| `--metadata-only` | off | Skip both |
| `--keep-archives` | off | Keep each source file as downloaded |
| `--require-source` | off | Do not download the PDF of papers without LaTeX source |
| `--enrich` | off | Add the extra metadata described above |
| `--limit N` | none | Stop after N papers |
| `--delay S` | 3 | Seconds between requests; less than 3 is rejected |
| `--retries N` | 5 | Retries on 429/5xx, with backoff |
| `--contact EMAIL` | none | Sent in the `User-Agent` so arXiv can reach you |
| `--no-resume` | off | Reprocess finished papers |
| `-v` | off | Debug logging |

## How long it takes

arXiv asks for at most one request every 3 seconds, and the tool does not go
faster. A paper costs two requests (source and PDF), three with `--enrich`, so
expect about 6 seconds per paper: 1,000 papers in under 2 hours, 10,000 in
about 17. For much more than that, use arXiv's
[bulk data](https://info.arxiv.org/help/bulk_data.html) instead.

## Use as a library

```python
from datetime import date
from pathlib import Path

from arxiv_scraper.api import SearchQuery
from arxiv_scraper.config import Settings
from arxiv_scraper.pipeline import run

search = SearchQuery(categories=("math.AG",), date_from=date(2024, 1, 1), date_to=date(2024, 1, 31))
counts = run(Settings(selection=search, out_dir=Path("data/ag"), contact="you@example.org"))
```

## Development

```bash
uv run pytest
uv run ruff check src tests && uv run ruff format src tests
uv run mypy src tests
```

The tests run offline against recorded responses. The design is described in
[PLAN.md](PLAN.md).
