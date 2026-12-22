# Memory and bandwidth

[한국어](../../ko/01-computing/04-memory-and-bandwidth.md) · **English**

[← 01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md) · [Part 01](README.md) · [01-05 Command line and file systems →](05-command-line-and-filesystems.md)

## Learning objectives

After this chapter you will be able to:

- tell latency and bandwidth apart and estimate how long a transfer takes
- compute the arithmetic intensity of a simple calculation
- use two hardware figures to decide whether a calculation is limited by memory or by arithmetic
- explain why generating text with a language model is often limited by memory
- explain why the order in which a program visits data matters

## Prerequisites

- [01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md)
- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md) (running a Python script, loops and functions)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python; a central processing unit (CPU) only | About 30 minutes of reading; each program runs in under a second | Python only. No packages and no data |

Use Python 3.10 or later. If you need to install it, follow [the 00-02 installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed), which use Python 3.14.11 and include a checksum step. Run each program as in 00-02: save it to a file, then run `python3 file.py` (on Windows, `py file.py`).

## Motivation and intuition

Picture a very fast cook whose ingredients arrive through a narrow door. If each ingredient needs a lot of work, the cook is busy and the door hardly matters. If each ingredient needs only one quick cut, the cook spends most of the time waiting at the door. A faster cook would not help. A wider door would.

A processor is the cook, and the connection to [main memory](01-how-computers-work.md) is the door. Much of the work in AI reads a very large number of values and does only a little arithmetic with each. In those cases the time is set by how fast the data arrives, not by how fast the processor can calculate (Gholami et al., 2024).

This chapter gives you a way to tell which case you are in, using only multiplication and division.

## Key terms

- latency
- bandwidth
- floating-point operation (FLOP)
- arithmetic intensity
- memory-bound
- compute-bound
- roofline model

## Concepts and definitions

### Latency and bandwidth

> **Definition: latency**
> Latency is the time from asking for data until the first of it arrives.

> **Definition: bandwidth**
> Bandwidth is the amount of data that can be moved per unit of time.

Think of a water pipe. Latency is how long you wait after opening the tap before water comes out. Bandwidth is how much water comes out each second once it flows.

In this chapter, rates are written in bytes per second with plain numbers, such as "50 billion bytes per second" (1 billion is 1,000,000,000). Sizes written in MB use 1 MB = 1,048,576 bytes.

### Counting arithmetic

> **Definition: floating-point operation (FLOP)**
> A floating-point operation is one arithmetic operation, such as one addition or one multiplication, on [floating-point numbers](02-number-representation.md).

A count of operations is written in FLOP. A rate is written FLOP/s, floating-point operations per second. A GFLOP is 1 billion FLOP.

### Arithmetic intensity

> **Definition: arithmetic intensity**
> The arithmetic intensity of a calculation is the number of floating-point operations it does per byte of data that it moves between main memory and the processor.

Williams et al. (2009) call this quantity, measured on traffic to main memory, *operational intensity*. Many authors use the name arithmetic intensity (Kim et al., 2023).

> **Definition: memory-bound and compute-bound**
> A calculation is memory-bound on a machine if the machine's memory bandwidth limits its speed, and compute-bound if the machine's arithmetic speed limits it.

The same calculation can be memory-bound on one machine and compute-bound on another.

### The roofline model

> **Definition: roofline model**
> The roofline model says that the speed a calculation can reach is at most the smaller of two limits: the processor's peak arithmetic speed, and the memory bandwidth multiplied by the calculation's arithmetic intensity (Williams et al., 2009).

```mermaid
flowchart LR
  MEM["Main memory"] -- "bandwidth B (bytes per second)" --> PROC["Processor: peak P (FLOP per second)"]
  PROC --> OUT["Speed: the smaller of P and I × B"]
```

**Text description of the diagram:** Data flows from main memory to the processor at no more than the bandwidth B. The processor calculates at no more than its peak rate P. The speed of the calculation is at most the smaller of P and the arithmetic intensity I times B.

> **Simplification:** The model gives an upper limit, not a prediction. It ignores latency, the time to start work, and data that is already in a cache. Real programs are usually slower than the limit.

## Mathematical foundations

### The time of one transfer

A simple estimate for moving $S$ bytes, with latency $L$ and bandwidth $B$, is

$$
T_{\text{transfer}} \approx L + \frac{S}{B}
$$

In words: you wait once for the first byte, and then the rest arrives at the rate of the bandwidth.

### The roofline

Let $F$ be the number of floating-point operations and $D$ the number of bytes moved. The arithmetic intensity is

