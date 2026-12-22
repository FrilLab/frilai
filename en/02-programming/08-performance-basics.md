# Performance basics

[한국어](../../ko/02-programming/08-performance-basics.md) · **English**

[← 02-07 Files and text encoding](07-files-and-text-encoding.md) · [Part 02](README.md) · [03-01 Notation and functions →](../03-mathematics/01-notation-and-functions.md)

## Learning objectives

After this chapter you will be able to:

- time a small piece of code with `timeit` and compare two versions fairly
- find the function where a program spends its time with `cProfile`
- estimate the memory of an array from its shape and data type, and measure peak memory with `tracemalloc`
- replace a loop with a NumPy array expression and check that the result is the same
- calculate how much faster a whole program can become when one part of it becomes faster

## Prerequisites

- [02-05 NumPy arrays](05-numpy-arrays.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T1 (Python standard library and NumPy 2.5.5) | Python 3.12–3.14, a central processing unit (CPU) only, about 512 MB of free memory (1 MB is 1,048,576 bytes) | About 40 minutes of reading plus exercises (an estimate); the programs take seconds | The same NumPy file as in 02-05, if you make a new environment |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Then make a folder named `frilai-02-08` with its own virtual environment and install NumPy in it, following steps 1 to 3 of [02-05 Before you start](05-numpy-arrays.md#before-you-start). Those steps pin the version and check the downloaded file against a hash. Save each program under the file name given in the text and run it with `python <file name>` while the environment is active.

## Motivation and intuition

A program that gives the right answer can still be too slow, or need more memory than your computer has. Machine learning repeats the same arithmetic on large tables many times, so small costs add up.

The tempting move is to guess which line is slow and rewrite it. Guesses are often wrong, and a rewrite can make code harder to read without making the program noticeably faster. So the order in this chapter is:

1. Make the program correct, and keep a test that says so ([02-06](06-debugging-and-testing.md)).
2. Measure where the time and memory go.
3. Change the part that costs the most.
4. Measure again, and check that the result has not changed.

## Key terms

- profiling
- bottleneck
- peak memory
- generator expression
- seed

## Concepts and definitions

### Running time

The big-O notation of [02-04](04-algorithms-and-complexity.md) says how the work grows as the input grows. It does not say how many seconds a program takes on your computer. For that you have to measure. The time also changes from run to run, because other programs share the computer.

The standard module `timeit` runs a piece of code many times and reports the total time (Python Software Foundation, n.d.-a). `timeit.repeat` does that several times and returns a list of totals. The smallest total is usually the most useful one: larger values mostly come from other activity on the computer, not from your code (Python Software Foundation, n.d.-a).

### Profiling

> **Definition: profiling and bottleneck**
> Profiling is measuring how often and for how long each part of a program runs (Python Software Foundation, n.d.-b). A bottleneck is the part that takes a large share of the total, so that making it faster matters.

The standard module `cProfile` records every function call. These are the columns to read (Python Software Foundation, n.d.-b):

| Column | Meaning |
|---|---|
| `ncalls` | how many times the function was called |
| `tottime` | time inside the function itself, not counting functions it calls |
| `cumtime` | time from entering the function until leaving it, including the functions it calls |

Use `tottime` to find the code that does the heavy work, and `cumtime` to see which call led there. A profiler slows the program down while it watches, so use `timeit`, not a profiler, to compare two versions (Python Software Foundation, n.d.-b).

### Memory

> **Definition: peak memory**
> Peak memory is the largest amount of memory in use at any one moment while a piece of code runs.

Peak memory matters more than the amount left at the end. If the peak does not fit in your computer, the program slows down badly or stops, even when the final result is tiny.

The standard module `tracemalloc` traces the memory blocks that Python allocates (reserves), and gives the current and the peak size (Python Software Foundation, n.d.-c). NumPy reports the memory of its array data to `tracemalloc` as well (NumPy Developers, n.d.-a).

> **Simplification:** `tracemalloc` is not a meter for all the memory of a process. The interpreter's own code, and memory that a compiled library allocates without reporting it, are not counted. Tools of the operating system show the whole process; this book does not cover them.

## Mathematical foundations

An array stores items of one data type, so its data takes the number of items times the bytes per item. For shape $(d_1, d_2, \ldots, d_k)$ and $b$ bytes per item:

$$
M = d_1 \times d_2 \times \cdots \times d_k \times b
$$

In words: multiply all the lengths, then multiply by the size of one item. A `float64` item has 8 bytes and a `float32` item has 4.

Now suppose a part of a program takes the fraction $p$ of the running time, and you make that part $k$ times faster. The speedup $S$ of the whole program is the old time divided by the new time:

$$
S = \frac{1}{(1 - p) + \dfrac{p}{k}}
$$

In words: the untouched part $1 - p$ stays as it was, and only the part $p$ shrinks. However large $k$ becomes, $S$ stays below $1/(1-p)$. The same arithmetic, written for work shared among processor cores, is called Amdahl's law ([01-03](../01-computing/03-parallelism-and-accelerators.md); Matthews et al., 2020).

## Step by step

A program takes 10 seconds. Profiling shows that function A takes 8 seconds and function B takes 2 seconds. You can make one of them 4 times faster. Which one?

| Change | $p$ | New time (seconds) | Speedup |
|---|---|---|---|
| A | 0.8 | 2 + 2 = 4 | 10 / 4 = 2.5 |
| B | 0.2 | 8 + 0.5 = 8.5 | 10 / 8.5 ≈ 1.18 |

The same effort on A gives far more. Even if B took no time at all, the program would still need 8 seconds. These numbers are made up for the calculation; they are not measurements.

## Implementation from first principles

### Timing two versions

[02-04](04-algorithms-and-complexity.md) showed that searching a list looks at items one by one, while a set finds a key directly on average. Measure it. `timeit` takes the code to run as a function without arguments; `lambda:` makes such a function from one expression. Save this as `timing.py`.

```python
import timeit

items = list(range(100_000))
as_set = set(items)

# 5 totals, each for 200 searches of the last item
list_times = timeit.repeat(lambda: 99_999 in items, repeat=5, number=200)
set_times = timeit.repeat(lambda: 99_999 in as_set, repeat=5, number=200)

print(len(list_times), len(set_times))
print(min(list_times) > min(set_times))
```

**Expected output**

```text
5 5
True
```

The program prints a comparison and not the times, because the times differ on every computer. To see them, save the next program as `show_times.py` and run it.

<!-- ci: skip: prints measured times, which differ between computers and between runs -->
```python
import timeit

items = list(range(100_000))
as_set = set(items)

for name, container in [("list", items), ("set", as_set)]:
    times = timeit.repeat(lambda: 99_999 in container, repeat=5, number=200)
    per_call = min(times) / 200  # seconds for one search
    print(name, f"{per_call * 1_000_000:.3f} microseconds")
```

It prints two lines, one for `list` and one for `set`, each with a number of microseconds (millionths of a second) for one search. The number for the list should be far larger.

For a fair comparison:

- Time the same task with the same input, and check that both versions give the same result.
- Keep preparation, such as building `items`, outside the timed code.
- Try an input size that matches your real use. A faster method on 100,000 items need not be faster on 3.
- Remember that `timeit` switches off Python's automatic memory cleanup (garbage collection) while it times (Python Software Foundation, n.d.-a).

### Finding the bottleneck

This program counts the different values in a list. Before reading on, guess which function takes the most time. Save it as `profile_demo.py`.

```python
import cProfile
import pstats


def build_values(n):
    values = []
    for i in range(n):
        values.append(i % 5000)  # 0 to 4999, over and over
    return values


def is_new(value, seen):
    return value not in seen  # seen is a list


def count_unique(values):
    seen = []
    for value in values:
        if is_new(value, seen):
            seen.append(value)
    return len(seen)


def main():
    values = build_values(20_000)
    print(count_unique(values))


profiler = cProfile.Profile()
profiler.runcall(main)  # run main() while recording

profile = pstats.Stats(profiler).get_stats_profile()
functions = profile.func_profiles  # one entry for each function name
for name in ["main", "build_values", "count_unique", "is_new"]:
    print(name, functions[name].ncalls)
print(max(functions, key=lambda name: functions[name].tottime))
```

**Expected output**

```text
5000
main 1
build_values 1
count_unique 1
is_new 20000
is_new
```

The last line is the function with the largest `tottime`. In `max`, `key=lambda name: ...` gives the value to compare for each name, so `max` returns the name with the largest `tottime`. It is the short one-line function: `not in` on a list compares items one after another, and it is asked to do so 20,000 times.

To see a full table, add this line at the end of `profile_demo.py` and run it again. It sorts the functions by `tottime` and prints the first five.

```text
pstats.Stats(profiler).sort_stats("tottime").print_stats(5)
```

Below the program's own output you get a line with the number of calls and the total time, then one row per function with the columns `ncalls`, `tottime`, `percall`, `cumtime`, `percall` and the function's place in a file. Each `percall` is the time on its left divided by a number of calls.

A script that does not set up a profiler itself, such as `timing.py`, can also be profiled from the terminal with `python -m cProfile -s tottime timing.py` (Python Software Foundation, n.d.-b).

### Fixing it and checking

The bottleneck is a search in a list, so use a set. Then check both things: the answer is the same, and the time is smaller. Save this as `unique_fixed.py`.

```python
import timeit


def count_with_list(values):
    seen = []
    for value in values:
        if value not in seen:
            seen.append(value)
    return len(seen)


def count_with_set(values):
    seen = set()
    for value in values:
        seen.add(value)  # a set keeps one copy of each value
    return len(seen)


values = [i % 5000 for i in range(20_000)]
print(count_with_list(values), count_with_set(values))

list_time = min(timeit.repeat(lambda: count_with_list(values), repeat=3, number=1))
set_time = min(timeit.repeat(lambda: count_with_set(values), repeat=3, number=1))
print(list_time > set_time)
```

**Expected output**

```text
5000 5000
True
```

### Measuring peak memory

`sum([i * i for i in ...])` first builds a whole list and then adds it up. Without the square brackets, `sum(i * i for i in ...)` uses a **generator expression**, which hands `sum` one value at a time and keeps no list. Save this as `peak.py`.

```python
import tracemalloc


def peak_bytes(function):
    tracemalloc.start()  # start tracing
    function()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def with_list():
    return sum([i * i for i in range(100_000)])


def with_generator():
    return sum(i * i for i in range(100_000))


print(with_list() == with_generator())
print(peak_bytes(with_list) > 10 * peak_bytes(with_generator))
```

**Expected output**

```text
True
True
```

The exact number of bytes depends on the Python version, so the program prints a comparison. To see the numbers on your computer, add `print(peak_bytes(with_list), peak_bytes(with_generator))` at the end.

### Memory of arrays

An array's `nbytes` is the number of bytes its items take (NumPy Developers, n.d.-b). Save this as `array_memory.py`.

```python
import numpy as np

x = np.zeros((1000, 1000))  # float64
for array in [x, x.astype(np.float32)]:
    print(array.dtype, array.shape, array.nbytes, round(array.nbytes / 1_048_576, 2))

view = x[::2]  # every second row, sharing x's data
copy = x[::2].copy()  # the same rows in new memory
print(view.shape, view.nbytes, np.shares_memory(x, view))
print(copy.shape, copy.nbytes, np.shares_memory(x, copy))
```

**Expected output**

```text
float64 (1000, 1000) 8000000 7.63
float32 (1000, 1000) 4000000 3.81
(500, 1000) 4000000 True
(500, 1000) 4000000 False
```

The view reports 4,000,000 `nbytes` although it takes almost no extra memory: `nbytes` counts the items an array shows, and a view shows items that belong to another array (NumPy Developers, n.d.-c).

`float32` halves the memory, but it keeps fewer digits. Choose it when that precision is enough, not automatically.

### Temporary arrays

Each step of an array calculation can create a new array. Operators such as `*=` and `+=` write the result into the existing array instead. Save this as `temporaries.py`.

```python
import tracemalloc

import numpy as np


def extra_peak(function, array):
    tracemalloc.start()  # memory that already exists is not counted
    function(array)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def new_arrays(x):
    doubled = x * 2  # a second array
    result = doubled + 1  # a third array
    return result


def in_place(x):
    x *= 2  # overwrites x
    x += 1
    return x


x = np.ones(1_000_000)
print(x.nbytes)
print(extra_peak(new_arrays, x) >= 2 * x.nbytes)
print(extra_peak(in_place, x) < x.nbytes)
print(x[:3])
```

**Expected output**

```text
8000000
True
True
[3. 3. 3.]
```

The last line shows the price: `in_place` changed the caller's array. Use it only when nothing else needs the old values.

## Practical implementation

### Loops against vectorization

Matrix multiplication is a common heavy task in machine learning. The result has one entry for each pair of a row of `a` and a column of `b`: multiply the numbers of that row and that column pair by pair, and add the products. So the number of columns of `a` must equal the number of rows of `b`. Chapter 03-02 explains what it means; here it is only a task to time. NumPy writes it as `a @ b` (NumPy Developers, n.d.-d).

The inputs are random numbers. `default_rng(0)` makes a random number generator, and 0 is its **seed**, the starting value: the same seed gives the same numbers again with the same NumPy version. NumPy does not promise the same numbers across versions (NumPy Developers, n.d.-e), so the program does not print them. Save it as `matmul.py`.

```python
import timeit

import numpy as np


def matmul_loops(a, b):
    rows, inner, columns = len(a), len(b), len(b[0])
    result = [[0.0] * columns for _ in range(rows)]
    multiplications = 0
    for i in range(rows):
        for j in range(columns):
            total = 0.0
            for k in range(inner):
                total += a[i][k] * b[k][j]
                multiplications += 1
            result[i][j] = total
    return result, multiplications


rng = np.random.default_rng(0)
a = rng.random((60, 80))
b = rng.random((80, 50))
a_list, b_list = a.tolist(), b.tolist()  # plain Python lists

by_loops, multiplications = matmul_loops(a_list, b_list)
by_numpy = a @ b
print(multiplications)
print(by_numpy.shape)
print("same result:", np.allclose(by_loops, by_numpy))  # equal up to tiny rounding

loop_time = min(timeit.repeat(lambda: matmul_loops(a_list, b_list), repeat=3, number=3))
numpy_time = min(timeit.repeat(lambda: a @ b, repeat=3, number=3))
print("loops slower:", loop_time > numpy_time)

single = a.astype(np.float32) @ b.astype(np.float32)
print(single.dtype, single.nbytes, by_numpy.nbytes)
print("nearly equal:", np.allclose(single, by_numpy, rtol=1e-5))
print("exactly equal:", np.array_equal(single, by_numpy))  # exactly equal?
```

**Expected output**

```text
240000
(60, 50)
same result: True
loops slower: True
float32 12000 24000
nearly equal: True
exactly equal: False
```

Both versions do the arithmetic of 60 × 50 × 80 = 240,000 multiplications in principle. `a @ b` is faster because the repetition happens in compiled code (Harris et al., 2020), and NumPy uses an optimized linear algebra library for matrix products when it can (NumPy Developers, n.d.-d). How many times faster depends on the computer and the sizes, so measure it yourself: add `print(f"{loop_time / numpy_time:.1f}x")` at the end.

The last three lines compare `float32` with `float64`: half the bytes, nearly the same values, but not exactly the same. Compare floating-point results with `np.allclose`, not with `==`.

### Speed can cost memory

Broadcasting removes loops, but the array in the middle of a calculation can be much larger than the input or the output (NumPy Developers, n.d.-f). This program finds, for each of 2,000 points in space, the index of the nearest other point. The first function compares all pairs at once. The second handles 200 points at a time: still array arithmetic, with a short Python loop around it. `np.inf` is infinity, larger than every other number, and `argmin(axis=1)` gives the index of the smallest value in each row. Save it as `nearest.py`.

```python
import tracemalloc

import numpy as np


def nearest_all_at_once(points):
    n = len(points)
    difference = points.reshape(n, 1, 3) - points.reshape(1, n, 3)  # (n, n, 3)
    squared = (difference ** 2).sum(axis=2)  # (n, n)
    np.fill_diagonal(squared, np.inf)  # a point is not its own neighbor
    return squared.argmin(axis=1)


def nearest_in_chunks(points, size):
    n = len(points)
    nearest = np.zeros(n, dtype=np.int64)
    for start in range(0, n, size):
        chunk = points[start:start + size]
        difference = chunk.reshape(len(chunk), 1, 3) - points.reshape(1, n, 3)
        squared = (difference ** 2).sum(axis=2)  # (size, n)
        for row in range(len(chunk)):
            squared[row, start + row] = np.inf
        nearest[start:start + size] = squared.argmin(axis=1)
    return nearest


def measure(function, *arguments):
    tracemalloc.start()
    result = function(*arguments)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak


points = np.random.default_rng(0).random((2000, 3))
full, full_peak = measure(nearest_all_at_once, points)
chunked, chunked_peak = measure(nearest_in_chunks, points, 200)

print(2000 * 2000 * 3 * 8, 200 * 2000 * 3 * 8)  # bytes of "difference"
print(np.array_equal(full, chunked))
print(full_peak > 5 * chunked_peak)
```

**Expected output**

```text
96000000 9600000
True
True
```

The results are identical. The array `difference` shrinks from about 91.55 MB to 9.16 MB. Here `*arguments` passes any number of arguments on to `function`. Processing data in pieces like this is also how training handles datasets that do not fit in memory at once.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| A long effort brings almost no speedup | The changed part was not the bottleneck | Profile first |
| Times differ on every run | Other activity on the computer | Repeat, and use the smallest total |
| The timed code includes preparation or `print` | You measure something else | Time only the task |
| The fast version gives another answer | The rewrite changed the behavior | Compare with the slow version on small inputs |
| `MemoryError`, or the computer becomes very slow | A temporary array is too large | Calculate its bytes first; work in chunks |
| An array changed unexpectedly | An in-place operator, or a view | Copy when the old values are still needed |

## Summary

- Make it correct, measure, change the bottleneck, measure again.
- `timeit.repeat` compares versions; use the smallest total and the same task.
- `cProfile` shows where the time goes: `tottime` for the function itself, `cumtime` including its calls.
- Speeding up a fraction $p$ of a program by $k$ gives $1/((1-p)+p/k)$ for the whole.
- An array's data takes (number of items) × (bytes per item); temporary arrays add to the peak.
- Vectorization saves Python-level loops, and can cost memory; chunks are a middle way.

## Exercises

1. ★ How many bytes, and how many MB, does an array of shape (10000, 784) take with `float32`? With `float64`?
2. ★★ A program spends 2 seconds loading, 6 seconds preparing and 2 seconds computing. What is the speedup of the whole program if preparing becomes 3 times faster? What is the limit if only loading becomes faster?
3. ★★ Rewrite this function without a loop, using NumPy, and check that both give the same value for `a = np.array([1.0, 2.0, 3.0])` and `b = np.array([1.0, 0.0, 5.0])`.

   ```text
   def mean_squared_error(a, b):
       total = 0.0
       for i in range(len(a)):
           total += (a[i] - b[i]) ** 2
       return total / len(a)
   ```

4. ★★ Someone times `sum(np.arange(1_000_000).tolist())` against `np.arange(1_000_000).sum()` to show how fast `sum` is in NumPy. What is unfair, and how would you fix it?
5. ★★★ For 100,000 points with 3 coordinates of `float64`, how large would `difference` be in `nearest_all_at_once`, and in one chunk of 200 points? What is the largest chunk size that keeps `difference` within 100 MB?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

There are 10,000 × 784 = 7,840,000 items. With `float32` that is 31,360,000 bytes, about 29.91 MB. With `float64` it is 62,720,000 bytes, about 59.81 MB.

</details>

<details markdown="1">
<summary>Solution 2</summary>

The new time is 2 + 6/3 + 2 = 6 seconds, so the speedup is 10/6, about 1.67. Loading is the fraction 0.2, so even with no loading time at all the speedup is only 10/8 = 1.25.

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
import numpy as np


def mean_squared_error(a, b):
    total = 0.0
    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2
    return total / len(a)


def mean_squared_error_numpy(a, b):
    return ((a - b) ** 2).mean()


a = np.array([1.0, 2.0, 3.0])
b = np.array([1.0, 0.0, 5.0])
print(np.isclose(mean_squared_error(a, b), mean_squared_error_numpy(a, b)))
print(round(float(mean_squared_error_numpy(a, b)), 4))
```

**Expected output**

```text
True
2.6667
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

The first version also times making the array and converting it to a list, which is not part of adding. Prepare both inputs before timing, and check that the sums agree.

```python
import timeit

import numpy as np

array = np.arange(1_000_000)
numbers = array.tolist()

print(sum(numbers) == array.sum())
list_time = min(timeit.repeat(lambda: sum(numbers), repeat=3, number=5))
numpy_time = min(timeit.repeat(lambda: array.sum(), repeat=3, number=5))
```

**Expected output**

```text
True
```

To see how many times faster NumPy is on your computer, print `list_time / numpy_time`.

</details>

<details markdown="1">
<summary>Solution 5</summary>

All at once, `difference` has 100,000 × 100,000 × 3 items of 8 bytes: 240,000,000,000 bytes, about 228,882 MB. That is far more than an ordinary computer has. One chunk of 200 has 200 × 100,000 × 3 × 8 = 480,000,000 bytes, about 457.76 MB. Each point of a chunk costs 100,000 × 3 × 8 = 2,400,000 bytes, and 100 MB is 104,857,600 bytes, so the largest chunk has 43 points (104,857,600 / 2,400,000 ≈ 43.69, rounded down). The peak of the whole function is larger than `difference` alone, because `difference ** 2` and `squared` take memory too.

</details>

## References

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, *585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://www.nature.com/articles/s41586-020-2649-2
  - Supports: vectorization and looping inside NumPy (section "NumPy arrays" and Fig. 1d).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/C14-SharedMemory/performance_basics.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260609015619/https://diveintosystems.org/book/C14-SharedMemory/performance_basics.html)
  - Supports: speedup and Amdahl's law (Sec. 14.4.1).
- NumPy Developers. (n.d.-a). *NumPy 2.5 manual: Memory management in NumPy*. https://numpy.org/doc/2.5/reference/c-api/data_memory.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261025020808/https://numpy.org/doc/2.5/reference/c-api/data_memory.html)
  - Supports: NumPy's data allocations are traced by `tracemalloc` (section "Example of memory tracing with np.lib.tracemalloc_domain").
- NumPy Developers. (n.d.-b). *NumPy 2.5 manual: numpy.ndarray.nbytes*. https://numpy.org/doc/2.5/reference/generated/numpy.ndarray.nbytes.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261025020807/https://numpy.org/doc/2.5/reference/generated/numpy.ndarray.nbytes.html)
  - Supports: the meaning of `nbytes`.
- NumPy Developers. (n.d.-c). *NumPy 2.5 manual: Copies and views*. https://numpy.org/doc/2.5/user/basics.copies.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201302/https://numpy.org/doc/2.5/user/basics.copies.html)
  - Supports: views share the data buffer of another array (sections "View" and "Indexing operations").
- NumPy Developers. (n.d.-d). *NumPy 2.5 manual: numpy.matmul*. https://numpy.org/doc/2.5/reference/generated/numpy.matmul.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201526/https://numpy.org/doc/2.5/reference/generated/numpy.matmul.html)
  - Supports: `@` as the matrix product and the use of an optimized BLAS (Basic Linear Algebra Subprograms) library when possible (section "Notes").
- NumPy Developers. (n.d.-e). *NumPy 2.5 manual: Random Generator*. https://numpy.org/doc/2.5/reference/random/generator.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201617/https://numpy.org/doc/2.5/reference/random/generator.html)
  - Supports: `default_rng` and its seed; no version compatibility guarantee (section "No Compatibility Guarantee").
- NumPy Developers. (n.d.-f). *NumPy 2.5 manual: Broadcasting*. https://numpy.org/doc/2.5/user/basics.broadcasting.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201302/https://numpy.org/doc/2.5/user/basics.broadcasting.html)
  - Supports: broadcasting can use much memory, and an outer loop in Python can then be better (closing section).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: timeit — Measure execution time of small code snippets*. https://docs.python.org/3.14/library/timeit.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261022202040/https://docs.python.org/3.14/library/timeit.html)
  - Supports: `timeit` and `repeat`; using the minimum (note under `Timer.repeat`); garbage collection is off during timing (note under `Timer.timeit`).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python profilers*. https://docs.python.org/3.14/library/profile.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261122214626/https://docs.python.org/3.14/library/profile.html)
  - Supports: what a profile is, the column meanings, and that profilers are not for benchmarking (sections "Introduction to the profilers" and "Instant User's Manual").
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: tracemalloc — Trace memory allocations*. https://docs.python.org/3.14/library/tracemalloc.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261030024557/https://docs.python.org/3.14/library/tracemalloc.html)
  - Supports: tracing Python's memory blocks; `get_traced_memory` returns the current and peak size.

## Related chapters

- [02-04 Algorithms and complexity](04-algorithms-and-complexity.md)
- [02-05 NumPy arrays](05-numpy-arrays.md)
- [02-06 Debugging and testing](06-debugging-and-testing.md)
- [01-03 Parallelism and accelerators](../01-computing/03-parallelism-and-accelerators.md)
- [03-02 Vectors and matrices](../03-mathematics/02-vectors-and-matrices.md)

[← 02-07 Files and text encoding](07-files-and-text-encoding.md) · [Part 02](README.md) · [03-01 Notation and functions →](../03-mathematics/01-notation-and-functions.md)
