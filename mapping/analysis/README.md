# mapping-analysis

Charts, LaTeX tables and PRISMA-ScR counts for the systematic mapping study, built from the
per-paper extraction files in `mapping/results/`.

```sh
cd mapping/analysis
uv run mapping-analysis build     # figures + tables + out/summary.md
uv run mapping-analysis check     # parse only, print warnings (add --strict to fail on them)
uv run --group dev pytest         # tests
```

## What it reads

- `mapping/results/<ID>_<slug>.md`: one file per full-text-assessed record, in the format of
  `mapping/template.md`. The numeric prefix is the Study ID. **This is the only source of
  coded values.**
- `mapping/temp/search_results.xlsx` (`search_results` in `config.toml`): the screening
  spreadsheet, read only for the `search_records` table (`search.py`).
- `config.toml`: what the results files do not hold (short names, venue acronyms, BibTeX
  keys, the screening-phase PRISMA counts, records excluded at full text without a results
  file) and open decisions (`[decisions]`, `[overrides]`).

## What it writes

| Output | Where | Use |
|---|---|---|
| `mapping_*.eps` | `thesis/latex/figuras/mapping/` | `\includegraphics{figuras/mapping/<name>.eps}` |
| `*.tex` (tabular body only) | `thesis/latex/editaveis/mapping_tables/` | `\input{editaveis/mapping_tables/<name>}` inside your own `table` float, caption and label |
| `summary.md` | `out/` | every count, the PRISMA numbers and the warnings; compare with `extraction_results.md` |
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
`mapping/temp/search_results.xlsx` (tab "Filtered") with their outcome, for the appendix; it
is a long table (xltabular), so it holds head, foot and rows only (see `tables.py`). The
build warns when the spreadsheet disagrees with `[prisma]` or with the results files.

## Adding papers

1. Extract the paper into `mapping/results/<next ID>_<slug>.md` following
   `mapping/instructions.md` and `template.md`.
2. Add a `[studies.<ID>]` entry to `config.toml` (short name, venue acronym, cite key;
   `source = "snowballing"` if it came from snowballing).
3. Update the screening counts in `[prisma]` (source: `mapping/temp/search_results.xlsx`).
   The build warns when they do not add up with the number of results files.
4. Run `uv run mapping-analysis build` and read the warnings at the end of
   `out/summary.md`.

The warnings flag a value that is not in the codebook (add it to `codebook.py` if it is a
new category), a coded granularity that disagrees with the Section 7.2 rule (the derived
value is used), missing sections or quality items, missing cite keys, undecided borderline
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
