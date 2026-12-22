# Reproducibility standard

## Dependency tiers

Every chapter with code declares one tier and imports nothing from a higher tier.

| Tier | Allowed |
|---|---|
| T0 | Python standard library |
| T1 | T0 + NumPy |
| T2 | T1 + PyTorch (CPU by default) |
| T3 | T2 + a scoped local runtime (`tokenizers`, `sentencepiece`, `llama.cpp` CLI) |

**Chapter-scoped libraries.** When a named library, or a small coupled set, is part of the chapter's stated objective, that chapter may add it on top of its tier, written for example `T1 + scikit-learn` (05-10) or `T2 + transformers, peft` (18-03).

- Declare every package the chapter imports directly, and pin each in its Compute and environment section.
- The CI workflow or `tools/check_book.py` installs the pinned versions; report the resolved transitive versions in the pull request.
- Load models safely: safetensors weights, `trust_remote_code=False`, a pinned revision.
- The libraries do not become part of the tier for any other chapter.

## Version policy

The ranges are **candidate bounds**, not a tested stack. Only combinations recorded in the baseline table below have been run.

| Component | Policy |
|---|---|
| Python, T1–T3 | 3.12–3.14 |
| Python, T0 chapters | ≥ 3.10 |
| NumPy | ≥ 2.0, < 3.0 |
| PyTorch | ≥ 2.4, < 3.0; CPU build by default |

- Installation instructions in chapters recommend a release inside the T1–T3 window.
- Before changing the version policy or setup commands, check live PyPI and the PyTorch CPU index, and run `smoke_test.py` in a clean venv.
- 3.11 is not supported for T1 and above: NumPy 2.5.5 and scikit-learn 1.10.0 require Python ≥ 3.12 (PyPI, checked 2026-12-22).
- 3.15: a full install and smoke test worked on macOS arm64 from PyPI (baseline table). Full support is pending: on 2026-12-22 the PyTorch CPU index had no MarkupSafe wheel for CPython 3.15, so pip resolved it to a source distribution.

## Operating systems

| Level | Platforms | Meaning |
|---|---|---|
| 1 | Linux x86_64 (Ubuntu 22.04/24.04 or equivalent); macOS arm64 (Apple Silicon, 8–16 GB; **macOS 14+ for T2**, the minimum of the PyTorch 2.16.0 wheels) | Required for a milestone |
| 2 | Windows 11 x86_64 (PowerShell, WSL2) | Supported; verified per milestone, best effort per pull request |
| 3 | Linux arm64, macOS Intel, ROCm and DirectML GPUs | Community supported |

Open the project's UTF-8 **text** files with `encoding="utf-8"`. Open binary files in binary mode without an encoding argument and decode explicitly where needed ([`open` documentation](https://docs.python.org/3.12/library/functions.html#open)). `PYTHONUTF8=1` (UTF-8 mode) changes Python's default encodings, which helps with Korean text on Windows systems that use a legacy code page; it does not convert files saved in another encoding.

## Environment baseline

No package manifest is used. This table records only combinations that were actually run. A container row records the image tag, the per-platform manifest digest, whether it ran natively or emulated on the host architecture, and that native hardware remains untested where that is so.

