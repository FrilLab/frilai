# FrilAI curriculum registry

The **canonical** list of parts and chapters: IDs, slugs, scopes, prerequisites and status. Other files link here instead of copying it. 한국어 장 제목은 `제목` 열에 있습니다.

This is the map of the book: 19 core parts and 7 reserved tracks. Chapters are written in prerequisite order (see [ROADMAP.md](ROADMAP.md)); the `Status` column shows where each chapter stands.

## ID and path rules

- Part directory `PP-part-slug/`, chapter file `CC-chapter-slug.md`, chapter ID `PP-CC`. The slug is part of the path, not of the ID.
- Paths are identical in both trees, e.g. `ko/05-classical-ml/02-linear-regression.md` and `en/05-classical-ml/02-linear-regression.md`. Slugs are ASCII kebab-case English.
- A part index is `PP-part-slug/README.md` in each tree.
- Core parts use `00`–`19`, optional tracks `20`–`29`; `99-appendices/` is reserved.
- Once a chapter is published, its ID and slug never change.
- A new chapter takes the next free number in its part, so reading order (part README, this file) may differ from ID order.
- Removed IDs are retired and never reused.

## Columns

| Column | Meaning |
|---|---|
| Prerequisites | Direct prerequisites only; earlier ones are implied. |
| Status | `planned`, `draft`, `review` or `published`. |
| Parity | Last date Korean and English were checked for equivalence. |
| Reviewed | Last date the chapter passed [review](standards/REVIEW.md). |

Chapter files carry no front matter. Language follows from the tree; glossary terms are tracked in the `Defined in` column of [TERMINOLOGY.md](standards/TERMINOLOGY.md).

## Part prerequisite graph

Solid arrow: every chapter of the target part depends on the source part, directly or through other chapters. Dashed arrow: only some chapters do; the label names those that depend on it directly. Dashed arrows to the reserved tracks are branch points. The graph shows the main and most important conditional dependencies, not every one; the chapter tables below are authoritative.

```mermaid
flowchart TD
  P00["00 Orientation"] --> P01["01 Computing"]
  P00 --> P02["02 Programming"]
  P00 --> P03["03 Mathematics"]
  P02 -.->|"03-02, 03-07"| P03
  P02 --> P04["04 Data"]
  P02 --> P05["05 Classical ML"]
  P03 --> P05
  P04 --> P05
  P05 --> P06["06 Deep Learning"]
  P08["08 NLP"] --> P09["09 Transformers"]
  P06 --> P11["11 Generative Models"]
  P06 --> P13["13 RL"]
  P05 --> P14["14 Inference and Systems"]
  P05 --> P15["15 Applications"]
  P06 --> P09
  P04 --> P18["18 Capstones"]
  P05 --> P18
  P06 --> P18
  P06 -.->|"07-02, 07-03, 07-04"| P07["07 Vision"]
  P06 -.->|"08-05, 08-06"| P08
  P09 -.->|"10-03, 10-05"| P10["10 Language Models"]
  P07 -.->|"11-06, 11-07"| P11
  P10 -.->|"12-01, 12-03"| P12["12 Training"]
  P10 -.->|"14-02, 14-03"| P14
  P10 -.->|"15-03, 15-04"| P15
  P05 -.->|"16-01, 16-05"| P16["16 Evaluation and Responsibility"]
  P05 -.->|"17-01, 17-02, 17-03"| P17["17 Research"]
  P01 -.->|"12-07, 12-09, 12-10"| P12
  P01 -.->|"14-02, 14-03"| P14
  P14 -.->|"15-05"| P15
  P08 -.->|"15-01"| P15
  P09 -.->|"07-07"| P07
  P10 -.->|"11-07"| P11
  P12 -.->|"13-07"| P13
  P10 -.->|"16-02, 16-07"| P16
  P12 -.->|"18-02, 18-03"| P18
  P14 -.->|"18-04"| P18
  P15 -.->|"18-01, 18-04"| P18
  P16 -.->|"18-02, 18-03, 18-04"| P18
  P17 -.->|"18-02"| P18
  P02 -.-> T20["20 C/C++"]
  P02 -.-> T21["21 Rust"]
  T20 -.-> T22["22 CUDA"]
  P06 -.-> T22
  P06 -.-> T23["23 WebGPU"]
  P14 -.-> T24["24 Edge AI"]
  P12 -.-> T25["25 Distributed"]
  P14 -.-> T26["26 AI Compilers"]
  T20 -.-> T26
```

