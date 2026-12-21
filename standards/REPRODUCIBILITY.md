# Reproducibility standard

## Dependency tiers

Every chapter with code declares one tier and imports nothing from a higher tier.

| Tier | Allowed |
|---|---|
| T0 | Python standard library |
| T1 | T0 + NumPy |
| T2 | T1 + PyTorch (CPU by default) |
| T3 | T2 + a scoped local runtime (`tokenizers`, `sentencepiece`, `llama.cpp` CLI) |

## Version policy

| Component | Policy |
|---|---|
| Python | 3.12 is the primary baseline; 3.11–3.12 is the supported window. 3.13+ is added once the full stack is verified on it. |
| T0 chapters | Any Python ≥ 3.10 |
| NumPy | ≥ 2.0, < 3.0 |
| PyTorch | ≥ 2.4, < 3.0; CPU build by default |

## Operating systems

| Level | Platforms | Meaning |
|---|---|---|
| 1 | Linux x86_64 (Ubuntu 22.04/24.04 or equivalent); macOS arm64 (Apple Silicon, 8–16 GB) | Required for a `verified` milestone |
| 2 | Windows 11 x86_64 (PowerShell, WSL2) | Supported; verified per milestone, best effort per pull request |
| 3 | Linux arm64, macOS Intel, ROCm and DirectML GPUs | Community supported |

Always pass `encoding="utf-8"` in file I/O. Part 02 explains `PYTHONUTF8=1`, which avoids Korean text failing under the Windows cp949 code page.

## Environment baseline

No package manifest is used. This table is the single record of tested versions.

| Platform | Python | NumPy | PyTorch | Tested on |
|---|---|---|---|---|
| Linux x86_64 | — | — | — | not yet tested |
| macOS arm64 | — | — | — | not yet tested |
| Windows 11 x86_64 | — | — | — | not yet tested |

Setup commands (**unverified**; replace with tested versions before the first T1 or T2 chapter):

```bash
# macOS
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0"
```

```bash
# Linux
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0" --index-url https://download.pytorch.org/whl/cpu
```

```powershell
# Windows (PowerShell)
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0" --index-url https://download.pytorch.org/whl/cpu
```

A standalone script may also declare its requirements in a PEP 723 inline metadata comment.

## Hardware budget

| Item | Value | State |
|---|---|---|
| Memory floor for required builds | 8 GB RAM | adopted |
| Accelerator | none (CPU only) | adopted |
| Time ceiling per required build | 5 minutes | **provisional** until measured |
| Pilot | standard library only, no downloads | adopted |

Call a topic "CPU-ready" only after RAM, runtime and download size are measured and recorded. Budgets for heavier topics are estimates until then. GPU work is an optional extension and never the only route to a core concept.

## Verification Record

Every runnable code block has a record directly below it.

| Status | Meaning |
|---|---|
| `verified` | Run end to end after the last code edit; output copied verbatim |
| `unverified` | Not run; shows no observed output |
| `conceptual-pseudocode` | Clearly not runnable |
| `stale` | Needs verification again |

Required fields: status, versions, OS and architecture, hardware, seeds and determinism settings, exact command with environment variables, observed output (with wall time and peak RAM when relevant), acceptable variation, date.

```markdown
> **Verification Record** · `status: verified` · `YYYY-MM-DD`
> - **Env**: Python `<X.Y.Z>`, NumPy `<X.Y.Z>` (or `stdlib only`) · **OS**: `<OS version> (<arch>)`
> - **Hardware**: `<CPU model> (<N> cores, <N> GB RAM), CPU only` · **Seed**: `42`
> - **Command**: `python3 <script_name>.py`
> - **Observed**: `<key output lines, verbatim; wall time; peak memory>`
> - **Acceptable variation**: `<for example: exact on the same platform; loss within 1e-4 elsewhere>`
```

