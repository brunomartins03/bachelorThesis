# Getting started

## Requirements

| Component | Version used | Notes |
|---|---|---|
| Docker + Compose | 29.8 / v5.5 | For the Lean service. The image is about 15.5 GB (Mathlib oleans included). |
| uv | any recent | Python 3.12 is pinned in `.python-version`. |
| A chat model | `qwen3:8b` on Ollama 0.33 | Or any provider supported by LangChain; see [usage](usage.md#models). |
| GPU | optional | Only the local model needs one. `qwen3:8b` fits easily on one 24 GB A10. |

Lean and Mathlib do **not** need to be installed on the host. Everything Lean
runs inside the container.

### Disk space on the development machine

The root filesystem (`/`, which includes `/home` and `/tmp`) is almost full.
Keep everything on `/mnt/sda4`:

```bash
export UV_CACHE_DIR=/mnt/sda4/uv-cache UV_PYTHON_INSTALL_DIR=/mnt/sda4/uv-python
```

Docker's data root (`/var/lib/docker`) and Ollama's models
(`OLLAMA_MODELS=/mnt/sda4/ollama/models`) are already on sda4. Run outputs go to
`/mnt/sda4/runs/autoformalizer` by default.

## 1. Start the Lean service

```bash
cd codes/agent
docker compose up -d --build        # first build: ~5 GB Mathlib cache download
curl -s localhost:8765/health
# {"status":"ok","workers":4,"idle":4,"lean":"v4.35.0","mathlib":"v4.35.0","names":506847}
```

Startup takes about 10 s while each worker imports Mathlib. The container
restarts automatically (`restart: unless-stopped`). Stop it with
`docker compose down`.

## 2. Make a model available

```bash
ollama pull qwen3:8b
```

To use another model or provider, see [usage → models](usage.md#models).

## 3. Install and check

```bash
uv sync
uv run autoformalize doctor
```

`doctor` checks the Lean service (health plus one real proof) and sends a ping
to every distinct model configured for the five roles. It exits non-zero if
anything fails.

## 4. First run

```bash
uv run autoformalize snippet '\begin{definition} A natural number $n$ is even if $n = 2k$ for some $k$. \end{definition}'
```

Progress goes to stderr. The Lean file is printed to stdout, for example:

```lean
/-! ## Definition u001
Source: <snippet>:1 -/
def IsEvenNat (n : ℕ) : Prop := ∃ k : ℕ, n = 2 * k
```

Then a whole file:

```bash
uv run autoformalize run tests/fixtures/small_paper.tex
cat /mnt/sda4/runs/autoformalizer/<timestamp>-small_paper/report.md
```

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `doctor`: `lean service ... FAILED (ConnectError)` | The container is not running, or not healthy yet. Check `docker compose ps` and `docker compose logs lean-service`. |
| `doctor`: model `FAILED` | Wrong `base_url`/model name, or the model is not pulled. Check `ollama ls`. For OpenAI-compatible servers, the env var named by `api_key_env` must be set. |
| A run is very slow | Check `trace.jsonl` latencies. A runaway generation is capped by `num_predict` (Ollama) / `max_tokens`. Lower it if needed. |
| `ValidationError for ChatOpenAI: reasoning — Input should be a valid dictionary` (plus warnings about `num_ctx`/`num_predict`) after switching provider | The default `extra` is Ollama-specific (`reasoning`, `num_ctx`, `num_predict`). Set `extra: {}`, or provider-specific keys, for that model. See [usage → models](usage.md#models). This is a known issue ([status](status.md#known-issues)). |
| Every check returns `lean-service: timeout` | The code really is slow (e.g. `decide` on big numbers), or `lean.timeout` is too low. A timed-out worker restarts on its own in about 5 s. |
| A run crashed (network, model server down) | `uv run autoformalize resume <run_dir>` continues from the last finished unit. |