| Platform | Python | NumPy | PyTorch | What was run | Date |
|---|---|---|---|---|---|
| macOS 27.2.1 arm64 (Apple M2, 8 GB) | 3.14.5 | 2.5.5 | 2.16.0 | `smoke_test.py` below, as written, in a clean venv with the documented pip commands: `smoke test passed`. Run in Forge's review. | 2026-12-22 |
| macOS 27.2.1 arm64 (Apple M2, 8 GB) | 3.15.0 | 2.5.5 | 2.16.0 | `smoke_test.py` below, as written, in a clean venv with the documented pip commands: `smoke test passed`. Run in Forge's review. Outside the supported window. | 2026-12-22 |
| Linux x86_64: Debian 13 container, **emulated on Apple M2 arm64**, `python:3.12-slim` (platform manifest `sha256:c0f2c86b…`) | 3.12.16 | 2.5.5 | 2.16.0+cpu | `smoke_test.py` below, as written, in a clean venv with the documented Linux pip commands: `smoke test passed`. Native x86_64 hardware not yet tested. Run in Forge's review. | 2026-12-22 |
| Linux x86_64: Debian 13 container, **emulated on Apple M2 arm64**, `python:3.14-slim` (platform manifest `sha256:8548aabd…`) | 3.14.11 | 2.5.5 | 2.16.0+cpu | `smoke_test.py` below, as written, in a clean venv with the documented Linux pip commands: `smoke test passed`. Native x86_64 hardware not yet tested. Run in Forge's review. | 2026-12-22 |
| Linux arm64: Debian 13 container, native on Apple M2, `python:3.12-slim` (platform manifest `sha256:94f81d83…`) | 3.12.16 | 2.5.5 | 2.16.0+cpu | `smoke_test.py` below, as written, in a clean venv with the documented Linux pip commands: `smoke test passed`. Level 3 platform. Run in Forge's review. | 2026-12-22 |
| Linux arm64: Debian 13 container, native on Apple M2, `python:3.14-slim` (platform manifest `sha256:078a9749…`) | 3.14.11 | 2.5.5 | 2.16.0+cpu | `smoke_test.py` below, as written, in a clean venv with the documented Linux pip commands: `smoke test passed`. Level 3 platform. Run in Forge's review. | 2026-12-22 |
| Windows 11 x86_64 | — | — | — | not yet tested | — |

### Setup

Check the interpreter first. If the version is outside 3.12–3.14, use a supported one explicitly (for example `python3.14`, or `py -3.14` on Windows).

```bash
# macOS
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0"
```

```bash
# Linux
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0" --index-url https://download.pytorch.org/whl/cpu
```

```powershell
# Windows (PowerShell)
py -3 --version
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install "numpy>=2.0,<3.0"
python -m pip install "torch>=2.4,<3.0" --index-url https://download.pytorch.org/whl/cpu
```

The macOS `pip` commands were run in Forge's review (table above). The Linux commands were run as written in Debian 13 containers (including emulated x86_64) on 2026-12-22; native x86_64 hardware remains untested. The Windows commands are **unverified**: they have not been run as written, and Windows 11 remains untested.