**Text description of the graph:** Part 00 comes first. Programming (02), mathematics (03) and data (04) lead into classical machine learning (05), and deep learning (06) builds on 05. Mathematics (03) opens from 00, and from 03-02 on it also draws on programming (02). From 06, branches go to vision (07), language (08, 09, 10) and reinforcement learning (13). Generative models (11) draw on 06 and 07. Training (12), inference (14) and applications (15) use language models for many, but not all, of their chapters: 14-01 and 15-05 do not need them. Computing (01) opens from 00 and feeds training (12) and inference (14). Evaluation (16) and research (17) can start after 05, and parts of 16 also draw on 10; both feed the capstones (18), which each have different prerequisites. Tracks 20 to 26 are reserved.

## CPU graduation route (to 18-01)

The shortest route to the core graduation project. It needs no chapter from parts 07–13. Every chapter listed is a direct or indirect prerequisite of 18-01.

- **00**: 00-01, 00-02, 00-03
- **02**: 02-01, 02-02, 02-03, 02-05, 02-06, 02-07
- **03**: 03-01, 03-02, 03-03, 03-05, 03-07, 03-08, 03-09, 03-10, 03-11
- **04**: 04-01, 04-02, 04-03
- **05**: 05-01, 05-02, 05-03, 05-04, 05-05
- **06**: 06-01, 06-02, 06-03
- **14**: 14-01
- **15**: 15-05
- **18**: 18-01

## Study in parallel

| After completing | Can run alongside each other | Exceptions |
|---|---|---|
| 00 | 01, 02, 03 (02 and 03 can run side by side) | 03-02 to 03-11 need 02-02 |
| 05 | 16-01, 17-01, 17-03 | none |
| 06 | 07-01–07-06, 08-01–08-08, 13-01–13-06 | 07-07 also needs 09-04; 13-07 also needs 12-05 |
| 10 | 12-01–12-10, 14-01–14-07 | 12-02 (and so 12-03–12-09) also needs 08-03; 12-07, 12-09, 12-10, 14-02 and 14-03 need chapters from 01; 14-04 needs 06-09; 14-05 needs 09-07 (and so 02-04) |
| 07 and 10 | 11-01–11-08 | 11-04 also needs 06-09; 11-05 also needs 03-06 |

## Suggested paths

| Path | Route |
|---|---|
| CPU graduation (**default starting route**) | The route above, ending at 18-01 |
| Language models | 00 → 02–05 (01 and 03 as needed) → 06 → 08 → 09 → 10 → 12 → 14 → 15, with 05-04 and 16 for evaluation |
| Vision first | 00 → 02–06 → 07 → 11 (07-07 also needs 09-04; 11-07 also needs 07-07 and 10-03) |
| Systems | Language models path, with 01 in depth and 14; later tracks 20, 22, 26 |

## Parts and chapters

### 00 Orientation · 오리엔테이션 (`00-orientation`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 00-01 | what-is-ai | What is artificial intelligence? | 인공지능이란 무엇인가 | Definitions of AI, ML and DL; a brief history; what today's AI systems can and cannot do. *(pilot 1)* | none | draft | 2026-12-22 | 2026-12-22 |
| 00-02 | how-machines-learn | How does a machine learn? | 기계는 어떻게 학습하는가 | Starts with an on-ramp before the first runnable example: installing the Python interpreter, using the terminal, running a script, a loop, a function. Then a stdlib constant predictor chosen by training MSE, using arithmetic only: examples, labels, loss, a baseline declared in advance and evaluated on the same held-out inputs, and why two held-out points are weak evidence. *(pilot 2)* | 00-01 | draft | 2026-12-22 | 2026-12-22 |
| 00-03 | first-learning-algorithm | A first learning algorithm | 첫 번째 학습 알고리즘 | Fit `y = wx + b` by gradient descent in stdlib Python, guided line by line; the update rule is a labeled Simplification, checked with a finite-difference slope (full derivation: 05-02); ends with a held-out comparison, on the same inputs, against the 00-02 baseline declared in advance. *(pilot 3)* | 00-02 | draft | 2026-12-22 | 2026-12-22 |
| 00-04 | ai-landscape | The AI landscape | AI의 지형 | Training from scratch vs fine-tuning vs pretrained inference; educational vs industrial scale. | 00-02 | draft | 2026-12-22 | — |
| 00-05 | how-to-use-this-book | How to use this book | 이 책을 사용하는 방법 | Paths, prerequisites, evidence labels, exercises, hardware expectations. | 00-01 | draft | 2026-12-22 | — |

### 01 Computing and Hardware · 컴퓨터와 하드웨어 (`01-computing`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 01-01 | how-computers-work | How computers work | 컴퓨터의 작동 원리 | CPU, memory hierarchy, storage, OS, processes. | 00-01, 00-02 | draft | — | — |
| 01-02 | number-representation | Number representation | 수의 표현 | Binary, integers, IEEE 754 floating point, a preview of fp16/bf16/int8. | 01-01 | draft | — | — |
| 01-03 | parallelism-and-accelerators | Parallelism and accelerators | 병렬 처리와 가속기 | SIMD, multicore, GPU and NPU concepts; when they help and when they don't. | 01-01 | draft | — | — |
| 01-04 | memory-and-bandwidth | Memory and bandwidth | 메모리와 대역폭 | Why AI workloads are often memory-bound; arithmetic-intensity estimates. | 00-02, 01-03 | draft | — | — |
| 01-05 | command-line-and-filesystems | Command line and file systems | 명령줄과 파일 시스템 | Shell basics on macOS, Linux and Windows; paths, environment variables. | 00-02 | draft | — | — |
| 01-06 | version-control | Version control | 버전 관리 | Git basics and a reproducible project layout. | 00-02, 01-05 | draft | — | — |