$$
I = \frac{F}{D}
$$

In words: operations per byte.

Let $P$ be the peak FLOP/s. Calculating takes at least $F / P$ seconds and moving data takes at least $D / B$ seconds. If both can happen at the same time, the total is at least the larger of the two:

$$
T \ge \max \left( \frac{F}{P}, \frac{D}{B} \right)
$$

In words: the slower of the two jobs sets the pace. Turning this into a speed, $F / T$, gives the roofline:

$$
\text{attainable speed} \le \min (P, I \times B)
$$

In words: you cannot calculate faster than the processor can, or faster than memory can feed it.

The two limits are equal when $I = P / B$. This value is the **ridge point**. Below it a calculation is memory-bound, and above it compute-bound (Williams et al., 2009).

## Step by step

### Latency or bandwidth?

Take example figures: latency 100 ns and bandwidth 50 billion bytes per second. These are not measurements of any particular computer.

| Size | Latency part | Bandwidth part | Total |
|---|---|---|---|
| 64 bytes | 100 ns | 1.28 ns | about 101 ns |
| 64 MB | 100 ns | about 1.34 ms | about 1.34 ms |

A small transfer is almost all latency. A large one is almost all bandwidth. (1 ms is 1,000,000 ns.)

### Intensity of a vector addition

Compute $\mathbf{c} = \mathbf{a} + \mathbf{b}$, where each vector has $n$ numbers of 4 bytes.

For each element the processor does 1 addition. It reads 4 bytes of $\mathbf{a}$, reads 4 bytes of $\mathbf{b}$ and writes 4 bytes of $\mathbf{c}$. So $I = 1 / 12$, about 0.083 FLOP per byte.

With example figures $P$ = 1,000 GFLOP/s and $B$ = 50 billion bytes per second, the ridge point is 20 FLOP per byte. The addition is far below it: at most $0.083 \times 50 \approx 4.2$ GFLOP/s, less than 1% of the peak. Adding more arithmetic units would change nothing.

### Four calculations compared

Here $n = 1000$ and every number takes 4 bytes.

| Calculation | FLOP | Bytes moved | Intensity (FLOP per byte) |
|---|---|---|---|
| Vector addition | $n$ | $12 n$ | about 0.083 |
| Dot product | $2 n$ | $8 n$ | 0.25 |
| Matrix times vector | $2 n^2$ | $4 n^2 + 8 n$ | about 0.5 |
| Matrix times matrix | $2 n^3$ | $12 n^2$ | about 167 |

A dot product multiplies two vectors element by element and adds up the results. Multiplying two $n \times n$ matrices reuses each number about $n$ times, so it can do a lot of work per byte.

> **Assumption:** Each input is read from memory once and each result is written once. For the matrix product this needs a program that works on blocks that stay in a cache. A simple program that rereads data from memory has a much lower intensity.

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `import`, `OrderedDict` or `f-string` yet.

### The roofline as a program

This program applies the model to the four calculations above. Save it as `roofline.py`.

```python
def attainable(flops, bytes_moved, peak_flops, bandwidth):
    intensity = flops / bytes_moved  # FLOP per byte
    return intensity, min(peak_flops, intensity * bandwidth)


peak_flops = 1e12  # example value: 1,000 billion FLOP per second
bandwidth = 50e9   # example value: 50 billion bytes per second
n = 1000

kernels = [
    ("vector add", n, 12 * n),
    ("dot product", 2 * n, 8 * n),
    ("matrix-vector", 2 * n * n, 4 * n * n + 8 * n),
    ("matrix-matrix", 2 * n**3, 12 * n * n),
]

print("ridge point", peak_flops / bandwidth, "FLOP/byte")
for name, flops, bytes_moved in kernels:
    intensity, speed = attainable(flops, bytes_moved, peak_flops, bandwidth)
    limit = "compute" if speed == peak_flops else "memory"
    print(f"{name:14} {intensity:8.3f} FLOP/byte {speed / 1e9:7.1f} GFLOP/s {limit}")
```

**Expected output**

```text
ridge point 20.0 FLOP/byte
vector add        0.083 FLOP/byte     4.2 GFLOP/s memory
dot product       0.250 FLOP/byte    12.5 GFLOP/s memory
matrix-vector     0.499 FLOP/byte    25.0 GFLOP/s memory
matrix-matrix   166.667 FLOP/byte  1000.0 GFLOP/s compute
```

In `f"{name:14}"`, the number 14 is the width of the printed field, so the columns line up.

### Why generating text is often memory-bound

