# Parallelism and accelerators

[한국어](../../ko/01-computing/03-parallelism-and-accelerators.md) · **English**

[← 01-02 Number representation](02-number-representation.md) · [Part 01](README.md) · [01-04 Memory and bandwidth →](04-memory-and-bandwidth.md)

## Learning objectives

After this chapter you will be able to:

- tell SIMD, multicore, GPU and NPU apart
- decide whether the steps of a task are independent enough to run in parallel
- compute speedup and efficiency, and apply Amdahl's law
- explain why moving data to an accelerator can make a small task slower
- split a calculation across processes in Python and combine the results

## Prerequisites

- [01-01 How computers work](01-how-computers-work.md)

The note about floating-point sums uses [01-02 Number representation](02-number-representation.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python; a central processing unit (CPU) only. No graphics card is needed | About 30 minutes of reading; each program runs in under a second | Python only. No packages and no data |

Use Python 3.10 or later. If you need to install it, follow [the 00-02 setup steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

Suppose 1,000 letters need stamps. One person does it one letter at a time. Four people, each with a pile of 250, finish in about a quarter of the time, because no letter depends on another.

Now suppose you have to write one letter, and each sentence follows from the one before. Four people do not finish it four times faster. The work has an order.

**Parallelism** means doing several pieces of work at the same time. Much of the arithmetic in AI is like the stamps: the same operation on many numbers. That is why hardware built for parallel work matters so much. It is also why it does not help every program.

## Key terms

- parallelism
- core and multicore
- thread
- single instruction, multiple data (SIMD)
- graphics processing unit (GPU)
- neural processing unit (NPU)
- accelerator
- speedup
- Amdahl's law

## Concepts and definitions

### Four ways to work in parallel

> **Definition: single instruction, multiple data (SIMD)**
> One instruction is applied to several data items at the same time (Matthews et al., 2020). For example, "add these 8 numbers to those 8 numbers" in one step. CPUs have instructions of this kind.

> **Definition: multicore processor**
> A processor with several cores. Each core can run its own instructions on its own data, so different cores can do different jobs at the same time (Matthews et al., 2020).

A **thread** is one sequence of instructions inside a process (see [01-01](01-how-computers-work.md) for processes). Threads of one process share its memory; separate processes do not.

> **Definition: graphics processing unit (GPU)**
> A processor with a very large number of simple processing units, originally designed for graphics and now also used for general calculation. It runs many threads in groups that execute the same instruction on different data, a model called single instruction, multiple thread (SIMT), a variation of SIMD (Matthews et al., 2020).

> **Definition: accelerator**
> Hardware that is specialized to do some kinds of work faster or with less energy than a general-purpose CPU (Matthews et al., 2020).

Chips designed for neural network arithmetic are often called **neural processing units (NPUs)**. The Tensor Processing Unit (TPU) that Google described in 2017, in use since 2015 for inference, is a published example of such a chip: it is built around a large unit that multiplies matrices of 8-bit numbers (Jouppi et al., 2017).

| Approach | Idea | Good at |
|---|---|---|
| SIMD | One instruction, several numbers | The same operation on neighbouring values |
| Multicore | Several independent cores | Separate tasks or separate pieces of data |
| GPU | Very many simple units | Large, regular, mostly independent work |
| NPU | Circuits for particular operations | The operations it was built for |

```mermaid
flowchart TD
  Q1{"Can the work be split into independent pieces?"} -- no --> SERIAL["Run one after another"]
  Q1 -- yes --> Q2{"Is it large compared with the cost of splitting and moving data?"}
  Q2 -- no --> SERIAL
  Q2 -- yes --> Q3{"Same simple operation on very many numbers?"}
  Q3 -- yes --> ACC["SIMD, GPU or NPU may help"]
  Q3 -- no --> CORES["Several CPU cores may help"]
```

**Text description of the diagram:** First ask whether the work splits into independent pieces. If not, run it in order. If it does, ask whether it is large compared with the cost of splitting it and moving data. If not, run it in order. If it is large, very many repetitions of the same simple operation point to SIMD, a GPU or an NPU, and other kinds of independent work point to several CPU cores. These are rules of thumb. Only measuring shows what actually helps.

### When parallelism helps, and when it does not

It helps when:

- the pieces do not depend on each other
- there is a lot of work in each piece
- the pieces take similar time, so no one waits long

It helps little or not at all when:

- each step needs the result of the step before
- the task is so small that starting workers and sharing out work costs more than the work
- data must be copied to and from an accelerator and copying takes most of the time, or the pieces must often wait for each other (Matthews et al., 2020)
- the data cannot be delivered fast enough to keep the units busy (chapter 01-04)

## Mathematical foundations

Let $T_1$ be the time with one worker and $T_n$ the time with $n$ workers. **Speedup** and **efficiency** are (Matthews et al., 2020):

$$
\text{speedup} = \frac{T_1}{T_n}, \qquad \text{efficiency} = \frac{\text{speedup}}{n}
$$

Now split a program's one-worker time into a fraction $p$ that can be divided among workers and a fraction $1 - p$ that cannot. If the divisible part is shared perfectly, **Amdahl's law** gives (Matthews et al., 2020):

$$
\text{speedup}(n) = \frac{1}{(1 - p) + \dfrac{p}{n}}
$$

In words: the part that cannot be divided stays the same size, and only the rest shrinks. As $n$ grows very large, the speedup approaches $1 / (1 - p)$ and goes no higher.

> **Simplification:** Amdahl's law assumes a fixed problem size and no extra cost for coordination or data movement. Real programs have both costs, so this is an optimistic bound for that fixed problem. A larger problem can have a different $p$. Detailed models of coordination cost are outside the scope of this book.

A simple model for an accelerator that runs the work $f$ times faster, after spending $T_{\text{transfer}}$ moving data:

$$
T_{\text{accelerator}} = T_{\text{transfer}} + \frac{T_{\text{CPU}}}{f}
$$

The accelerator wins only if this is smaller than $T_{\text{CPU}}$, which means

$$
T_{\text{CPU}} > T_{\text{transfer}} \times \frac{f}{f - 1}
$$

(for $f > 1$). In words: the work must be large enough to pay back the cost of moving the data.

> **Simplification:** Real transfer time depends on the amount of data, and data can sometimes stay on the accelerator between steps. The model also ignores the time to start a task. The cost of moving data is taken up again in 01-04 Memory and bandwidth.

## Step by step

### Amdahl's law with 90% divisible work

Let $p = 0.9$. With $n = 4$: $0.1 + 0.9/4 = 0.325$, so the speedup is $1 / 0.325 \approx 3.08$ and the efficiency is about 0.77.

| Workers | Speedup |
|---|---|
| 1 | 1.00 |
| 2 | 1.82 |
| 4 | 3.08 |
| 8 | 4.71 |
| 1,000 | 9.91 |

The limit is $1 / 0.1 = 10$. Adding workers gives less and less.

### A small task on an accelerator

Assume an accelerator is 50 times faster and moving the data takes 0.01 s. These are made-up numbers.

- A task that takes 0.001 s on the CPU takes $0.01 + 0.001/50 = 0.01002$ s: about ten times **slower**.
- A task that takes 1 s takes $0.01 + 1/50 = 0.03$ s: about 33 times faster.

### Finding independence

Compare two loops:

- "Square each number." Each result needs only its own input. It can be split.
- "Keep a running balance, where each new balance is the old one plus the next payment." Each step needs the one before. Written this way, it cannot be split. (Some such problems can be reorganized with a different method.)

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `ProcessPoolExecutor`, list slicing or `if __name__ == "__main__":` yet.

### Splitting a sum across processes

This program splits the sum of squares below 1,000 into four pieces and gives them to separate processes. Save it as `parallel_sum.py` and run it with `python3 parallel_sum.py` (on Windows, `py parallel_sum.py`). Run it from a file, not by typing it into the interactive prompt.

```python
from concurrent.futures import ProcessPoolExecutor


def sum_of_squares(bounds):
    start, stop = bounds
    total = 0
    for n in range(start, stop):
        total = total + n * n
    return total


def main():
    # Four pieces that do not overlap and do not depend on each other
    pieces = [(0, 250), (250, 500), (500, 750), (750, 1000)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        partial = list(pool.map(sum_of_squares, pieces))  # keeps the order
    print("partial sums", partial)
    print("combined", sum(partial))
    print("serial  ", sum_of_squares((0, 1000)))


# Needed so that a new process can import this file without starting again
if __name__ == "__main__":
    main()
```

**Expected output**

```text
partial sums [5177125, 36364625, 98802125, 192489625]
combined 332833500
serial   332833500
```

The answer is the same, but this program is probably **not faster** than the one-process version: the task is tiny, and starting processes costs time. It shows how to split and combine. We use processes because in the standard build of CPython (the usual Python interpreter), a lock called the global interpreter lock limits threads from running Python code in parallel; processes avoid it (Python Software Foundation, n.d.).

### Speedup, data transfer and the order of additions

Save this as `speedup.py`.

```python
def amdahl_speedup(parallel_fraction, workers):
    serial_fraction = 1 - parallel_fraction
    return 1 / (serial_fraction + parallel_fraction / workers)


for workers in [1, 2, 4, 8, 1000]:
    print("workers", workers, "speedup", round(amdahl_speedup(0.9, workers), 2))


def accelerator_time(cpu_seconds, factor, transfer_seconds):
    # A model: moving the data costs time, then the work runs faster
    return transfer_seconds + cpu_seconds / factor


for cpu_seconds in [0.001, 1.0]:
    total = accelerator_time(cpu_seconds, factor=50, transfer_seconds=0.01)
    print("CPU", cpu_seconds, "s, accelerator", round(total, 5), "s")


def add_in_order(numbers):
    total = 0.0
    for number in numbers:
        total = total + number
    return total


numbers = [1e16, 1.0, -1e16, 1.0]
print("one after another:", add_in_order(numbers))
halves = add_in_order(numbers[:2]) + add_in_order(numbers[2:])
print("two halves:       ", halves)
```

**Expected output**

```text
workers 1 speedup 1.0
workers 2 speedup 1.82
workers 4 speedup 3.08
workers 8 speedup 4.71
workers 1000 speedup 9.91
CPU 0.001 s, accelerator 0.01002 s
CPU 1.0 s, accelerator 0.03 s
one after another: 1.0
two halves:        0.0
```

The last two lines matter. The exact sum of the four numbers is 2, yet floating-point addition gives 1.0 in one order and 0.0 in another, because each step is rounded (see [01-02](02-number-representation.md)). Parallel programs often add in a different order from serial ones, so their floating-point results can differ slightly. These numbers were chosen to make the difference large.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| The parallel version is slower | The task is too small; start-up and transfer cost more than the work | Measure; use larger pieces or stay serial |
| Four cores, but nowhere near 4 times faster | A serial part, uneven pieces or waiting | Estimate $p$; balance the pieces |
| Python threads do not speed up a calculation | The global interpreter lock in standard CPython | Use processes, or a library that does the work outside the lock |
| The program starts itself again and again, or fails when starting processes | The starting code is not under `if __name__ == "__main__":` | Put it there |
| Parallel and serial floating-point results differ in the last digits | The order of additions differs | Compare with a tolerance |

## Summary

- Parallelism needs pieces of work that do not depend on each other.
- SIMD applies one instruction to several values; multicore runs separate instruction streams; GPUs and NPUs are accelerators.
- Speedup is $T_1 / T_n$, and Amdahl's law says the serial part limits it.
- Starting workers and moving data cost time, so small tasks may get slower.
- Changing the order of floating-point additions can change the result.

## Exercises

1. ★ Which of these can be split into independent pieces: (a) making every pixel of an image brighter, (b) computing each day's balance from the previous day's balance, one day at a time, (c) counting the words in each of 500 separate files?
2. ★★ If $p = 0.8$ and $n = 4$, what are the speedup and efficiency? What is the largest possible speedup?
3. ★★ An accelerator is 10 times faster and moving data takes 0.02 s. Is it worth using for a task that takes 0.015 s on the CPU? How long must a task be for it to pay off?
4. ★★★ Change `parallel_sum.py` to use eight pieces of 125 numbers. Which lines change, and what happens to the combined result?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

(a) and (c) can be split: each pixel and each file is independent. (b) as described cannot, because each day needs the previous one.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5$. Efficiency is $2.5 / 4 = 0.625$. The limit is $1 / 0.2 = 5$.

</details>

<details markdown="1">
<summary>Solution 3</summary>

$0.02 + 0.015/10 = 0.0215$ s, which is slower than 0.015 s. It pays off only if $T_{\text{CPU}} > 0.02 \times 10/9 \approx 0.0222$ s.

</details>

<details markdown="1">
<summary>Solution 4</summary>

Change the `pieces` line to eight pairs: `pieces = [(0, 125), (125, 250), (250, 375), (375, 500), (500, 625), (625, 750), (750, 875), (875, 1000)]`. A shorter way to write the same list is `[(i * 125, (i + 1) * 125) for i in range(8)]`. `max_workers` can stay 4: the four processes take the eight pieces in turn. The list of partial sums now has eight entries, and the combined result is still 332833500.

</details>

## References

- Jouppi, N. P., Young, C., Patil, N., et al. (2017). In-datacenter performance analysis of a tensor processing unit. *Proceedings of the 44th Annual International Symposium on Computer Architecture*, 1–12. https://doi.org/10.1145/3079856.3080246 · https://arxiv.org/abs/1704.04760v1
  - Supports: the TPU is a custom chip for neural network inference built around a large 8-bit matrix multiply unit (Abstract and Sec. 2).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: multicore processors (Ch. 14, introduction); speedup, efficiency and Amdahl's law (Sec. 14.4.1); SIMD and multicore in Flynn's taxonomy (Ch. 15, introduction); accelerators, SIMT and the limits of GPU computing from data transfer and synchronization (Sec. 15.1).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: multiprocessing*. https://docs.python.org/3.14/library/multiprocessing.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261125070339/https://docs.python.org/3.14/library/multiprocessing.html)
  - Supports: processes side-step the global interpreter lock (Introduction); the need for the `if __name__ == "__main__"` guard (section "Programming guidelines").

## Related chapters

- [01-01 How computers work](01-how-computers-work.md)
- [01-02 Number representation](02-number-representation.md)
- [01-04 Memory and bandwidth](04-memory-and-bandwidth.md)
- 12-09 Distributed training basics

[← 01-02 Number representation](02-number-representation.md) · [Part 01](README.md) · [01-04 Memory and bandwidth →](04-memory-and-bandwidth.md)