### 02 Programming Fundamentals · 프로그래밍 기초 (`02-programming`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 02-01 | python-basics | Python basics | 파이썬 기초 | Running a script, values, control flow, functions. | 00-03 | draft | 2026-12-22 | — |
| 02-02 | python-data-structures | Python data structures | 파이썬 자료 구조 | Lists, dicts, sets, tuples, comprehensions, mutability. | 02-01 | draft | 2026-12-22 | — |
| 02-03 | modules-and-environments | Modules and environments | 모듈과 실행 환경 | Virtual environments, packages, version pinning, OS differences. | 02-02 | draft | 2026-12-22 | — |
| 02-04 | algorithms-and-complexity | Algorithms and complexity | 알고리즘과 복잡도 | Big-O, searching, sorting, recursion, hashing. | 02-02 | draft | 2026-12-22 | — |
| 02-05 | numpy-arrays | NumPy arrays | NumPy 배열 | ndarray, dtypes, shapes, broadcasting, reduction axes, vectorization. | 02-02, 02-03 | draft | 2026-12-22 | — |
| 02-06 | debugging-and-testing | Debugging and testing | 디버깅과 테스트 | Tracebacks, debugger, assertions, `unittest`. | 02-02 | draft | 2026-12-22 | — |
| 02-07 | files-and-text-encoding | Files and text encoding | 파일과 문자 인코딩 | CSV, JSON, binary files; UTF-8, code points and Hangul normalization (NFC/NFD). | 02-02 | draft | 2026-12-22 | — |
| 02-08 | performance-basics | Performance basics | 성능 기초 | Profiling, loops vs vectorization, memory use. | 02-05 | draft | 2026-12-22 | — |

### 03 Mathematics for AI · AI를 위한 수학 (`03-mathematics`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 03-01 | notation-and-functions | Notation and functions | 표기법과 함수 | Sets, functions, summation, indexing, logarithms; the book's notation table. | 00-01, 00-02 | draft | — | — |
| 03-02 | vectors-and-matrices | Vectors and matrices | 벡터와 행렬 | Vectors, matrices, products, norms, geometric meaning. | 02-02, 03-01 | draft | — | — |
| 03-03 | matrix-decompositions | Matrix decompositions | 행렬 분해 | Rank, eigendecomposition, SVD, projections, least squares. | 03-02 | draft | 2026-12-22 | — |
| 03-04 | tensors | Tensors | 텐서 | N-dimensional arrays, shapes, contractions, einsum notation. | 03-02 | draft | 2026-12-22 | — |
| 03-05 | derivatives-and-gradients | Derivatives and gradients | 도함수와 기울기 | Derivatives, partial derivatives, gradients, chain rule. | 03-02 | draft | 2026-12-22 | — |
| 03-06 | multivariable-calculus | Multivariable calculus | 다변수 미적분 | Jacobians, Hessians, Taylor approximation, basic matrix calculus. | 03-05 | draft | 2026-12-22 | — |
| 03-07 | probability | Probability | 확률 | Random variables, distributions, conditional probability, expectation, base rates, Bayes' rule. | 02-02, 03-01 | draft | 2026-12-22 | — |
| 03-08 | statistics | Statistics | 통계 | Summary statistics, estimation, derivative-based MLE, confidence intervals, tests, bootstrap. | 03-05, 03-07 | draft | 2026-12-22 | — |
| 03-09 | information-theory | Information theory | 정보 이론 | Entropy, cross-entropy, KL divergence, mutual information. | 03-07 | planned | — | — |
| 03-10 | numerical-stability | Numerical stability | 수치 안정성 | Overflow and underflow, log-sum-exp, stable softmax, conditioning, finite-difference gradient checking. | 03-05 | draft | 2026-12-22 | — |
| 03-11 | optimization | Optimization | 최적화 | Convexity, gradient descent, SGD, momentum, convergence assumptions. | 03-05 | draft | 2026-12-22 | — |