A language model produces text one **token** at a time. A token is a small piece of text, such as a word or part of a word. To produce one token, the model uses all of its weights once in matrix-times-vector work. That is roughly one multiplication and one addition for each weight read (Kim et al., 2023). Arithmetic intensity is therefore low.

> **Simplification:** We count only the weights and only 2 FLOP per weight. We ignore the other data a model stores while it generates, and we assume that the weights are read once for all requests handled together (the *batch*). Chapters in Parts 09 and 14 look at this in detail.

The example model has 1 billion weights of 2 bytes each ([fp16](02-number-representation.md)). Save this program as `token_time.py`.

```python
def step_time(parameters, bytes_each, batch, peak_flops, bandwidth):
    memory_seconds = parameters * bytes_each / bandwidth  # weights read once
    compute_seconds = 2 * parameters * batch / peak_flops
    return memory_seconds, compute_seconds


peak_flops = 1e12  # example value
bandwidth = 50e9   # example value
parameters = 1_000_000_000

print("weights in MB:", round(parameters * 2 / 1_048_576, 1))
for batch in [1, 8, 32]:
    memory_seconds, compute_seconds = step_time(
        parameters, 2, batch, peak_flops, bandwidth
    )
    slowest = max(memory_seconds, compute_seconds)
    print(
        f"batch {batch:2}: memory {memory_seconds:.3f} s, "
        f"compute {compute_seconds:.3f} s, "
        f"at most {batch / slowest:.0f} tokens/s"
    )
```

**Expected output**

```text
weights in MB: 1907.3
batch  1: memory 0.040 s, compute 0.002 s, at most 25 tokens/s
batch  8: memory 0.040 s, compute 0.016 s, at most 200 tokens/s
batch 32: memory 0.040 s, compute 0.064 s, at most 500 tokens/s
```

With one request, reading the weights takes 20 times as long as the arithmetic. With 8 requests the same read serves 8 tokens. With 32 the arithmetic becomes the slower part, so the calculation is now compute-bound. Larger batches raise the total number of tokens per second, but each user does not get tokens sooner.

Gholami et al. (2024) report that, over the 20 years they studied, peak arithmetic speed of server hardware grew about 3 times every 2 years, while the bandwidth of memory grew about 1.6 times. They argue that memory is therefore becoming the main limit for many AI applications, especially for serving models.

### The order of access

A [cache](01-how-computers-work.md) copies data from memory in blocks called **cache lines**. A program that uses all the numbers in a line before moving on gets the most from each transfer (Matthews et al., 2020).

The program below does not measure time. It counts how often a small imaginary cache has to fetch a line, when visiting a 64 × 64 table of numbers in two orders. Save it as `cache_sim.py`.

```python
from collections import OrderedDict

ROWS = 64
COLUMNS = 64
NUMBERS_PER_LINE = 16  # 64-byte cache line, 4-byte numbers
CACHE_LINES = 32       # this toy cache holds 32 lines


def count_misses(order):
    cache = OrderedDict()  # remembers which line was used longest ago
    misses = 0
    for row, column in order:
        index = row * COLUMNS + column  # rows are stored one after another
        line = index // NUMBERS_PER_LINE
        if line in cache:
            cache.move_to_end(line)  # used just now
        else:
            misses = misses + 1
            cache[line] = True
            if len(cache) > CACHE_LINES:
                cache.popitem(last=False)  # drop the oldest line
    return misses


by_rows = [(r, c) for r in range(ROWS) for c in range(COLUMNS)]
by_columns = [(r, c) for c in range(COLUMNS) for r in range(ROWS)]

for name, order in [("row by row", by_rows), ("column by column", by_columns)]:
    misses = count_misses(order)
    print(f"{name:16} misses {misses:4} of {len(order)}")
```

**Expected output**

```text
row by row       misses  256 of 4096
column by column misses 4096 of 4096
```

`OrderedDict` is a dictionary that keeps its keys in order, so the program can drop the line that was used longest ago. Row by row, each fetched line serves 16 accesses. Column by column, each access needs a different line, and the line is dropped before it is needed again. The arithmetic is the same in both orders, but the second moves 16 times as much data.

> **Simplification:** Real caches have several levels and more complicated rules for choosing which line to drop, and processors often fetch lines before they are asked for.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Buying a processor with more FLOP/s does not speed up a program | The program is memory-bound | Estimate the intensity first |
| Bits and bytes are mixed up, and the estimate is off by 8 times | Some data sheets give rates in bits per second | 1 byte is 8 bits; convert before dividing |
| The estimate is much faster than reality | The roofline is an upper limit | Treat it as a bound and measure |
| A loop over columns is much slower than one over rows | Poor spatial locality | Visit data in the order it is stored |
| "Memory is large enough, so memory is not a problem" | Capacity and bandwidth are different things | Check both |

