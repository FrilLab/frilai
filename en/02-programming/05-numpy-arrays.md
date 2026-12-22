# NumPy arrays

[한국어](../../ko/02-programming/05-numpy-arrays.md) · **English**

[← 02-04 Algorithms and complexity](04-algorithms-and-complexity.md) · [Part 02](README.md) · [02-06 Debugging and testing →](06-debugging-and-testing.md)

## Learning objectives

After this chapter you will be able to:

- install a pinned NumPy into a virtual environment and check the download by its hash
- create arrays and read their shape, number of dimensions and data type
- index and slice arrays, and tell a view from a copy
- reduce an array along a chosen axis
- predict the result shape of broadcasting
- replace a Python loop with an array expression

## Prerequisites

- [02-02 Python data structures](02-python-data-structures.md)
- [02-03 Modules and environments](03-modules-and-environments.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T1 (standard library and NumPy 2.5.5) | Python 3.12 to 3.14; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | One NumPy file of 5.3 to 15.0 MB |

## Before you start

NumPy is the first package in this book that does not come with Python. Install it into a [virtual environment](03-modules-and-environments.md#step-by-step), not into your system's Python. NumPy 2.5.5 needs Python 3.12 or later (Python Package Index, n.d.).

> **Warning:** The next step downloads software from the Python Package Index (PyPI). One file of 5.3 to 15.0 MB is downloaded, depending on your computer (1 MB is 1,048,576 bytes), and the installed size is larger. NumPy is distributed under the BSD 3-Clause (Berkeley Software Distribution) license, and its files include parts under other open licenses (Python Package Index, n.d.).

**1.** First check your Python version with `python3 --version` (on Windows, `py -3 --version`). The hashes below cover Python 3.12 to 3.14 only. If yours is outside that range, install one of those versions and use `python3.14` (on Windows, `py -3.14`) in place of `python3` (`py -3`) when you create the environment. Then make a folder, create an environment and activate it, as in 02-03. On macOS and Linux:

```bash
mkdir frilai-02-05
cd frilai-02-05
python3 -m venv .venv
source .venv/bin/activate
```

On Windows (PowerShell):

```powershell
mkdir frilai-02-05
cd frilai-02-05
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

**2.** Save the following as `requirements-numpy.txt` in that folder. It pins the version and lists the SHA-256 (Secure Hash Algorithm, 256-bit) hash of each file that PyPI publishes for Python 3.12 to 3.14 on 64-bit Windows (x86_64), macOS (arm64 and x86_64) and common Linux (x86_64 and arm64) (Python Package Index, n.d.). Copy it exactly; a `\` at the end of a line means the line continues.

```text
numpy==2.5.5 \
    --hash=sha256:7da9a248f149cfbb220c6da964a59c8d051d516704f7758acfb81eb382a05d97 \
    --hash=sha256:b96e9ee49ccbdb5676359f852a4497f7a9c5df6c377d8877f5330d6fd3ff42e4 \
    --hash=sha256:a3856a97e48ed8371c680fb04120b99fbcc29f2076ebe6dc3deb34f77947c5ca \
    --hash=sha256:f5e8603f0892d1b848e12124863b5b29af72383ee9b25ddc6fe4967d4c1ee6ef \
    --hash=sha256:a0750f2156d53446caca85663d0b65d67214e1664b9050454a731ea1418d176a \
    --hash=sha256:704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507 \
    --hash=sha256:919eb420662b0b4ba34889df503f3d5329775b0c1d5f7e5f5af4fba8315b1e30 \
    --hash=sha256:228e3d90e967495d61ddc79dd64e95267aae3bcf1b1c516a6186429106a0b444 \
    --hash=sha256:7e71ac4284c700afa654e2d15b1b174166710dca932f24045e5dc92001b5bda0 \
    --hash=sha256:e0cf407a83118faf0463ade48a4533982f1737c7c58aac29e08855f7d9ad2977 \
    --hash=sha256:ac910558645a4b006f70596b450712b8564730c1b2ac10291fcedd656d321ec0 \
    --hash=sha256:ae2b8285d0b4eed24739c3ca9ec0fa424a0247489c01e1d5fe2815a599e11d33 \
    --hash=sha256:824025655df929268bfe6b47ed91a00d14209a6f760847cf150be446829e1ce4 \
    --hash=sha256:e0608d1585557b68dcb6a70a41654f7536567960afad79d91752d2863b242b68 \
    --hash=sha256:ab3ff087826c49d07953d0219eb00663ce5b1a0ef0a6b757e1ac041b09387428 \
    --hash=sha256:7ca51125c76817de53473dae31ddc17213776472761bea9cca68a1a0037a4827 \
    --hash=sha256:229743571f901a082f031f511dc4f926b4b4a714075d98b1ff2af62d836365ac \
    --hash=sha256:1c24be6a82f5f257afc4dbefde4c3b56dee02146dfed2be2811940e79576b237 \
    --hash=sha256:cc6eb7502facce90349b4097a26821af224aaa0ab36e78304711cdb544352882 \
    --hash=sha256:c48960d420e90cf305cb1fde0d4e6082cc90512cda87a9acf0b6e04e91cf4abe \
    --hash=sha256:20145b11776d2f7570cd61351b156a51d3a341822282095baa819d87272bc710
```

**3.** Install, with the environment active:

```bash
python -m pip install --require-hashes --only-binary=:all: -r requirements-numpy.txt
```

`--require-hashes` makes pip stop if the downloaded file does not match one of the listed hashes. `--only-binary=:all:` refuses source code that would have to be built, which would run code during installation (The pip developers, n.d.). If pip reports that no matching distribution or hash exists, your Python version or computer is not in the list. Do not remove the check: take the hash of the file for your computer from the NumPy 2.5.5 page on PyPI and add it.

**4.** Check the installation. Save this as `check_numpy.py` and run `python check_numpy.py`. Run every program in this chapter the same way, with the environment active.

```python
import numpy as np

print(np.__version__)
```

**Expected output**

```text
2.5.5
```

## Motivation and intuition

A grayscale image is a table of brightness values. A dataset is a table with one row per example. A model's weights are tables of numbers. Machine learning mostly does the same arithmetic on every entry of such tables.

With lists, you write the loop yourself. With NumPy, you write the arithmetic once for the whole table, and NumPy runs the loop inside compiled code (Harris et al., 2020). The program is shorter, closer to the mathematics, and usually much faster for large tables.

## Key terms

- array (N-dimensional array, ndarray)
- shape
- axis
- data type (dtype)
- view
- reduction
- broadcasting
- vectorization

## Concepts and definitions

### Arrays, shapes and data types

> **Definition: array**
> A NumPy array (`ndarray`) is a grid of values that all have the same data type. Its **shape** is a tuple giving the number of items along each dimension. Each dimension is called an **axis**, numbered from 0 (NumPy Developers, n.d.-a).

Save this as `arrays.py`. The name `np` is the usual short name for NumPy.

```python
import numpy as np

a = np.array([3, 1, 4])  # from a list
print(a)
print(a.shape, a.ndim, a.dtype)

table = np.array([[1, 2, 3], [4, 5, 6]])  # 2 rows, 3 columns
print(table)
print(table.shape, table.ndim, table.size)

print(np.zeros((2, 2)))  # filled with 0.0
print(np.arange(6).reshape(2, 3))  # 0 to 5, arranged as 2 by 3
```

**Expected output**

```text
[3 1 4]
(3,) 1 int64
[[1 2 3]
 [4 5 6]]
(2, 3) 2 6
[[0. 0.]
 [0. 0.]]
[[0 1 2]
 [3 4 5]]
```

`size` is the total number of items. `reshape` arranges the same values into another shape with the same size.

> **Definition: data type (dtype)**
> The dtype of an array says how each item is stored, for example `int64` (a 64-bit whole number) or `float64` (a 64-bit floating-point number) (NumPy Developers, n.d.-b).

Unlike a Python `int`, a NumPy integer has a fixed size, so a result that does not fit wraps around without an error (NumPy Developers, n.d.-b). Save this as `dtypes.py`.

```python
import numpy as np

whole = np.array([1, 2, 3])
real = np.array([1.0, 2.5])
print(whole.dtype, real.dtype)

whole[0] = 7.9  # an integer array drops the fraction
print(whole)
print(real.astype(np.int64))  # a converted copy

small = np.array([127], dtype=np.int8)  # int8 holds -128 to 127
print(small + np.int8(1))
```

**Expected output**

```text
int64 float64
[7 2 3]
[1 2]
[-128]
```

### Indexing, slicing and views

A two-dimensional array takes one index per axis, separated by a comma: `[row, column]`. Save this as `indexing.py`.

```python
import numpy as np

x = np.arange(12).reshape(3, 4)
print(x)
print(x[1, 2])  # row 1, column 2
print(x[0])  # the first row
print(x[:, 1])  # ":" means every row; column 1
print(x[1:, 2:])  # rows from 1, columns from 2
print(x[x > 8])  # a mask: the items where the test is True

row = x[0]  # a view of the first row
row[0] = 100
print(x[0])

separate = x[1].copy()
separate[0] = 100
print(x[1])
```

**Expected output**

```text
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
6
[0 1 2 3]
[1 5 9]
[[ 6  7]
 [10 11]]
[ 9 10 11]
[100   1   2   3]
[4 5 6 7]
```

> **Definition: view**
> A view is an array that shows the data of another array without copying it (NumPy Developers, n.d.-c).

Selecting a sub-array with numbers and slices gives a view; selecting a single item, such as `x[1, 2]`, gives a single value. Indexing with a mask or a list of indexes gives a copy (NumPy Developers, n.d.-c). This differs from lists, where a slice is a new list. Use `.copy()` when you need separate data.

### Elementwise arithmetic

Arithmetic between arrays of the same shape works item by item. Save this as `elementwise.py`.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
print(a + b)
print(a * b)  # item by item, not a matrix product
print(a ** 2)
print(a > 1)

print([1, 2, 3] * 2)  # a list is repeated
print(a * 2)  # an array is multiplied
```

**Expected output**

```text
[11 22 33]
[10 40 90]
[1 4 9]
[False  True  True]
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

Matrix multiplication, written `@`, is a different operation. Chapter 03-02 covers it.

### Reductions along an axis

> **Definition: reduction**
> A reduction combines many values into fewer, as `sum`, `mean` and `max` do. The `axis` argument says which axis is combined and therefore disappears from the shape (NumPy Developers, n.d.-d).

Save this as `reductions.py`.

```python
import numpy as np

x = np.array([[1, 2, 3], [4, 5, 6]])  # shape (2, 3)
print(x.sum())  # everything
print(x.sum(axis=0))  # down the rows: one value per column
print(x.sum(axis=1))  # across the columns: one value per row
print(x.mean(axis=0))
print(x.max(axis=1))
print(x.argmax(axis=1))  # the index of the largest, not the value

kept = x.sum(axis=1, keepdims=True)  # keep the axis, with length 1
print(kept.shape)
print(kept)
```

**Expected output**

```text
21
[5 7 9]
[ 6 15]
[2.5 3.5 4.5]
[3 6]
[2 2]
(2, 1)
[[ 6]
 [15]]
```

### Broadcasting

> **Definition: broadcasting**
> Broadcasting is the rule that lets arrays of different shapes take part in elementwise arithmetic. NumPy compares the shapes from the last axis backwards. Two lengths are compatible when they are equal or one of them is 1. A missing axis counts as 1. An axis of length 1 is reused as often as needed (NumPy Developers, n.d.-e).

Save this as `broadcasting.py`.

```python
import numpy as np

x = np.array([[1, 2, 3], [4, 5, 6]])  # shape (2, 3)
print(x + 10)  # one number meets every item
print(x * np.array([1, 0, -1]))  # shape (3,): used on every row

column = np.array([100, 200]).reshape(2, 1)  # shape (2, 1)
print(x + column)  # used on every column
```

**Expected output**

```text
[[11 12 13]
 [14 15 16]]
[[ 1  0 -3]
 [ 4  0 -6]]
[[101 102 103]
 [204 205 206]]
```

Shapes that break the rule raise an error. Here the last lengths are 3 and 2:

<!-- ci: expect-error=ValueError -->
```python
import numpy as np

np.array([[1, 2, 3], [4, 5, 6]]) + np.array([1, 2])
```

This program stops with `ValueError`.

## Mathematical foundations

Let $x_{ij}$ be the item in row $i$, column $j$ of a table with $m$ rows and $n$ columns. Summing along axis 0 adds over the row number $i$ and leaves one value for each column $j$.

$$
s_j = \sum_{i=1}^{m} x_{ij}
$$

In words: the value for column j is the sum of that column. Summing along axis 1 adds over the column number instead, and leaves one value per row.

**Standardizing** a column means subtracting its mean and dividing by its standard deviation, the square root of the average squared distance from the mean.

$$
z_{ij} = \frac{x_{ij} - \mu_j}{\sigma_j}
$$

Here $\mu_j$ is the mean of column $j$ and $\sigma_j$ its standard deviation. Each standardized column has mean 0 and standard deviation 1 (when $\sigma_j > 0$).

## Step by step

Add an array of shape (3, 1) to one of shape (4,). Line the shapes up on the right and fill the missing axis with 1.

| | axis 0 | axis 1 |
|---|---|---|
| first array | 3 | 1 |
| second array | 1 | 4 |
| result | 3 | 4 |

On each axis one length is 1 or the two are equal, so the shapes are compatible, and the result has the larger length on each axis. With values 0, 10, 20 down the side and 0, 1, 2, 3 across the top, every pair is added once. Save this as `outer.py`.

```python
import numpy as np

down = np.array([0, 10, 20]).reshape(3, 1)
across = np.array([0, 1, 2, 3])
result = down + across
print(result.shape)
print(result)
```

**Expected output**

```text
(3, 4)
[[ 0  1  2  3]
 [10 11 12 13]
 [20 21 22 23]]
```

## Implementation from first principles

We standardize the columns of a small table twice: first with lists and loops, then with NumPy. The first version counts how many items it visits. The data are made up, with numbers chosen so that the results are exact. Save this as `standardize_lists.py`. It needs no NumPy.

```python
def standardize(table):
    rows, columns = len(table), len(table[0])
    result = [[0.0] * columns for _ in range(rows)]
    visits = 0
    for j in range(columns):
        total = 0.0
        for i in range(rows):
            total += table[i][j]
            visits += 1
        mean = total / rows
        squares = 0.0
        for i in range(rows):
            squares += (table[i][j] - mean) ** 2
            visits += 1
        std = (squares / rows) ** 0.5  # ** 0.5 is the square root
        for i in range(rows):
            result[i][j] = (table[i][j] - mean) / std
            visits += 1
    return result, visits


data = [[1, 10], [3, 10], [1, 30], [3, 30]]
result, visits = standardize(data)
for row in result:
    print(row)
print(visits)
```

**Expected output**

```text
[-1.0, -1.0]
[1.0, -1.0]
[-1.0, 1.0]
[1.0, 1.0]
24
```

The table has 4 rows and 2 columns, and every item is visited 3 times: 24 visits. For m rows and n columns that is 3mn, so the work grows with the number of items.

## Practical implementation

> **Definition: vectorization**
> Vectorization means writing an operation on whole arrays instead of on one item at a time (Harris et al., 2020).

Save this as `standardize_numpy.py`.

```python
import numpy as np

data = np.array([[1, 10], [3, 10], [1, 30], [3, 30]])

mean = data.mean(axis=0)  # shape (2,): one per column
std = data.std(axis=0)
result = (data - mean) / std  # broadcasting: (4, 2) with (2,)

print(mean)
print(std)
print(result)
print(result.mean(axis=0), result.std(axis=0))
```

**Expected output**

```text
[ 2. 20.]
[ 1. 10.]
[[-1. -1.]
 [ 1. -1.]
 [-1.  1.]
 [ 1.  1.]]
[0. 0.] [1. 1.]
```

Each loop of the first version has become one expression.

| Lists and loops | NumPy |
|---|---|
| loop that adds up a column, then divides | `data.mean(axis=0)` |
| loop that adds up squared distances | `data.std(axis=0)` |
| nested loop that builds the result | `(data - mean) / std` |

The arithmetic has not disappeared. NumPy still visits every item, but inside compiled code, so your program runs far fewer Python instructions (Harris et al., 2020).

> **Simplification:** A column whose values are all equal has standard deviation 0, and dividing by it fails to give a useful number. Real preprocessing must handle that case, and must compute the mean and standard deviation from training data only. Chapter 04-03 explains why.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | The environment is not active | Activate it, or run the environment's Python |
| Fractions disappear | Assigning into an integer array | Create it with `dtype=np.float64` |
| Large numbers turn negative | A small integer dtype wrapped around | Use a larger dtype |
| Changing a slice changes the original | A slice is a view | `.copy()` |
| Sums have the wrong length | The wrong `axis` | The named axis is the one that disappears |
| The result has a surprising large shape | Broadcasting (3, 1) with (3,) gives (3, 3) | Print the shapes and reshape on purpose |
| `if a > 0:` raises `ValueError` | An array of several truth values has no single answer | Use `(a > 0).all()` or `.any()` |

## Summary

- An array holds values of one dtype in a shape; each dimension is an axis.
- Integer dtypes have a fixed size and can wrap around.
- Slices are views; masks and index lists give copies.
- A reduction removes the axis you name, unless you keep it with `keepdims=True`.
- Broadcasting compares shapes from the right: equal or 1.
- Vectorized code states the arithmetic once for the whole array.

## Exercises

1. ★ What are the shape and `size` of `np.zeros((4, 5))`? What is the shape of its `sum(axis=0)`?
2. ★★ For `x = np.arange(12).reshape(3, 4)`, write expressions for the last column, and for the even numbers in `x`.
3. ★★ Without running it, give the result shapes of: (5, 3) with (3,); (5, 3) with (5,); (2, 1, 4) with (3, 1).
4. ★★ Divide each row of `np.array([[1.0, 3.0], [2.0, 2.0]])` by the sum of that row.
5. ★★★ Given the points 0, 3 and 7 on a line, build the table of distances between every pair, with no loop. `np.abs` gives absolute values.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

Shape (4, 5) and size 20. `sum(axis=0)` removes the first axis, giving shape (5,).

</details>

<details markdown="1">
<summary>Solution 2</summary>

```python
import numpy as np

x = np.arange(12).reshape(3, 4)
print(x[:, -1])
print(x[x % 2 == 0])
```

**Expected output**

```text
[ 3  7 11]
[ 0  2  4  6  8 10]
```

</details>

<details markdown="1">
<summary>Solution 3</summary>

(5, 3) with (3,) gives (5, 3). (5, 3) with (5,) is an error, because the last lengths are 3 and 5. (2, 1, 4) with (3, 1) gives (2, 3, 4).

</details>

<details markdown="1">
<summary>Solution 4</summary>

Keep the summed axis so that the shapes are (2, 2) and (2, 1).

```python
import numpy as np

x = np.array([[1.0, 3.0], [2.0, 2.0]])
print(x / x.sum(axis=1, keepdims=True))
```

**Expected output**

```text
[[0.25 0.75]
 [0.5  0.5 ]]
```

</details>

<details markdown="1">
<summary>Solution 5</summary>

A column of shape (3, 1) minus a row of shape (3,) gives every difference, with shape (3, 3).

```python
import numpy as np

points = np.array([0, 3, 7])
print(np.abs(points.reshape(3, 1) - points))
```

**Expected output**

```text
[[0 3 7]
 [3 0 4]
 [7 4 0]]
```

</details>

## References

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, *585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://www.nature.com/articles/s41586-020-2649-2
  - Supports: arrays, views, vectorization and broadcasting, and looping inside NumPy (section "NumPy arrays" and Fig. 1).
- NumPy Developers. (n.d.-a). *NumPy 2.5 manual: NumPy: the absolute basics for beginners*. https://numpy.org/doc/2.5/user/absolute_beginners.html
  - Supports: arrays, shape, axes, size and reshaping.
- NumPy Developers. (n.d.-b). *NumPy 2.5 manual: Data types*. https://numpy.org/doc/2.5/user/basics.types.html
  - Supports: numerical data types (section "Numerical data types") and overflow of fixed-size integers (section "Overflow errors").
- NumPy Developers. (n.d.-c). *NumPy 2.5 manual: Copies and views*. https://numpy.org/doc/2.5/user/basics.copies.html
  - Supports: views from basic indexing and copies from advanced indexing (section "Indexing operations").
- NumPy Developers. (n.d.-d). *NumPy 2.5 manual: numpy.sum*. https://numpy.org/doc/2.5/reference/generated/numpy.sum.html
  - Supports: the `axis` and `keepdims` arguments.
- NumPy Developers. (n.d.-e). *NumPy 2.5 manual: Broadcasting*. https://numpy.org/doc/2.5/user/basics.broadcasting.html
  - Supports: the broadcasting rules (section "General broadcasting rules").
- Python Package Index. (n.d.). *numpy 2.5.5*. Retrieved December 22, 2026, from https://pypi.org/project/numpy/2.5.5/
  - Supports: the required Python version, the license, and the files with their sizes and SHA-256 hashes.
- The pip developers. (n.d.). *Secure installs* (pip documentation, version 26.3.1 when retrieved on December 22, 2026). https://pip.pypa.io/en/stable/topics/secure-installs/ (archived: https://web.archive.org/web/20261220112356/https://pip.pypa.io/en/stable/topics/secure-installs/)
  - Supports: hash-checking mode and refusing source distributions.

## Related chapters

- [02-03 Modules and environments](03-modules-and-environments.md)
- [02-04 Algorithms and complexity](04-algorithms-and-complexity.md)
- [02-08 Performance basics](08-performance-basics.md)
- 03-02 Vectors and matrices

[← 02-04 Algorithms and complexity](04-algorithms-and-complexity.md) · [Part 02](README.md) · [02-06 Debugging and testing →](06-debugging-and-testing.md)