### 04 Data and Datasets · 데이터와 데이터셋 (`04-data`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 04-01 | data-collection | Data collection | 데이터 수집 | Sources, sampling, consent, licensing at collection time. | 02-02 | draft | 2026-12-22 | — |
| 04-02 | data-cleaning | Data cleaning | 데이터 정제 | Deterministic checks and cleaning: types, ranges, Unicode normalization, finding missing values and outliers, grouping duplicates. Nothing is fitted here. | 02-07, 04-01 | draft | 2026-12-22 | — |
| 04-03 | splits-and-leakage | Splits and leakage | 데이터 분할과 누수 | Train/validation/test, cross-validation, group and temporal splits (duplicate groups stay together), leakage patterns; split before any fitted cleaning or preprocessing. | 02-05, 04-01, 04-02 | planned | — | — |
| 04-04 | feature-engineering | Feature engineering | 특성 공학 | Fitted steps after the split: imputation, outlier thresholds, encoding, scaling, constructed features; fitted on training data only. | 04-02, 04-03 | planned | — | — |
| 04-05 | bias-and-representativeness | Bias and representativeness | 편향과 대표성 | Sampling, label and measurement bias; data slices. | 04-01 | planned | — | — |
| 04-06 | documentation-and-provenance | Documentation and provenance | 문서화와 출처 관리 | Datasheets and data cards, lineage, dataset versioning. | 04-01 | planned | — | — |
| 04-07 | korean-and-multilingual-data | Korean and multilingual data | 한국어와 다국어 데이터 | Script, spacing (eojeol), encodings, available corpora and their licenses. | 02-07, 04-01 | planned | — | — |
| 04-08 | privacy-and-licensing | Privacy and licensing | 개인정보와 라이선스 | Personal data, limits of anonymization, dataset licenses, copyright. | 04-01 | planned | — | — |

### 05 Classical Machine Learning · 고전 머신러닝 (`05-classical-ml`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 05-01 | problem-framing | Problem framing | 문제 정의 | Supervised and unsupervised learning, regression and classification, baselines. | 00-03, 02-05, 03-08, 04-02, 04-03 | planned | — | — |
| 05-02 | linear-regression | Linear regression | 선형 회귀 | Residuals, closed form (assumes full column rank; otherwise a stable least-squares solver) and gradient descent, from scratch in NumPy; full derivation of the 00-03 update rule. | 03-02, 03-03, 03-05, 03-11, 05-01 | planned | — | — |
| 05-03 | logistic-regression | Logistic regression | 로지스틱 회귀 | Logits, sigmoid, cross-entropy computed stably from logits, from scratch. | 03-07, 03-09, 03-10, 05-02 | planned | — | — |
| 05-04 | evaluation-fundamentals | Evaluation fundamentals | 평가의 기초 | Metrics, confusion matrix, class prevalence, calibration (intro), thresholds, error bars, error analysis. | 03-08, 04-03, 05-03 | planned | — | — |
| 05-05 | generalization-and-regularization | Generalization and regularization | 일반화와 정규화(regularization) | Bias–variance, over- and underfitting, L1/L2. | 05-04 | planned | — | — |
| 05-06 | neighbors-trees-ensembles | Neighbors, trees and ensembles | 최근접 이웃, 트리, 앙상블 | kNN, decision trees, random forests, boosting. | 05-05 | planned | — | — |
| 05-07 | kernels-and-svm | Kernels and SVMs | 커널과 SVM | Margins, kernels, SVM. | 03-03, 05-05 | planned | — | — |
| 05-08 | unsupervised-learning | Unsupervised learning | 비지도 학습 | k-means, PCA, Gaussian mixtures (intro). | 03-03, 05-01 | planned | — | — |
| 05-09 | model-selection | Model selection | 모델 선택 | Hyperparameter search, nested cross-validation. | 05-05 | planned | — | — |
| 05-10 | scikit-learn-mapping | Mapping to scikit-learn | scikit-learn 대응 | Mapping the from-scratch code to a library (`T1 + scikit-learn`). | 05-04 | planned | — | — |

### 06 Deep Learning Foundations · 딥러닝 기초 (`06-deep-learning`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 06-01 | perceptron-to-mlp | From perceptron to MLP | 퍼셉트론에서 MLP까지 | Neurons, activations, multilayer perceptrons. | 05-03, 05-05 | planned | — | — |
| 06-02 | backpropagation-by-hand | Backpropagation by hand | 손으로 하는 역전파 | Deriving backpropagation on a small network; shape checks. | 03-05, 06-01 | planned | — | — |
| 06-03 | numpy-neural-network | A neural network in NumPy | NumPy로 만드는 신경망 | A full MLP training loop in NumPy. | 06-02 | planned | — | — |
| 06-04 | automatic-differentiation | Automatic differentiation | 자동 미분 | A tiny reverse-mode autodiff engine, verified by finite differences. | 03-10, 06-02 | planned | — | — |
| 06-05 | optimizers | Optimizers | 옵티마이저 | SGD, momentum, Adam, learning-rate schedules. | 03-11, 06-03 | planned | — | — |
| 06-06 | initialization-and-normalization | Initialization and normalization | 초기화와 정규화(normalization) | Initialization schemes, batch and layer normalization. | 06-03 | planned | — | — |
| 06-07 | regularization-in-deep-learning | Regularization in deep learning | 딥러닝의 정규화(regularization) | Dropout, weight decay, augmentation, early stopping. | 05-05, 06-03 | planned | — | — |
| 06-08 | pytorch-fundamentals | PyTorch fundamentals | PyTorch 기초 | Tensors, autograd, `nn.Module`, mapped to the from-scratch code. | 06-03, 06-04 | planned | — | — |
| 06-09 | training-and-debugging | Training and debugging | 학습과 디버깅 | Loss curves, overfitting one batch, seeds, determinism. | 06-08 | planned | — | — |

