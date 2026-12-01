# AutoformBench subset kept for E2

This folder is a **reduced copy** of AutoformBench 1.0.0-rc1 (rev `af1aa38`; Meta Platforms, Inc.,
CC BY-NC 4.0, see `LICENSE` and `NOTICE`). Files were removed, none were modified. Only what this
thesis's E2 experiment needs is kept:

| Kept | Why |
|---|---|
| `workspaces/<id>/` for the 5 ids in `data/e2_ids.txt` | `experiments/E2/e2.py` runs and grades on them |
| `harbor/images/verifier/verify.py` | `e2.py` uses its result interpretation |
| `harbor/images/verifier/Dockerfile` | `scripts/build_grader.sh` reproduces its pinned tool builds |
| `leaderboard_data/deepseek-v4.1-flash.csv` | source of E2's task selection, price fit and leaderboard comparison |
| `LICENSE`, `NOTICE`, `README.md`, `CITATION.cff`, `THIRD_PARTY_NOTICES.md`, `SOURCES.csv` | license and attribution |

The other 336 workspaces, the Harbor adapter and the other leaderboard files are in the full
release: https://github.com/facebookresearch/autoformbench
