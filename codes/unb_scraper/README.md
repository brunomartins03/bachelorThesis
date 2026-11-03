# repo-scraper

Scrapes metadata and PDFs from any DSpace (JSPUI) institutional repository
browse listing. Replaces the original Colab notebook (`main.py`, see git history).

## Usage

```bash
uv sync
uv run repo-scraper "<browse listing URL>" -o data
```

The URL is any browse listing, with its filters and `rpp` (results per page).
The scraper only manages the `offset` parameter. Example (UnB, Mathematics
graduate program):

```bash
uv run repo-scraper \
  "https://repositorio.unb.br/browse?type=ppg&sort_by=1&order=ASC&rpp=100&etal=-1&value=Programa+de+P%C3%B3s-Gradua%C3%A7%C3%A3o+em+Matem%C3%A1tica" \
  -o data/MAT
```

Output in `--out-dir`:

| Path | Content |
|---|---|
| `pdfs/` | Downloaded PDFs, named `<handle>_<original name>.pdf` |
| `images/<pdf name>/page_001.png`, ... | Leading pages of each PDF (only with `--render-pages` / `--render-percent`) |
| `papers.jsonl` | Append-only log, one JSON record per paper (the resume state) |
| `papers.csv` | Same data as CSV; lists are joined with `; ` |

Each record has a `status`: `ok`, `no_pdf`, `metadata_only` or `error` (with the
message in `error`). Re-running resumes: `ok` and `no_pdf` records are skipped,
`error` records are retried. Use `--no-resume` to reprocess everything. The exit
code is 1 if any record failed.

## Page images

Render the first pages of every downloaded PDF, either a fixed number or a
percentage of each document (rounded up, at least 1, capped at the page count):

```bash
uv run repo-scraper <url> -o data/MAT --render-pages 3
uv run repo-scraper <url> -o data/MAT --render-percent 5 --dpi 200
```

`--render-pages` and `--render-percent` are mutually exclusive. Existing images
are kept, so re-running only renders what's missing. All PDFs in `pdfs/` are
processed, including ones from earlier runs. A corrupt PDF is logged and counted
as `render_error` (exit code 1) without stopping the others.

## Other repositories

The parser locates table columns by the `headers` id of each cell. The defaults
match UnB (`t1`..`t6`). If another repository orders columns differently,
override per field:

```bash
uv run repo-scraper <url> --column title=t2 --column authors=t3
```

Fields: `issue_date`, `defense_date`, `title`, `authors`, `advisors`, `co_advisors`.

## Options

`--metadata-only`, `--limit N`, `--dpi N` (default 150), `--delay SECONDS` (default 0.5), `--retries N`
(default 5, on 429/5xx with backoff), `-v`. See `--help`.

## Development

```bash
uv run pytest
uv run ruff check src tests && uv run ruff format src tests
uv run mypy src tests
```

Please keep the delay polite; this hits a public university server.