### 07 Computer Vision · 컴퓨터 비전 (`07-vision`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 07-01 | images-as-data | Images as data | 데이터로서의 이미지 | Pixels, channels, color spaces, preprocessing. | 02-05 | planned | — | — |
| 07-02 | convolution-from-scratch | Convolution from scratch | 합성곱 직접 구현하기 | Convolution and pooling in NumPy. | 06-03, 07-01 | planned | — | — |
| 07-03 | cnn-architectures | CNN architectures | CNN 구조 | Key ideas from LeNet to residual networks. | 06-06, 07-02 | planned | — | — |
| 07-04 | image-classifier-on-cpu | An image classifier on CPU | CPU에서 이미지 분류기 학습 | Training a small classifier on consumer hardware. | 06-08, 07-03 | planned | — | — |
| 07-05 | transfer-learning | Transfer learning | 전이 학습 | Opens with checking a pretrained file (source, license, checksum, data-only format; full treatment in 04-08 and 14-01), then reuses pretrained backbones. | 07-04 | planned | — | — |
| 07-06 | detection-and-segmentation | Detection and segmentation | 객체 탐지와 분할 | Task overview, metrics, representative approaches. | 07-03 | planned | — | — |
| 07-07 | vision-transformers | Vision transformers | 비전 트랜스포머 | Patch embeddings. | 07-03, 09-04 | planned | — | — |

### 08 Natural Language Processing · 자연어 처리 (`08-nlp`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 08-01 | text-as-data | Text as data | 데이터로서의 텍스트 | Characters, words, corpora, normalization. | 02-07 | planned | — | — |
| 08-02 | tokenization | Tokenization | 토큰화 | Word, character and subword tokenization (BPE, WordPiece, Unigram). | 08-01 | planned | — | — |
| 08-03 | korean-tokenization | Korean tokenization | 한국어 토큰화 | Morphemes, eojeol, morphological analyzers vs subword trade-offs; mixed Korean/English input. | 08-02 | planned | — | — |
| 08-04 | bag-of-words-and-tf-idf | Bag of words and TF-IDF | 단어 가방과 TF-IDF | Sparse representations and a baseline classifier. | 05-04, 08-02 | planned | — | — |
| 08-05 | word-embeddings | Word embeddings | 단어 임베딩 | Distributional semantics; a small word2vec from scratch. | 06-03, 08-02 | planned | — | — |
| 08-06 | recurrent-networks | Recurrent networks | 순환 신경망 | RNN, LSTM, GRU; vanishing gradients. | 06-08, 08-05 | planned | — | — |
| 08-07 | sequence-to-sequence | Sequence-to-sequence models | 시퀀스-투-시퀀스 모델 | Encoder–decoder models and why attention was introduced. | 08-06 | planned | — | — |
| 08-08 | nlp-evaluation | NLP evaluation | 자연어 처리 평가 | Task metrics and their limits, including for Korean. | 05-04, 08-03 | planned | — | — |

### 09 Attention and Transformers · 어텐션과 트랜스포머 (`09-transformers`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 09-01 | attention-mechanism | The attention mechanism | 어텐션 메커니즘 | Query, key, value; logits and stable softmax; the intuition. | 03-10, 08-07 | planned | — | — |
| 09-02 | self-attention-from-scratch | Self-attention from scratch | 셀프 어텐션 직접 구현하기 | Scaled dot-product self-attention in NumPy. | 09-01 | planned | — | — |
| 09-03 | multi-head-and-positions | Multiple heads and positions | 멀티 헤드와 위치 정보 | Multi-head attention, positional encodings. | 09-02 | planned | — | — |
| 09-04 | transformer-block | The Transformer block | 트랜스포머 블록 | Residuals, layer norm, feed-forward, masking; includes a NumPy reference block. | 06-06, 09-03 | planned | — | — |
| 09-05 | architecture-variants | Architecture variants | 구조의 변형 | Encoder-only, decoder-only, encoder–decoder. | 09-04 | planned | — | — |
| 09-06 | transformer-in-pytorch | A Transformer in PyTorch | PyTorch로 만드는 트랜스포머 | Reimplementation in PyTorch; forward-pass parity with the NumPy reference block of 09-04. | 06-08, 09-04 | planned | — | — |
| 09-07 | attention-efficiency | Attention efficiency | 어텐션의 효율성 | Complexity, KV cache (intro), overview of efficient variants. | 02-04, 09-04 | planned | — | — |