Rules:
- A code change means running it again and updating the record, or setting `unverified` and removing old numbers.
- Code is identical in both languages except comments, so one run covers both, and both files carry the same record. Localized data needs its own record.
- *Observation* labels ([Editorial](EDITORIAL.md#evidence-labels)) point to a record.
- A seed alone does not guarantee identical results; [PyTorch documents](https://docs.pytorch.org/docs/2.16/notes/randomness.html) that they can differ across releases and platforms. Check discrete invariants and use justified tolerances.
- Label illustrative output, and keep your reruns distinct from results reported by others.

## Builds

Builds live inside their parts; [capstones](../CURRICULUM.md) combine them. All are planned, none exists yet.

| ID | Part | Build | Tier |
|---|---|---|---|
| B01 | 00 | Constant predictor (00-02); `y = wx + b` by gradient descent (00-03) | T0 |
| B02 | 01–02 | Matrix multiply speed, dtypes and seeds | T0→T1 |
| B03 | 03 | Stable softmax, gradient check, GD vs momentum vs Adam | T1 |
| B04 | 04 | Leakage-safe Korean/English split and preprocessing | T1 |
| B05 | 05 | Linear and logistic regression, kNN, CART, k-means, metrics | T1 |
| B06 | 06 | Small reverse-mode autograd | T0→T1 |
| B07 | 06 | NumPy MLP, then a matching PyTorch port | T1→T2 |
| B08 | 07 | NumPy convolution check, then a small CNN | T1→T2 |
| B09 | 08 | Korean/English byte-level BPE (optional faster backend) | T0 (→T3) |
| B10 | 09 | Causal self-attention in NumPy, then a small Transformer | T1→T2 |
| B11 | 11 | Small VAE and 2D diffusion model | T2 |
| B12 | 10, 12 | Small bilingual language model from random init, with resume | T2 |
| B13 | 12 | LoRA layer applied to a small open model | T2 |
| B14 | 13 | Tabular RL and a minimal preference-optimization step | T1→T2 |
| B15 | 14 | Quantization, KV-cache benchmark, offline run | T1/T2→T3 |
| B16 | 15 | Local bilingual RAG with an offline evaluation harness | T1+T3 |
| B17 | 17 | Controlled 3-seed ablation on B12 | T2 |

Keep required builds small: pure-Python BPE training data at most 200 KB; language model about 1M–5M parameters; CPU LoRA on a model of at most 135M parameters; 2D or tiny-image diffusion. Plan a deterministic synthetic fallback for data. A shared, permissively licensed Korean/English sample corpus is proposed but does not exist yet.

## Milestones

Each needs the previous one. Thresholds are targets and have not been measured.

| Milestone | Scope | Exit criteria |
|---|---|---|
| M0 Foundations | Parts 00–03, B01–B03. Entry: a supported OS and terminal; no Python or ML assumed | Virtual environment created; B01 loss decreases monotonically; analytic vs numerical gradient max error < 1e-6 (float64); softmax of `[1000.0, 1001.0]` has no `nan` or `inf` |
| M1 Data and classical ML | Parts 04–05, B04–B05 | Deterministic split with no overlap; linear and logistic regression converge; metrics without ML libraries; an intentional leak inflates a metric and is then fixed |
| M2 Autodiff and parity | Part 06, B06–B07 | Autograd passes finite-difference checks (add, multiply, matmul, ReLU, cross-entropy); NumPy and PyTorch MLPs with identical initial weights match loss within 1e-5 (float32) for 10 steps |
| M3 Vision and text | Parts 07–08, B08–B09 | NumPy convolution matches PyTorch within 1e-5; CNN beats the majority baseline; BPE round-trips mixed Korean, English and emoji text losslessly and reports token fertility per language |
| M4 Transformer and generative | Parts 09–12 (through pretraining), B10–B12 | Changing token t+1 changes no logit up to t; resumed training matches uninterrupted loss within tolerance; validation perplexity falls; 2D diffusion reproduces the target distribution |
| M5 Adaptation | Parts 12–13, B13–B14 | Base weights stay frozen; under 5% of parameters train; held-out metric improves; tabular RL reaches the goal; a preference step raises the chosen-vs-rejected margin |
| M6 Systems and evaluation | Parts 14–17, B15–B17 | Cached and uncached greedy output match, with measured speedup; INT8 error within a documented bound; model runs offline; RAG reports Recall@k, latency and peak RAM; ablation reports mean ± standard deviation over 3 seeds |

## Safe artifacts

Pin revisions, licenses, checksums and download sizes; prefer ungated, openly licensed assets; do not load untrusted pickle files; keep remote code off; work offline after setup. See [AGENTS.md](../AGENTS.md#security). For Korean text, normalize Unicode deliberately before tokenizing ([Unicode UAX #15](https://unicode.org/reports/tr15/)) and test both composed and decomposed Hangul.