## Summary

- Latency is the wait for the first byte; bandwidth is the rate after that.
- Arithmetic intensity is FLOP per byte moved.
- The roofline limit is the smaller of the peak speed and intensity times bandwidth.
- Producing one token at a time has low intensity, so it is often memory-bound.
- Visiting data in the order it is stored can move far less data.

## Exercises

1. ★ What does arithmetic intensity measure? What does "memory-bound" mean?
2. ★★ Compute $\mathbf{y} = a \mathbf{x} + \mathbf{y}$, where $a$ is one number and the vectors have $n$ numbers of 4 bytes. Each element needs 2 FLOP. What is the intensity? With $P$ = 1,000 GFLOP/s and $B$ = 50 billion bytes per second, what is the largest speed?
3. ★★ Latency is 100 ns and bandwidth 50 billion bytes per second. Compare one transfer of 6,400 bytes with 100 separate transfers of 64 bytes, done one after another.
4. ★★★ Use the figures of `token_time.py` and a batch of 1. A model has 7 billion weights. At most how many tokens per second can it produce with 16-bit weights? With 4-bit weights (half a byte each)? Assume the number of FLOP does not change.
5. ★★★ In `cache_sim.py`, set `CACHE_LINES = 64`. Predict both results, then run it.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

It measures the floating-point operations done per byte moved between memory and processor. A calculation is memory-bound when memory bandwidth, not arithmetic speed, limits how fast it runs.

</details>

<details markdown="1">
<summary>Solution 2</summary>

Per element: read 4 bytes of x, read 4 bytes of y and write 4 bytes of y, so 12 bytes and 2 FLOP. The intensity is 2 / 12, about 0.167. The limit is 0.167 × 50 ≈ 8.3 GFLOP/s, so it is memory-bound.

</details>

<details markdown="1">
<summary>Solution 3</summary>

One transfer: 100 + 6,400 / 50 = 100 + 128 = 228 ns. (50 billion bytes per second is 50 bytes per ns.) One hundred transfers: 100 × (100 + 1.28) = 10,128 ns, about 44 times as long, because you wait for the latency 100 times.

</details>

<details markdown="1">
<summary>Solution 4</summary>

16-bit: 14 billion bytes take 0.28 s to read, and 14 billion FLOP take 0.014 s. The limit is 1 / 0.28, about 3.6 tokens per second. 4-bit: 3.5 billion bytes take 0.07 s, so about 14 tokens per second. This ignores the work needed to unpack 4-bit weights.

</details>

<details markdown="1">
<summary>Solution 5</summary>

Both give 256 misses. A column pass touches 64 different lines, and now all of them fit, so the next 15 columns find them in the cache.

</details>

## References

- Gholami, A., Yao, Z., Kim, S., Hooper, C., Mahoney, M. W., and Keutzer, K. (2024). AI and memory wall. *IEEE Micro*, 44(3), 33–39. https://doi.org/10.1109/MM.2024.3373763 · extended version: https://arxiv.org/abs/2403.14123v1
  - Supports: growth rates of peak hardware FLOP/s and of memory bandwidth, and memory as a main bottleneck, especially in serving (Abstract of the arXiv version); decoder models being limited by memory at small batch sizes (Sec. II).
- Kim, S., Hooper, C., Wattanawong, T., et al. (2023). Full stack optimization of transformer inference: A survey. arXiv:2302.14017v1 (preprint). https://arxiv.org/abs/2302.14017v1
  - Supports: arithmetic intensity as FLOP per byte; about one multiplication and one addition per parameter loaded in decoder inference, which makes it memory-bandwidth-bound (Sec. 2.2.1).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22)
  - Supports: cache blocks, spatial locality and the effect of traversal order (Sec. 11.3).
- Williams, S., Waterman, A., and Patterson, D. (2009). Roofline: An insightful visual performance model for multicore architectures. *Communications of the ACM*, 52(4), 65–76. https://doi.org/10.1145/1498765.1498785 · open technical report version (UCB/EECS-2008-134): https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf
  - Supports: operational intensity, the roofline bound and the ridge point (Sec. 3 of the technical report).

## Related chapters

- [01-01 How computers work](01-how-computers-work.md)
- [01-02 Number representation](02-number-representation.md)
- [01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md)
- 12-10 Resource estimation

[← 01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md) · [Part 01](README.md) · [01-05 Command line and file systems →](05-command-line-and-filesystems.md)