### 10 Language Models · 언어 모델 (`10-language-models`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 10-01 | language-modeling-objective | The language-modeling objective | 언어 모델링의 목표 | Conditional likelihood, next-token prediction, perplexity and when it is comparable. | 03-07, 03-09, 08-02 | planned | — | — |
| 10-02 | n-gram-models | N-gram models | N-그램 모델 | Counting, smoothing, limits. | 10-01 | planned | — | — |
| 10-03 | neural-language-models | Neural language models | 신경망 언어 모델 | From MLP language models to Transformer language models. | 08-05, 09-04, 10-01 | planned | — | — |
| 10-04 | decoding | Decoding | 디코딩 | Greedy, beam search, temperature, top-k and top-p sampling. | 10-03 | planned | — | — |
| 10-05 | small-gpt-from-scratch | A small GPT from scratch | 작은 GPT 직접 만들기 | A decoder-only language model trained on CPU-sized data. | 09-06, 10-03 | planned | — | — |
| 10-06 | scaling | Scaling | 스케일링 | Scaling-law evidence and what remains open, with claims labeled. | 10-05 | planned | — | — |
| 10-07 | llm-landscape | The LLM landscape | LLM 지형 | Open-weight vs closed models, model cards, licenses. Dated. | 10-05 | planned | — | — |

### 11 Generative Models · 생성 모델 (`11-generative-models`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 11-01 | generative-modeling | Generative modeling | 생성 모델링 | Explicit vs implicit density models; what "generative" means. | 03-09, 06-03 | planned | — | — |
| 11-02 | autoencoders | Autoencoders | 오토인코더 | Bottlenecks, reconstruction, representation learning. | 06-08 | planned | — | — |
| 11-03 | variational-autoencoders | Variational autoencoders | 변분 오토인코더 | Expectations and KL divergence, ELBO, reparameterization. | 03-09, 11-01, 11-02 | planned | — | — |
| 11-04 | gans | Generative adversarial networks | 생성적 적대 신경망 | Adversarial training, instability, mode collapse. | 11-01, 06-09 | planned | — | — |
| 11-05 | normalizing-flows | Normalizing flows | 정규화 흐름 | Change of variables (short chapter). | 03-06, 11-01 | planned | — | — |
| 11-06 | diffusion-models | Diffusion models | 확산 모델 | Gaussian noising, the reverse process, a small diffusion model. | 07-02, 11-01 | planned | — | — |
| 11-07 | multimodal-models | Multimodal models | 멀티모달 모델 | Contrastive image–text learning, vision–language models. | 07-07, 10-03 | planned | — | — |
| 11-08 | evaluating-generative-models | Evaluating generative models | 생성 모델 평가 | Likelihood, sample-based metrics and their pitfalls. | 05-04, 11-01 | planned | — | — |

### 12 Model Training · 모델 학습 (`12-training`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 12-01 | training-regimes | Training regimes | 학습 방식 | From scratch vs continued pretraining vs fine-tuning vs inference only. | 10-03 | planned | — | — |
| 12-02 | tokenizer-training | Tokenizer training | 토크나이저 학습 | Training a BPE or Unigram tokenizer, including Korean; fit on the training corpus only. | 04-03, 08-03 | planned | — | — |
| 12-03 | pretraining | Pretraining | 사전 학습 | Data pipeline, duplicates and contamination, objective, monitoring; small-scale pretraining. | 10-05, 12-01, 12-02 | planned | — | — |
| 12-04 | fine-tuning | Fine-tuning | 미세 조정 | Full fine-tuning, catastrophic forgetting. | 12-03 | planned | — | — |
| 12-05 | instruction-tuning | Instruction tuning | 지시 튜닝 | Supervised fine-tuning data formats, chat templates, data quality. | 12-04 | planned | — | — |
| 12-06 | parameter-efficient-fine-tuning | Parameter-efficient fine-tuning | 파라미터 효율적 미세 조정 | Adapters and LoRA; memory trade-offs. | 03-03, 12-04 | planned | — | — |
| 12-07 | mixed-precision-and-memory | Mixed precision and memory | 혼합 정밀도와 메모리 | fp16/bf16, gradient accumulation, activation checkpointing. | 01-02, 12-03 | planned | — | — |
| 12-08 | checkpoints-and-experiments | Checkpoints and experiments | 체크포인트와 실험 관리 | Saving, validating and resuming checkpoints; experiment logs. | 12-03 | planned | — | — |
| 12-09 | distributed-training-basics | Distributed training basics | 분산 학습 기초 | Data, tensor and pipeline parallelism concepts. | 01-03, 12-03 | planned | — | — |
| 12-10 | resource-estimation | Resource estimation | 자원 추정 | FLOPs, memory, time and cost estimation. | 01-04, 12-01 | planned | — | — |

