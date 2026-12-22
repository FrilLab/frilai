# FrilAI — English contents

**English** · [한국어](../ko/README.md)

[← Project home](../README.md)

> [!NOTE]
> 00-01, 00-02 and 00-03 are drafts; the code in 00-02 is verified on macOS only, and the code in 00-03 is not yet verified. Chapter titles below are listed without links until the chapter exists.

## The pilot

| ID | Chapter | What you will do | Status |
|---|---|---|---|
| 00-01 | [What is artificial intelligence?](00-orientation/01-what-is-ai.md) | Learn what AI, ML and DL mean, and what today's AI systems can and cannot do. | draft |
| 00-02 | [How does a machine learn?](00-orientation/02-how-machines-learn.md) | Set up Python and the terminal, then choose a constant predictor by its training error and compare it with a baseline, declared in advance, on the same held-out data. | draft |
| 00-03 | [A first learning algorithm](00-orientation/03-first-learning-algorithm.md) | Fit a line by gradient descent in plain Python, then compare with that baseline on the same held-out inputs. | draft |

The pilot uses only the Python standard library. After you install the interpreter, nothing else is downloaded: no packages and no data.

## Parts

Every chapter, with its prerequisites, is listed in the [curriculum](../CURRICULUM.md).

| Part | Title |
|---|---|
| 00 | [Orientation](00-orientation/README.md) |
| 01 | Computing and Hardware |
| 02 | [Programming Fundamentals](02-programming/README.md) |
| 03 | Mathematics for AI |
| 04 | Data and Datasets |
| 05 | Classical Machine Learning |
| 06 | Deep Learning Foundations |
| 07 | Computer Vision |
| 08 | Natural Language Processing |
| 09 | Attention and Transformers |
| 10 | Language Models |
| 11 | Generative Models |
| 12 | Model Training |
| 13 | Reinforcement Learning |
| 14 | Inference and AI Systems |
| 15 | Applications and Deployment |
| 16 | Evaluation, Safety and Responsible AI |
| 17 | Research Methodology |
| 18 | Capstone Projects |

Optional tracks `20`–`26` (C/C++, Rust, CUDA, WebGPU, edge AI, distributed systems, AI compilers) are reserved for after version 1.

## CPU graduation route

The shortest route to the core graduation project (18-01). It needs no chapter from parts 07–13.

- **00**: 00-01, 00-02, 00-03
- **02**: 02-01, 02-02, 02-03, 02-05, 02-06, 02-07
- **03**: 03-01, 03-02, 03-03, 03-05, 03-07, 03-08, 03-09, 03-10, 03-11
- **04**: 04-01, 04-02, 04-03
- **05**: 05-01, 05-02, 05-03, 05-04, 05-05
- **06**: 06-01, 06-02, 06-03
- **14**: 14-01
- **15**: 15-05
- **18**: 18-01

## Reading paths

| Path | Route |
|---|---|
| CPU graduation (**default starting route**) | The route above, ending at 18-01 |
| Language models | 00 → 02–05 (01 and 03 as needed) → 06 → 08 → 09 → 10 → 12 → 14 → 15, with 05-04 and 16 for evaluation |
| Vision first | 00 → 02–06 → 07 → 11 (07-07 also needs 09-04; 11-07 also needs 07-07 and 10-03) |
| Systems | Language models path, with 01 in depth and 14 |
