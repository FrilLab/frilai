# Algorithms and complexity

[한국어](../../ko/02-programming/04-algorithms-and-complexity.md) · **English**

[← 02-03 Modules and environments](03-modules-and-environments.md) · [Part 02](README.md) · [02-05 NumPy arrays →](05-numpy-arrays.md)

## Learning objectives

After this chapter you will be able to:

- count the basic operations a program performs for an input of size n
- describe how that count grows using big-O notation
- write linear search and binary search, and say when binary search may be used
- write a recursive function with a base case
- explain why a hash table finds a key quickly on average, and when it does not

## Prerequisites

- [02-02 Python data structures](02-python-data-structures.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Make a folder with `mkdir frilai-02-04` and then `cd frilai-02-04`, and run each file with `python3 <file name>` (on Windows, `py <file name>`).

## Motivation and intuition

Think of a number from 1 to 100, and let a friend guess it. After each guess you say "higher" or "lower". A friend who guesses 1, 2, 3 and so on may need 100 guesses. A friend who always guesses the middle of what is left needs at most 7.

Both friends get the right answer. Their **methods** differ, and the difference gets larger as the range grows. For a range of a million, the first may need a million guesses and the second at most 20.

Machine learning works with large amounts of data, so this difference decides whether a program finishes. We compare methods by **counting operations**, not by timing them. Times depend on the computer; counts do not.

## Key terms

- algorithm
- time complexity
- big-O notation
- linear search
- binary search
- recursion
- hash function
- hash table

## Concepts and definitions

> **Definition: algorithm**
> An algorithm is a finite list of exact steps that turns an input into an output.

> **Definition: time complexity**
> The time complexity of an algorithm describes how the number of basic operations grows with the size of the input, usually written n (Morin, n.d.).

A **basic operation** is a step whose cost does not depend on n, such as one comparison or one addition. The **worst case** is the input of size n that needs the most operations.

### Linear and binary search

> **Definition: linear search and binary search**
> Linear search looks at the items one by one until it finds the target or runs out. Binary search works on a **sorted** list: it looks at the middle item and throws away the half that cannot contain the target.

Python's `bisect` module does binary search on sorted lists (Python Software Foundation, n.d.-a). We will write our own to count its steps.

### Recursion

> **Definition: recursion**
> A function is recursive when it calls itself. It needs a **base case**, an input it answers without calling itself, and every other call must move towards that base case.

The factorial of n, the product 1 × 2 × … × n, is a standard example. Save this as `factorial.py`.

```python
def factorial(n):
    if n <= 1:  # base case
        return 1
    return n * factorial(n - 1)  # a smaller problem


print(factorial(1))
print(factorial(5))
```

**Expected output**

```text
1
120
```

`factorial(5)` waits for `factorial(4)`, which waits for `factorial(3)`, and so on. Each waiting call uses memory, and Python stops when too many pile up. The limit protects the interpreter from crashing (Python Software Foundation, n.d.-b). A function with no base case runs into it:

<!-- ci: expect-error=RecursionError -->
```python
def forever(n):
    return forever(n - 1)  # no base case


forever(10)
```

This program stops with `RecursionError`.

### Hash tables

How can a dictionary find a key without looking at every entry?

> **Definition: hash function and hash table**
> A hash function turns a key into a whole number. A hash table uses that number to choose one of a fixed number of places, called buckets, and stores the key there (Morin, n.d.).

To find a key, compute its number again and look only in that bucket. Two keys can land in the same bucket; this is a **collision**. If keys spread evenly and the table grows as it fills, each bucket stays short, and a lookup takes about the same time for a large table as for a small one. If many keys share a bucket, a lookup has to go through them one by one (Morin, n.d.).

Python's `dict` and `set` are built on hashing. The number that `hash()` gives a string changes from one run of Python to the next, on purpose (Python Software Foundation, n.d.-c). The toy table below therefore uses its own simple function, so that you see the same buckets every time.

## Mathematical foundations

Big-O notation keeps the part of a count that matters when n is large.

$$
f(n) = O(g(n))
$$

This reads "f of n is big-O of g of n". It means that there are constants c greater than 0 and a starting point n₀ such that f(n) is at most c times g(n) for every n from n₀ on (Morin, n.d.). In words: apart from a constant factor, f grows no faster than g.

For example, 3n + 5 is at most 4n once n is at least 5, so 3n + 5 is $O(n)$. In practice you keep the fastest-growing term and drop its constant factor.

| Notation | Name | Example |
|---|---|---|
| $O(1)$ | constant | reading a list item by index |
| $O(\log n)$ | logarithmic | binary search |
| $O(n)$ | linear | linear search |
| $O(n \log n)$ | "n log n" | merge sort |
| $O(n^2)$ | quadratic | comparing every pair |

Here $\log n$ means the base-2 logarithm: about how many times n can be halved before reaching 1. The base only changes a constant factor, so big-O notation does not need it.

> **Simplification:** Big-O is an upper limit, ignores constant factors and says nothing about small inputs. An $O(n^2)$ method can be the faster one for ten items. Chapter 02-08 covers measuring real running time.

## Step by step

Binary search for 23 in this sorted list of eight numbers. `low` and `high` are the indexes of the part that may still hold the target, and `middle` is `(low + high) // 2`.

```text
index:  0  1  2   3   4   5   6   7
value:  2  5  8  12  16  23  38  56
```

| Step | `low` | `high` | `middle` | value there | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | 12 | 12 is less than 23: search to the right |
| 2 | 4 | 7 | 5 | 23 | found |

Two looks were enough. Linear search would have looked at six items.

## Implementation from first principles

### Counting search steps

Save this as `search.py`.

```python
def linear_search(items, target):
    steps = 0
    for i, item in enumerate(items):
        steps += 1
        if item == target:
            return i, steps
    return None, steps


def binary_search(items, target):  # items must be sorted
    low, high = 0, len(items) - 1
    steps = 0
    while low <= high:
        middle = (low + high) // 2
        steps += 1  # one item examined
        if items[middle] == target:
            return middle, steps
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return None, steps


print(binary_search([2, 5, 8, 12, 16, 23, 38, 56], 23))

for n in [10, 1000, 1_000_000]:  # _ only makes a long number easier to read
    items = range(n)  # the numbers 0 to n - 1, already sorted
    worst = n - 1  # the last item
    print(n, linear_search(items, worst)[1], binary_search(items, worst)[1])
```

**Expected output**

```text
(5, 2)
10 10 4
1000 1000 10
1000000 1000000 20
```

Multiplying n by 1000 multiplies the linear count by 1000, and adds only about 10 to the binary count.

### Counting comparisons in sorting

**Selection sort** finds the smallest remaining item again and again. **Merge sort** splits the list in half, sorts each half by recursion, and merges the two sorted halves. Save this as `sorting.py`.

```python
def selection_sort(items):
    items = list(items)  # work on a copy
    comparisons = 0
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]  # swap
    return items, comparisons


def merge_sort(items):
    if len(items) <= 1:  # base case
        return list(items), 0
    half = len(items) // 2
    left, left_count = merge_sort(items[:half])
    right, right_count = merge_sort(items[half:])
    merged, i, j, count = [], 0, 0, left_count + right_count
    while i < len(left) and j < len(right):
        count += 1
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    return merged + left[i:] + right[j:], count


print(selection_sort([5, 2, 9, 1])[0], merge_sort([5, 2, 9, 1])[0])

for n in [8, 64, 1024]:
    data = [(i * 37) % n for i in range(n)]  # 0 to n - 1, shuffled
    print(n, selection_sort(data)[1], merge_sort(data)[1])
```

**Expected output**

```text
[1, 2, 5, 9] [1, 2, 5, 9]
8 28 17
64 2016 318
1024 523776 8161
```

Selection sort always makes n(n − 1)/2 comparisons, which is $O(n^2)$. Merge sort is $O(n \log n)$ (Morin, n.d.). No method that sorts only by comparing items can do better than that order in the worst case (Morin, n.d.).

In real programs use `sorted` or `list.sort`. They are **stable**: items with equal keys keep their original order (Python Software Foundation, n.d.-d).

### When recursion repeats work

The Fibonacci numbers start 0, 1, and each later one is the sum of the two before it. Save this as `fibonacci.py`.

```python
def fib_slow(n):  # returns (value, number of calls)
    if n < 2:
        return n, 1
    first, first_calls = fib_slow(n - 1)
    second, second_calls = fib_slow(n - 2)
    return first + second, first_calls + second_calls + 1


def fib_memo(n, seen):
    if n < 2:
        return n, 1
    if n in seen:  # answers already known
        return seen[n], 1
    first, first_calls = fib_memo(n - 1, seen)
    second, second_calls = fib_memo(n - 2, seen)
    seen[n] = first + second  # remember the answer
    return seen[n], first_calls + second_calls + 1


for n in [10, 20]:
    value, slow_calls = fib_slow(n)
    memo_calls = fib_memo(n, {})[1]
    print(n, value, slow_calls, memo_calls)
```

**Expected output**

```text
10 55 177 19
20 6765 21891 39
```

The first function solves the same small problems over and over. Remembering each answer in a dictionary, called **memoization**, turns thousands of calls into a few dozen.

### A small hash table

Save this as `hash_table.py`.

```python
def toy_hash(word):
    number = 0
    for letter in word:
        number = number * 31 + ord(letter)  # ord: the character's number
    return number


def build_table(words, size):
    # one empty list per bucket; _ is a name for a value we do not use
    buckets = [[] for _ in range(size)]
    for word in words:
        buckets[toy_hash(word) % size].append(word)
    return buckets


def lookup(buckets, word):
    comparisons = 0
    for stored in buckets[toy_hash(word) % len(buckets)]:
        comparisons += 1
        if stored == word:
            return True, comparisons
    return False, comparisons


words = [f"word{i}" for i in range(1000)]
for size in [1, 10, 2000]:
    table = build_table(words, size)
    # sum adds up all the numbers
    total = sum(lookup(table, word)[1] for word in words)
    print(size, total / len(words))
```

**Expected output**

```text
1 500.5
10 50.5
2000 1.287
```

The last column is the average number of comparisons to find a stored word. With one bucket the table is just a list. With more buckets than words, a lookup needs close to one comparison.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Binary search misses an item that is there | The list is not sorted | Sort it first, or use linear search |
| Binary search never ends | `low` or `high` does not move past `middle` | Use `middle + 1` and `middle - 1` |
| `RecursionError` | No base case, a base case that is never reached, or very deep recursion | Check the base case, or use a loop |
| A program is fine on 100 items and stuck on 1,000,000 | A nested loop, or `in` on a list inside a loop | Use a set or dictionary for membership |
| "Same big-O, so same speed" | Big-O drops constant factors | Measure when the difference matters |

## Summary

- Compare algorithms by how their operation counts grow with the input size.
- Big-O keeps the fastest-growing term and ignores constant factors.
- Linear search is $O(n)$; binary search is $O(\log n)$ but needs sorted data.
- A recursive function needs a base case; remembering results can remove repeated work.
- Merge sort is $O(n \log n)$; simple methods such as selection sort are $O(n^2)$.
- A hash table is fast on average when keys spread evenly over the buckets.

## Exercises

1. ★ Put these in order from slowest-growing to fastest-growing: $O(n^2)$, $O(1)$, $O(n \log n)$, $O(n)$, $O(\log n)$.
2. ★★ Trace binary search for 5 in the list of the Step by step section. List the values it looks at.
3. ★★ A function checks for duplicates by comparing every pair. Write it and a version using a set, and count the steps of both for 1000 different items.
4. ★★ What is the big-O of `for i in range(n)` containing `for j in range(n)`? And of two such loops over `range(n)` one after the other, not nested?
5. ★★★ Write binary search as a recursive function.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

$O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

It looks at 12 (too large, so go left), then at 5, and stops.

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
def has_duplicate_pairs(items):
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1
            if items[i] == items[j]:
                return True, steps
    return False, steps


def has_duplicate_set(items):
    seen, steps = set(), 0
    for item in items:
        steps += 1
        if item in seen:
            return True, steps
        seen.add(item)  # add puts an item into a set
    return False, steps


data = list(range(1000))
print(has_duplicate_pairs(data))
print(has_duplicate_set(data))
```

**Expected output**

```text
(False, 499500)
(False, 1000)
```

The pair version is $O(n^2)$; the set version is $O(n)$ on average, and uses extra memory for the set.

</details>

<details markdown="1">
<summary>Solution 4</summary>

Nested: n times n steps, so $O(n^2)$. One after the other: 2n steps, so $O(n)$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

```python
def search(items, target, low, high):
    if low > high:  # base case: nothing left
        return None
    middle = (low + high) // 2
    if items[middle] == target:
        return middle
    if items[middle] < target:
        return search(items, target, middle + 1, high)
    return search(items, target, low, middle - 1)


items = [2, 5, 8, 12, 16, 23, 38, 56]
print(search(items, 23, 0, len(items) - 1))
print(search(items, 7, 0, len(items) - 1))
```

**Expected output**

```text
5
None
```

</details>

## References

- Morin, P. (n.d.). *Open data structures (in pseudocode)* (Edition 0.1Gβ). Retrieved December 22, 2026, from https://opendatastructures.org/ods-python.pdf (archived: https://web.archive.org/web/20261103043236/https://opendatastructures.org/ods-python.pdf)
  - Supports: counting operations and big-O notation (Sec. 1.3.3); time complexity (Sec. 1.5); hashing with chaining (Sec. 5.1); merge sort is O(n log n) (Theorem 11.1) and the lower bound for comparison sorting (Theorem 11.5).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: bisect — array bisection algorithm*. https://docs.python.org/3.14/library/bisect.html
  - Supports: binary search on sorted lists (page introduction).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: sys — system-specific parameters and functions*. https://docs.python.org/3.14/library/sys.html
  - Supports: the recursion limit (entry "sys.getrecursionlimit").
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Command line and environment*. https://docs.python.org/3.14/using/cmdline.html
  - Supports: hash values of strings are randomized between runs (option `-R`).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Sorting techniques*. https://docs.python.org/3.14/howto/sorting.html
  - Supports: Python's sorts are stable (section "Sort stability and complex sorts").

## Related chapters

- [02-02 Python data structures](02-python-data-structures.md)
- [02-05 NumPy arrays](05-numpy-arrays.md)
- [02-08 Performance basics](08-performance-basics.md)

[← 02-03 Modules and environments](03-modules-and-environments.md) · [Part 02](README.md) · [02-05 NumPy arrays →](05-numpy-arrays.md)