### 13 Reinforcement Learning · 강화 학습 (`13-reinforcement-learning`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 13-01 | rl-problem | The RL problem | 강화 학습 문제 | Agents, environments, MDPs, trajectories, returns, credit assignment. | 03-07, 06-01 | planned | — | — |
| 13-02 | bandits | Bandits | 밴딧 문제 | Exploration vs exploitation. | 13-01 | planned | — | — |
| 13-03 | dynamic-programming | Dynamic programming | 동적 계획법 | Value iteration, policy iteration. | 13-01 | planned | — | — |
| 13-04 | temporal-difference | Temporal-difference learning | 시간차 학습 | TD learning, SARSA, Q-learning. | 13-03 | planned | — | — |
| 13-05 | policy-gradients | Policy gradients | 정책 경사법 | REINFORCE, baselines, actor–critic. | 06-08, 13-01 | planned | — | — |
| 13-06 | deep-rl | Deep reinforcement learning | 심층 강화 학습 | Function approximation, DQN-style methods. | 06-09, 13-04 | planned | — | — |
| 13-07 | preference-learning | Preference learning | 선호 학습 | Preference data and objectives, reward models, RL-based optimization (RLHF), direct preference optimization. | 12-05, 13-05 | planned | — | — |

### 14 Inference and AI Systems · 추론과 AI 시스템 (`14-inference-systems`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 14-01 | serialization-and-formats | Serialization and formats | 직렬화와 파일 형식 | Weight formats and their safety (pickle vs data-only formats). | 02-07, 05-02 | planned | — | — |
| 14-02 | inference-engines | Inference engines | 추론 엔진 | What an engine does: graphs, kernels, runtimes. | 01-01, 10-03, 14-01 | planned | — | — |
| 14-03 | quantization | Quantization | 양자화 | Integer and low-bit quantization, accuracy trade-offs. | 01-02, 10-03, 14-01 | planned | — | — |
| 14-04 | pruning-and-distillation | Pruning and distillation | 가지치기와 지식 증류 | Sparsity, knowledge distillation. | 06-09 | planned | — | — |
| 14-05 | batching-and-caching | Batching and caching | 배치 처리와 캐싱 | KV cache, batching, memory planning. | 09-07, 14-02 | planned | — | — |
| 14-06 | local-and-offline-inference | Local and offline inference | 로컬·오프라인 추론 | Running models on a laptop without network access. | 14-01, 14-03 | planned | — | — |
| 14-07 | benchmarking-inference | Benchmarking inference | 추론 벤치마크 | Honest latency and throughput measurement. | 03-08, 14-02 | planned | — | — |

### 15 Applications and Deployment · 응용과 배포 (`15-applications`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 15-01 | embeddings-and-similarity | Embeddings and similarity | 임베딩과 유사도 | Sentence embeddings, similarity measures. | 08-05, 09-04 | planned | — | — |
| 15-02 | vector-search | Vector search | 벡터 검색 | Exact and approximate nearest-neighbor search. | 15-01 | planned | — | — |
| 15-03 | retrieval-augmented-generation | Retrieval-augmented generation | 검색 증강 생성 | Retrieval pipelines and their evaluation; retrieved text is untrusted. | 10-04, 15-02 | planned | — | — |
| 15-04 | tools-and-agents | Tools and agents | 도구와 에이전트 | Tool calling, agent loops, failure modes, confirmation before side effects. | 10-04, 15-03 | planned | — | — |
| 15-05 | serving | Serving | 모델 서빙 | A local teaching service, not for production: HTTP on loopback (stdlib first), input validation, error handling, timeouts, resource limits, smoke test. | 02-06, 02-07, 14-01 | planned | — | — |
| 15-06 | monitoring | Monitoring | 모니터링 | Drift, logging, feedback, maintenance. | 05-04, 15-05 | planned | — | — |
| 15-07 | application-security | Application security | 애플리케이션 보안 | Prompt injection, data exfiltration, untrusted model files. | 15-03, 15-05 | planned | — | — |

