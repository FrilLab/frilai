# FrilAI — English contents

**English** · [한국어](../ko/README.md)

[← Project home](../README.md)

## Parts and chapters

Every chapter, with its prerequisites and status, is listed in the [curriculum](../CURRICULUM.md).

### Part 00: Orientation

[Part index](00-orientation/README.md)

- [00-01 What is artificial intelligence?](00-orientation/01-what-is-ai.md): Learn what AI, ML and DL mean, and what today's AI systems can and cannot do.
- [00-02 How does a machine learn?](00-orientation/02-how-machines-learn.md): Set up Python and the terminal, then choose a constant predictor by its training error and compare it with a baseline, declared in advance, on the same held-out data.
- [00-03 A first learning algorithm](00-orientation/03-first-learning-algorithm.md): Fit a line by gradient descent in plain Python, then compare with that baseline on the same held-out inputs.
- [00-04 The AI landscape](00-orientation/04-ai-landscape.md): Tell training from scratch, fine-tuning and pretrained inference apart, and compare them on a very small model.
- [00-05 How to use this book](00-orientation/05-how-to-use-this-book.md): Choose a reading path, follow prerequisites, read evidence labels and check what your computer needs.

Chapters 00-01 to 00-03 use only the Python standard library. After you install the interpreter, nothing else is downloaded: no packages and no data.

### Part 01: Computing and Hardware

[Part index](01-computing/README.md)

- [01-01 How computers work](01-computing/01-how-computers-work.md): See how the CPU, memory, storage and the operating system run a program.
- [01-02 Number representation](01-computing/02-number-representation.md): See how integers and floating-point numbers are stored as bits, and preview fp16, bf16 and int8.
- [01-03 Parallelism and accelerators](01-computing/03-parallelism-and-accelerators.md): Learn when SIMD, several cores, GPUs and NPUs help, and when they do not.
- [01-04 Memory and bandwidth](01-computing/04-memory-and-bandwidth.md): Estimate whether memory or arithmetic limits a calculation.
- [01-05 Command line and file systems](01-computing/05-command-line-and-filesystems.md): Work with files, paths and environment variables in a shell on macOS, Linux and Windows.
- [01-06 Version control](01-computing/06-version-control.md): Install Git, record changes and lay out a project that others can run.

### Part 02: Programming Fundamentals

[Part index](02-programming/README.md)

- [02-01 Python basics](02-programming/01-python-basics.md): Run scripts and use values, variables, conditions, loops and functions.
- [02-02 Python data structures](02-programming/02-python-data-structures.md): Keep many values in lists, tuples, dictionaries and sets, and see when two names share one object.
- [02-03 Modules and environments](02-programming/03-modules-and-environments.md): Import modules, write your own, and isolate a project's packages in a virtual environment.
- [02-04 Algorithms and complexity](02-programming/04-algorithms-and-complexity.md): Count operations, use big-O notation, and study searching, sorting, recursion and hashing.
- [02-05 NumPy arrays](02-programming/05-numpy-arrays.md): Install NumPy and work with array shapes, reductions, broadcasting and vectorization.
- [02-06 Debugging and testing](02-programming/06-debugging-and-testing.md): Read tracebacks, use the debugger and write tests with `unittest`.
- [02-07 Files and text encoding](02-programming/07-files-and-text-encoding.md): Save and load text, CSV, JSON and binary files, and normalize Hangul.
- [02-08 Performance basics](02-programming/08-performance-basics.md): Measure running time and peak memory, find bottlenecks, and trade off loops, vectorization and memory.

### Part 03: Mathematics for AI

[Part index](03-mathematics/README.md)

- [03-01 Notation and functions](03-mathematics/01-notation-and-functions.md): Read sets, functions, sums and logarithms, and look up the book's symbols.
- [03-02 Vectors and matrices](03-mathematics/02-vectors-and-matrices.md): Compute with vectors and matrices, and see what they do in the plane.
- [03-03 Matrix decompositions](03-mathematics/03-matrix-decompositions.md): Use rank, projections, least squares, eigenvectors and the singular value decomposition on small matrices.
- [03-04 Tensors](03-mathematics/04-tensors.md): Work with arrays of any number of axes, contractions and einsum notation.
- [03-05 Derivatives and gradients](03-mathematics/05-derivatives-and-gradients.md): Differentiate with the chain rule, build a gradient and check it numerically.
- [03-06 Multivariable calculus](03-mathematics/06-multivariable-calculus.md): Work with Jacobians, Hessians and Taylor approximations, and check them numerically.
- [03-07 Probability](03-mathematics/07-probability.md): Compute with events and random variables, and use Bayes' rule with base rates.
- [03-08 Statistics](03-mathematics/08-statistics.md): Estimate from samples, read confidence intervals and p-values correctly, and use the bootstrap.
- [03-10 Numerical stability](03-mathematics/10-numerical-stability.md): Avoid overflow with log-sum-exp and stable softmax, see conditioning, and choose a finite-difference step.
- [03-11 Optimization](03-mathematics/11-optimization.md): Compare gradient descent, momentum and SGD, and read convergence claims with their assumptions.

### Part 04: Data and Datasets

[Part index](04-data/README.md)

- [04-01 Data collection](04-data/01-data-collection.md): Choose a sample, keep to what people consented to, and record source and license while collecting.
- [04-02 Data cleaning](04-data/02-data-cleaning.md): Check types and ranges, normalize text, group duplicates and report every change.

### Part 05: Classical Machine Learning

### Part 06: Deep Learning Foundations

### Part 07: Computer Vision

### Part 08: Natural Language Processing

### Part 09: Attention and Transformers

### Part 10: Language Models

### Part 11: Generative Models

### Part 12: Model Training

### Part 13: Reinforcement Learning

### Part 14: Inference and AI Systems

### Part 15: Applications and Deployment

### Part 16: Evaluation, Safety and Responsible AI

### Part 17: Research Methodology

### Part 18: Capstone Projects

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
