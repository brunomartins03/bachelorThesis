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
| `papers.jsonl` | Append-only log, one JSON record per paper (the resume state) |
| `papers.csv` | Same data as CSV; lists are joined with `; ` |

Each record has a `status`: `ok`, `no_pdf`, `metadata_only` or `error` (with the
message in `error`). Re-running resumes: `ok` and `no_pdf` records are skipped,
`error` records are retried. Use `--no-resume` to reprocess everything. The exit
code is 1 if any record failed.

## Other repositories

The parser locates table columns by the `headers` id of each cell. The defaults
match UnB (`t1`..`t6`). If another repository orders columns differently,
override per field:

```bash
uv run repo-scraper <url> --column title=t2 --column authors=t3
```

Fields: `issue_date`, `defense_date`, `title`, `authors`, `advisors`, `co_advisors`.

## Options

`--metadata-only`, `--limit N`, `--delay SECONDS` (default 0.5), `--retries N`
(default 5, on 429/5xx with backoff), `-v`. See `--help`.

## Development

```bash
uv run pytest
uv run ruff check src tests && uv run ruff format src tests
uv run mypy src tests
```

Please keep the delay polite; this hits a public university server.
