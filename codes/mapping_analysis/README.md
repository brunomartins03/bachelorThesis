# mapping-analysis

Charts, LaTeX tables and PRISMA-ScR counts for the systematic mapping study, built from the
extraction data in `data/` (three CSV files exported from the extraction spreadsheet).

```sh
cd codes/mapping_analysis
uv run mapping-analysis build     # figures + tables + out/summary.md
uv run mapping-analysis check     # parse only, print warnings (add --strict to fail on them)
uv run --group dev pytest         # tests
```

## What it reads

The extraction data, **the only source of coded values**: one CSV per tab of the
extraction spreadsheet (in Google Sheets: *File > Download > Comma-separated values*, once
per tab, saved under these names):

- `data/studies.csv`: one row per full-text-assessed record, keyed by `study_id` (the S<ID>
  of the thesis). Columns:
  - bibliographic: `title`, `authors`, `year_first_version`, `venue`, `venue_type`,
    `peer_review_status`, `arxiv_id`, `doi`, `bibliographic_notes`;
  - eligibility: `decision` (include / exclude / borderline), `exclusion_codes` (e.g.
    `E4, E1`), `eligibility_reason`;
  - facets, named by their key in `codebook.py`: `paper_type`, `ai_strategy`,
    `feedback_signals`, `formalized_object`, `scope`, `granularity_level`, `input_domain`,
    `input_format`, `target_formal_system`, `evaluation_types`, `human_in_the_loop`,
    `research_type`, `research_method`. A multi-valued facet holds **one value per line**
    of its cell; `Other: <description>` marks a value outside the codebook;
  - quality: `q1`, `q2`, `q3` (yes / partial / no) and `q<n>_justification`;
  - free text, kept for the reader (only `out/studies.json` uses it): `context_handling`,
    `libraries_used`, `metrics`, `headline_results`, `stated_limitations`,
    `stated_future_work`, `document_level_relevance`, `candidate_keywords`,
    `reviewer_flags`, `artifacts_code`, `artifacts_data`, `artifacts_models`,
    `revision_log`. Nested list items are written as `  - item`.
- `data/models.csv`: one row per model of a study: `study_id`, `name`, `weights` (open /
  closed / not reported), `size`, `role`, `note`.
- `data/datasets.csv`: one row per dataset or benchmark of a study: `study_id`, `name`,
  `status` (`introduced by this paper`, `existing`, or `existing (discussed only, not
  used)`, which is ignored).

Column order does not matter and extra columns are ignored; a `study_id` in models.csv or
datasets.csv that is not in studies.csv is an error. Other inputs:

- `data/search_results.xlsx` (`search_results` in `config.toml`): the screening
  spreadsheet, read only for the `search_records` table (`search.py`). Optional: when it is
  absent, the build warns and leaves the existing `search_records.tex` untouched.
- `config.toml`: what the CSV files do not hold (short names, venue acronyms, BibTeX
  keys, the screening-phase PRISMA counts, records excluded at full text without a row in
  studies.csv) and open decisions (`[decisions]`, `[overrides]`).

## What it writes

| Output | Where | Use |
|---|---|---|
| `mapping_*.eps` | `thesis/latex/figuras/mapping/` | `\includegraphics{figuras/mapping/<name>.eps}` |
| `*.tex` (tabular body only) | `thesis/latex/editaveis/mapping_tables/` | `\input{editaveis/mapping_tables/<name>}` inside your own `table` float, caption and label |
| `summary.md` | `out/` | every count, the PRISMA numbers and the warnings |
| `studies.json`, `studies.csv` | `out/` | one record per study, for ad-hoc analysis |
| PNG previews | `out/preview/` (git-ignored) | a quick look without compiling the thesis |

Figures (Petersen et al. 2015 visualisations and protocol Section 9):

| File | Content | MQ |
|---|---|---|
| `mapping_years` | studies per year of first version, stacked by venue type | MQ3 |
| `mapping_venue_type` | venue types | MQ3 |
| `mapping_ai_strategy` | AI strategies, plus derived Hybrid | MQ1 |
| `mapping_feedback_signals` | feedback signals used during generation | MQ1 |
| `mapping_model_access` | studies by weights of the models they use (open / closed / both), see `models.py` | MQ1 |
| `mapping_granularity`, `mapping_scope`, `mapping_input_domain` | granularity (derived), scope, input domain | MQ2 |
| `mapping_formal_system`, `mapping_evaluation_types`, `mapping_human_in_the_loop`, `mapping_datasets` | evaluation facets | MQ4 |
| `mapping_paper_type`, `mapping_research_type` | topic-independent classification | — |
| `mapping_bubble_granularity_strategy` | granularity x AI strategy (protocol Section 9) | MQ1, MQ2, MQ5 |
| `mapping_bubble_two_sided` | Petersen-style map: granularity x (AI strategy, evaluation type) | MQ1, MQ2, MQ4, MQ5 |
| `mapping_heatmap_strategy_evaluation` | AI strategy x evaluation type | MQ1, MQ4 |
| `mapping_prisma_flow` | PRISMA-ScR flow diagram (item 17); a second column for snowballing when `[prisma].snowballing = true` | — |

Tables: `studies_overview` (PRISMA-ScR item 18), `studies_classification` +
`classification_abbreviations` (item 20), `facet_<facet>` and `facets_all` (frequency
tables, as in Petersen et al. 2015, Appendix B), `venues` (Petersen Table 4), `datasets`,
`models` (model families and their weights), `quality`, `related_work` (E4 list) and
`fulltext_exclusions`. `search_records` lists the 40 screened records of
`data/search_results.xlsx` (tab "Filtered") with their outcome, for the appendix; it
is a long table (xltabular), so it holds head, foot and rows only (see `tables.py`). The
build warns when the spreadsheet disagrees with `[prisma]` or with studies.csv.

## Adding papers

1. Add a row for the paper to the studies tab of the spreadsheet (next `study_id`), and its
   rows to the models and datasets tabs, then download the three tabs into `data/`. The
   extraction instructions and the former Markdown template are in the git history
   (`mapping/instructions.md`, `mapping/template.md`).
2. Add a `[studies.<ID>]` entry to `config.toml` (short name, venue acronym, cite key;
   `source = "snowballing"` if it came from snowballing).
3. Update the screening counts in `[prisma]` (source: `data/search_results.xlsx`).
   The build warns when they do not add up with the number of rows of studies.csv.
4. Run `uv run mapping-analysis build` and read the warnings at the end of
   `out/summary.md`.

The warnings flag a value that is not in the codebook (add it to `codebook.py` if it is a
new category), a coded granularity that disagrees with the Section 7.2 rule (the derived
value is used), empty facet columns or missing quality items, missing cite keys, undecided borderline
studies, and included studies coded preprint-only (E8 in the methodology).

## Changing the analysis

- Vocabulary, labels, display order, abbreviations: `codebook.py`.
- Canonical dataset names (matching dataset rows such as "MMA, PDA, Lean Workbook"):
  `KNOWN_DATASETS` in `data.py`.
- Model families and their openness (public release status; a value stated in the paper
  wins): `FAMILIES` in `models.py`.
- Charts: add a function to `FIGURES` in `figures.py`. Tables: `TABLES` in `tables.py`.
- Hybrid with or without "Other" strategies, quality items shown, dataset threshold:
  `[analysis]` in `config.toml`.