Some minimal Ubuntu installs need `sudo apt install python3-venv` before `python3 -m venv` (Forge's observation, not reproduced in a recorded run; not seen in `python:*-slim`).

If PowerShell blocks `Activate.ps1`, run `.venv\Scripts\python.exe` directly in place of `python`, or allow local scripts for your user with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

A standalone script may also declare its requirements in a PEP 723 inline metadata comment.

### Smoke test (required on each OS)

A platform counts as tested for T2 only after this NumPy↔PyTorch array check passes on it and the baseline table records it. Save it as `smoke_test.py` outside the repository.

```python
import platform

import numpy as np
import torch

a = np.arange(4, dtype=np.float32)
t = torch.from_numpy(a)  # shares memory with a
t += 1
assert a.tolist() == [1.0, 2.0, 3.0, 4.0]

b = (t * 2).numpy()
assert b.dtype == np.float32
assert b.tolist() == [2.0, 4.0, 6.0, 8.0]

print("python", platform.python_version())
print("numpy", np.__version__)
print("torch", torch.__version__)
print("smoke test passed")
```

On success the last line is `smoke test passed`; the version lines above it depend on what is installed.

## Units

1 MB = 1,048,576 bytes (one mebibyte, MiB), the convention of the python.org release pages. Use it for download sizes and RAM.

## Hardware budget

| Item | Value | State |
|---|---|---|
| Memory floor for required builds | 8 GB RAM | adopted |
| Accelerator | none (CPU only) | adopted |
| Time ceiling per required build | 5 minutes | **provisional** until NumPy and PyTorch training builds are measured (the pilot programs ran in 0.01–0.03 s with about 14 MB) |
| Pilot | standard library only; no dependency or data downloads after interpreter setup | adopted |
| Quantized local inference (B15, 14-06, 18-04) on 8 GB RAM | at most about 1.5B parameters at 4-bit; 3B–7B only as a 16 GB+ option | estimate, unmeasured |

Call a topic "CPU-ready" only after RAM, runtime and download size are measured and recorded. Budgets for heavier topics are estimates until then. GPU work is an optional extension and never the only route to a core concept.

## Code in chapters and CI

GitHub Actions is the record that chapter code runs. Chapters hold no run records.

**Format.** A runnable program is a `python` fence, followed by **Expected output** (**예상 출력** in Korean) and a `text` fence with the exact standard output. A `python` fence with neither expected output nor a marker fails CI, so nothing is skipped silently. A snippet that is not a program uses a `text` fence.

**Markers.** Exceptions are declared with an HTML comment on the line directly above the `python` fence. Readers do not see it. Several markers can be combined with `;`.

| Marker | Meaning |
|---|---|
| `<!-- ci: continues -->` | Runs after the previous `python` blocks of the same chapter, in the same program. Expected output, if present, is only what this block adds. |
| `<!-- ci: no-output -->` | Runs, must exit with status 0 and prints nothing. |
| `<!-- ci: tolerance=1e-6 -->` | Numbers are compared with this absolute tolerance, other text exactly. Only for real floating-point differences between platforms. |
| `<!-- ci: expect-error=ValueError -->` | Must fail with this exception type. |
| `<!-- ci: localized -->` | Expected output may differ between `ko/` and `en/` because localized input data is the learning task. |
| `<!-- ci: skip: <reason> -->` | Not run, for example because the output depends on the machine. The reason is required and reviewers check it. |

**What CI checks** (`.github/workflows/verify.yml` and `tools/check_book.py`):

1. Every runnable block in `en/` and `ko/` runs on Ubuntu, macOS and Windows with Python 3.12 and 3.14, and its standard output is compared as above. NumPy and other packages are installed only when a chapter imports them, at pinned versions. Other Python versions are not tested by CI. Note: GitHub Actions `windows-latest` is Windows Server, not Windows 11.
2. Every chapter exists in both trees, code is identical apart from comments, and expected output is identical unless the block is marked `localized`.
3. Relative links and anchors resolve.
4. Syntax that GitHub Pages cannot render is absent ([Editorial](EDITORIAL.md#rendering-on-github-and-github-pages)).
5. Process content is absent from chapters ([Editorial](EDITORIAL.md#learning-content-only)).
6. Glossary IDs are unique.
7. Math renders on GitHub and GitHub Pages ([Editorial](EDITORIAL.md#math)): no quote mark directly touching `$`, no backslash before ASCII punctuation inside math except `\\` at the end of a display math line, no raw `|` inside math in a table cell, and no `$$` inside `<details>`.

Run `python3 tools/check_book.py` to check locally.

Rules:

- Expected output comes from running that exact code. Never write or edit it by hand. The author's run goes into the chapter and CI confirms it before review.
- Algorithm, identifiers, output format and printed output are identical in `ko/` and `en/`; only comments are translated (exception: `localized` above).
- *Observation* labels ([Editorial](EDITORIAL.md#evidence-labels)) point to code in the chapter.
- Where exact text results matter across platforms (for example Unicode fixtures), print `unicodedata.unidata_version` in the pull request's test run.
- A seed alone does not guarantee identical results; [PyTorch documents](https://docs.pytorch.org/docs/2.16/notes/randomness.html) that they can differ across releases and platforms. Check discrete invariants and use justified tolerances.
- Label illustrative output, and keep your reruns distinct from results reported by others.

## Builds

Builds live inside their parts; [capstones](../CURRICULUM.md) combine them. Which chapters exist is shown in [CURRICULUM.md](../CURRICULUM.md).

| ID | Part | Build | Tier |
|---|---|---|---|
| B01 | 00 | Two separate programs: constant predictor (00-02); `y = wx + b` by gradient descent (00-03) | T0 |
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

M0, M1 and M2 are strictly sequential. M3–M6 follow the prerequisite graph in [CURRICULUM.md](../CURRICULUM.md): a check for a branch (vision, text, generative, reinforcement learning, language models) applies only to that branch, and no branch is needed for 18-01. All thresholds are targets and have not been measured.

| Milestone | Scope | Exit criteria |
|---|---|---|
| M0 Foundations | Parts 00–03, B01–B03. Entry: a supported OS; no Python or ML assumed (the 00-02 on-ramp comes first). The pilot needs no downloads after interpreter setup; B03 installs NumPy | The M0 checks below |
| M1 Data and classical ML | Parts 04–05, B04–B05 | Deterministic split with no overlap; linear and logistic regression converge; metrics without ML libraries; an intentional leak inflates a metric and is then fixed |
| M2 Autodiff and parity | Part 06, B06–B07 | Autograd passes finite-difference checks (add, multiply, matmul, cross-entropy, and ReLU away from 0); NumPy and PyTorch MLPs with identical initial weights match loss within 1e-5 (float32) for 10 steps |
| M3 Vision and text | Parts 07–08, B08–B09 | Vision: NumPy convolution matches PyTorch within 1e-5 and the CNN beats the majority baseline. Text: without normalization, BPE round-trips the raw bytes exactly; with normalization, it returns exactly the normalized text; token fertility is reported per language |
| M4 Transformer and generative | Parts 09–11 and 12 through pretraining and checkpoints (12-08), B10–B12 | Language: changing token t+1 changes no logit up to t; resumed training matches uninterrupted loss within tolerance; validation perplexity falls. Generative: the diffusion check below |
| M5 Adaptation | Parts 12–13, B13–B14 | Adaptation: base weights stay frozen, under 5% of parameters train, held-out metric improves. Reinforcement learning: tabular RL reaches the goal; a preference step raises the chosen-vs-rejected margin |
| M6 Systems and evaluation | Parts 14–17, B15–B17 | Cached and uncached greedy output match, with measured speedup; INT8 error within a documented bound; model runs offline; RAG reports Recall@k, latency and peak RAM; ablation reports mean ± standard deviation over 3 seeds |

**M0 checks**, each run separately:

1. **Constant selection (00-02).** With training targets `[0, 2]` and candidates `[0, 1, 2]`, the training MSE values are 2, 1 and 2, so the program selects 1.
2. **Held-out comparison (00-02).** On held-out targets `[0, 0]`, the selected constant has MSE 1 and the zero baseline, declared in advance, has MSE 0.
3. **Gradient descent (00-03).** On a documented fixture with a stated learning rate, training loss decreases at each step; the finite-difference slope matches the update's slope within a stated tolerance; held-out loss is reported beside the 00-02 baseline on the same inputs. Beating the baseline is not required.
4. **Numerics (B03).** At smooth points, analytic and numerical gradients differ by less than 1e-6 (float64). The ReLU derivative at 0 is a documented convention, tested separately (a centered difference gives 0.5 there). Softmax of `[1000.0, 1001.0]` has no `nan` or `inf`.

**Diffusion check (M4, proposed and unmeasured).** Fix the 2D data distribution, the training set and the seeds. Draw two disjoint held-out real samples, A and B, of 2,000 points each, and generate 2,000 points G. Report all of the following on each of 3 seeds.

1. **Distribution distance.** Sliced 2-Wasserstein distance: project both point sets onto the same 128 seeded random unit directions; on each direction, take the root mean square difference of the sorted projections; report the root mean square over directions. Compare d(G, A) with the real-to-real baseline d(B, A).
2. **Anti-memorization.** For each point in G and in B, find the Euclidean (L2) distance to its nearest training point. Exact copies of training points fail. Report both distributions; G sitting markedly closer to the training set than B does indicates memorization.

No pass threshold is set yet. Before the check is used, calibrate the limits for both parts from measurements: they must accept independent real samples and reject deliberately broken generators (collapsed or dropped modes, shrunken variance, copied training points).

## Safe artifacts

Pin revisions, licenses, checksums and download sizes; prefer ungated, openly licensed assets; do not load untrusted pickle files; keep remote code off; work offline after setup. See [AGENTS.md](../AGENTS.md#security). For Korean text, normalize Unicode deliberately before tokenizing ([Unicode UAX #15, revision 58](https://www.unicode.org/reports/tr15/tr15-58.html)) and test both composed and decomposed Hangul.