### 16 Evaluation, Safety and Responsible AI · 평가, 안전, 책임 있는 AI (`16-evaluation-responsibility`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 16-01 | evaluation-design | Evaluation design | 평가 설계 | Matching the evaluation to the claim being made. | 05-04 | planned | — | — |
| 16-02 | benchmarks-and-contamination | Benchmarks and contamination | 벤치마크와 데이터 오염 | Benchmark validity, test-set contamination. | 10-01, 16-01 | planned | — | — |
| 16-03 | statistical-evaluation | Statistical evaluation | 통계적 평가 | Significance, variance across seeds, confidence intervals. | 03-08, 16-01 | planned | — | — |
| 16-04 | robustness-and-shift | Robustness and distribution shift | 강건성과 분포 변화 | Defensive focus: distribution shift and adversarial examples, with the evaluation assumptions and mitigations stated. | 06-03, 16-01 | planned | — | — |
| 16-05 | fairness | Fairness | 공정성 | Definitions, their incompatibilities, measurement. | 04-05, 05-04 | planned | — | — |
| 16-06 | interpretability | Interpretability | 해석 가능성 | Feature attribution, probing, limits (attention weights alone are not an explanation). | 06-09, 09-02 | planned | — | — |
| 16-07 | safety-and-misuse | Safety and misuse | 안전과 오용 | Misuse, harmful outputs, red-teaming basics. | 10-04 | planned | — | — |
| 16-08 | law-licenses-privacy | Law, licenses and privacy | 법, 라이선스, 개인정보 | Model and dataset licenses, privacy law overview. Dated, not legal advice. | 04-08 | planned | — | — |
| 16-09 | environmental-and-social-impact | Environmental and social impact | 환경과 사회에 미치는 영향 | Energy and compute footprint, labor, access. | 00-04 | planned | — | — |

### 17 Research Methodology · 연구 방법론 (`17-research`)

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 17-01 | reading-papers | Reading papers | 논문 읽기 | Structure, skepticism, finding primary sources. | 05-04 | planned | — | — |
| 17-02 | reproducing-results | Reproducing results | 결과 재현 | Reimplementing a paper result and reporting gaps. | 05-09, 17-01 | planned | — | — |
| 17-03 | experimental-design | Experimental design | 실험 설계 | Baselines, ablations, controls. | 05-04 | planned | — | — |
| 17-04 | reporting | Reporting | 결과 보고 | Writing up results, figures, limitations. | 17-03 | planned | — | — |
| 17-05 | open-science-and-ethics | Open science and ethics | 오픈 사이언스와 윤리 | Sharing code, data and models responsibly. | 04-08 | planned | — | — |

### 18 Capstone Projects · 캡스톤 프로젝트 (`18-capstones`)

Each capstone can start as soon as its own prerequisites are done. Smaller builds (linear regression, NumPy network, autodiff, small CNN, Korean tokenizer) live inside their parts.

| ID | Slug | Title | 제목 | Scope | Prerequisites | Status | Parity | Reviewed |
|---|---|---|---|---|---|---|---|---|
| 18-01 | core-graduation-project | Core graduation project | 핵심 졸업 프로젝트 | On CPU: train a small model, evaluate it against a baseline, analyze failures, serve it locally. | 04-03, 05-04, 06-03, 15-05 | planned | — | — |
| 18-02 | bilingual-mini-lm | Bilingual mini language model | 이중 언어 미니 언어 모델 | From random initialization: tokenizer, Transformer, pretraining, 3-seed ablation. | 12-02, 12-03, 12-08, 16-03, 17-03 | planned | — | — |
| 18-03 | fine-tune-open-model | Fine-tune an open model | 공개 모델 미세 조정 | Fine-tune an openly licensed model with PEFT and evaluate it (`T2 + transformers, peft`). | 12-06, 16-01, 16-08 | planned | — | — |
| 18-04 | local-document-assistant | Local document assistant | 로컬 문서 도우미 | Offline: quantized inference, retrieval and evaluation. | 14-03, 14-06, 15-03, 16-01 | planned | — | — |

## Optional tracks (reserved, post-v1)

IDs `20`–`26` are reserved. No chapters are defined and no roadmap work happens on them before core v1.

| Part | Slug | Track | 제목 | Branch point | Status |
|---|---|---|---|---|---|
| 20 | 20-c-cpp | C and C++ for AI | AI를 위한 C와 C++ | after 02 | reserved |
| 21 | 21-rust | Rust for AI | AI를 위한 Rust | after 02 | reserved |
| 22 | 22-cuda | GPU programming with CUDA (needs NVIDIA hardware) | CUDA GPU 프로그래밍 | after 06 and 20 | reserved |
| 23 | 23-webgpu | WebGPU compute | WebGPU 연산 | after 06, ideally 14 | reserved |
| 24 | 24-edge-ai | Edge and embedded AI | 엣지·임베디드 AI | after 14 | reserved |
| 25 | 25-distributed-systems | Distributed systems for training and serving | 학습·서빙을 위한 분산 시스템 | after 12 | reserved |
| 26 | 26-ai-compilers | AI compilers and kernel generation | AI 컴파일러와 커널 생성 | after 14 and 20 | reserved |

## Retired IDs

| ID | Slug | Retired on | Reason |
|---|---|---|---|
| — | — | — | None so far |
