# Tensors

[한국어](../../ko/03-mathematics/04-tensors.md) · **English**

[← 03-03 Matrix decompositions](03-matrix-decompositions.md) · [Part 03](README.md) · [03-05 Derivatives and gradients →](05-derivatives-and-gradients.md)

## Learning objectives

After this chapter you will be able to:

- say the order and shape of an array and count its entries
- pick out entries and slices, and sum along a chosen axis (one direction of the array)
- compute a contraction of two arrays over a shared index
- read and write einsum notation for common operations
- say how reshaping differs from transposing

## Prerequisites

- [03-02 Vectors and matrices](02-vectors-and-matrices.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 30 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A grey picture is a table of brightness values: a matrix with a height and a width. A colour picture has three such tables, for red, green and blue. A batch of 32 colour pictures has one more direction: which picture.

We need a name for tables with any number of directions. In machine learning that name is **tensor**. A single number, a list, a table, a stack of tables and so on are all tensors. Most of the work of a neural network is arithmetic on them, and the most common mistake is mixing up which direction is which.

## Key terms

- tensor
- order
- axis
- contraction
- Einstein summation notation (einsum)

## Concepts and definitions

> **Definition: tensor**
> A **tensor** is an array of numbers arranged along $N$ directions, called **axes**. The number $N$ is its **order** (Kolda and Bader, 2009, Sec. 2). Its **shape** lists the number of entries along each axis (Harris et al., 2020).

| Order | Name | Example shape | Number of entries |
|---|---|---|---|
| 0 | scalar | $()$ | 1 |
| 1 | vector | $(3)$ | 3 |
| 2 | matrix | $(2, 3)$ | 6 |
| 3 | stack of matrices | $(2, 2, 3)$ | 12 |
| 4 | batch of colour pictures | $(32, 3, 28, 28)$ | 75264 |

The number of entries is the product of the sizes in the shape. Following the notation of 03-01, a tensor of higher order is written with a bold uppercase letter and a stated shape, such as $\mathbf{X}$ with shape $(n, c, h, w)$: examples, colour channels, height and width.

An entry has one index for each axis: $X_{ijk}$ for order 3.

> **Simplification:** In mathematics and physics a tensor is more than an array: it has rules for how its numbers change when the coordinates change. Kolda and Bader (2009, Sec. 1) point out this difference. This book means the array.

Other words to watch: the order is sometimes called the number of dimensions, or informally the "rank". In this book **rank** keeps the meaning of 03-03, and "dimension" of an axis means its size.

### Slices and reductions

Fixing some indices and letting the others run gives a **slice**. In a matrix, fixing the first index gives a row. In $\mathbf{X}$ of shape $(n, c, h, w)$, fixing the first index gives one picture of shape $(c, h, w)$.

Summing **along an axis** makes that axis disappear. For $\mathbf{T}$ of shape $(2, 2, 3)$, summing along the first axis leaves shape $(2, 3)$:

$$
M_{jk} = \sum_{i=1}^{2} T_{ijk}
$$

In words: for each position $(j, k)$, add the two numbers found there. An average along an axis is this sum divided by the size of the axis.

## Mathematical foundations

### Contraction

A **contraction** multiplies entries of two tensors that share an index, and sums over that index. For $\mathbf{A}$ of shape $(m, q, p)$ and $\mathbf{B}$ of shape $(p, s)$:

$$
C_{ijl} = \sum_{k=1}^{p} A_{ijk} B_{kl}
$$

In words: the shared index $k$ is used up, and the other indices remain. $\mathbf{C}$ has shape $(m, q, s)$. The two sizes of the shared index must be equal.

You already know two contractions. The dot product $\sum_{j} a_j b_j$ uses up the only index and leaves a scalar. Matrix multiplication $C_{ik} = \sum_{j} A_{ij} B_{jk}$ uses up $j$. Kolda and Bader (2009, Sec. 2.5) describe the product of a tensor with a matrix along any one axis.

The number of multiplications is the product of the sizes of all the indices that appear, each counted once: $m \times q \times s \times p$ in the formula above.

### Einsum notation

Writing many $\sum$ signs gets long. The Einstein summation convention leaves them out and sums over repeated indices. Array libraries turn this idea into a short string, known as **einsum** after Einstein summation. NumPy's `einsum` uses it (NumPy Developers, 2025).

```text
ik , kj -> ij
│    │     └── indices of the result
│    └──────── indices of the second input
└───────────── indices of the first input
```

The rules, for the form with an arrow:

- each axis of each input gets one letter, and equal letters must have equal sizes
- a letter that appears after the arrow is kept
- a letter that does not appear after the arrow is summed over

| String | Meaning | In symbols |
|---|---|---|
| `i,i->` | dot product | $\sum_i a_i b_i$ |
| `ij,j->i` | matrix times vector | $\sum_j A_{ij} x_j$ |
| `ik,kj->ij` | matrix times matrix | $\sum_k A_{ik} B_{kj}$ |
| `ij->ji` | transpose | $A_{ij}$ read as entry $(j, i)$ |
| `ij->j` | sum along the first axis | $\sum_i A_{ij}$ |
| `ij,ij->ij` | elementwise product | $A_{ij} B_{ij}$ |
| `i,j->ij` | outer product | $a_i b_j$ |
| `ii->` | trace, the sum of the diagonal | $\sum_i A_{ii}$ |

Letters are only names. Here they are chosen for reading ease and have no fixed meaning.

### Reshaping and flat storage

A computer stores the entries in one long row. A common order, called row-major or C order, lets the **last** index change fastest; libraries may also use other orders (Harris et al., 2020). For shape $(I, J, K)$ and indices counted from 0, the position of $(i, j, k)$ is

$$
(iJ + j)K + k
$$

**Reshaping** keeps this long row and cuts it into a different shape. **Transposing** reorders the axes, so the long row changes order. Both can turn a $(2, 3)$ matrix into a $(3, 2)$ matrix, with different results:

| Operation on the matrix with rows $(1, 2, 3)$ and $(4, 5, 6)$ | Rows of the result |
|---|---|
| reshape to $(3, 2)$ | $(1, 2)$, $(3, 4)$, $(5, 6)$ |
| transpose | $(1, 4)$, $(2, 5)$, $(3, 6)$ |

## Step by step

Let $\mathbf{T}$ have shape $(2, 2, 3)$, made of two matrices:

$$
T_{1} = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}, \quad
T_{2} = \begin{bmatrix}
7 & 8 & 9 \\
10 & 11 & 12
\end{bmatrix}
$$

Here $T_1$ is the slice with first index 1.

**1. One entry.** $T_{213}$ is in the second matrix, first row, third column: 9. In Python it is `T[1][0][2]`.

**2. Sum along the first axis.** Add the two matrices: the rows of the result are $(8, 10, 12)$ and $(14, 16, 18)$.

**3. Sum along the last axis.** Add within each row: the result has rows $(6, 15)$ and $(24, 33)$.

**4. Contraction with a vector.** Take $\mathbf{w} = (1, 1, 2)^\top$ and compute $C_{ij} = \sum_{k} T_{ijk} w_k$. The first row gives $1 + 2 + 2 \times 3 = 9$. All four rows give the matrix with rows $(9, 21)$ and $(33, 45)$. In einsum notation this is `ijk,k->ij`.

**5. Position in flat storage.** For `T[1][0][2]`: $(1 \times 2 + 0) \times 3 + 2 = 8$. In the flat list $1, 2, \ldots, 12$, position 8, counted from 0, holds 9.

## Implementation from first principles

Save this as `tensors.py`. A tensor is a nested list, and a scalar is a plain number. The function `einsum` follows the three rules literally: for every position of the result, it loops over all values of the summed letters. `itertools.product` produces every combination of the given ranges.

```python
import itertools


def shape(t):
    if isinstance(t, list):
        return (len(t),) + shape(t[0])
    return ()  # a number has no axes


def flat_entry(index):
    return flat[index[0] * 2 + index[1]]  # rows of length 2


def get(t, index):
    for i in index:
        t = t[i]
    return t


def build(sizes, value_at, index=()):
    if len(index) == len(sizes):
        return value_at(index)
    return [build(sizes, value_at, index + (i,))
            for i in range(sizes[len(index)])]


def einsum(spec, *tensors):
    inputs, output = spec.split("->")
    terms = inputs.split(",")
    sizes = {}  # letter -> size of its axis
    for letters, t in zip(terms, tensors):
        assert len(letters) == len(shape(t))  # one letter for each axis
        for letter, size in zip(letters, shape(t)):
            if sizes.setdefault(letter, size) != size:
                raise ValueError("size mismatch for " + letter)
    summed = [letter for letter in sizes if letter not in output]

    def entry(out_index):
        values = dict(zip(output, out_index))
        total = 0
        ranges = [range(sizes[letter]) for letter in summed]
        for inner in itertools.product(*ranges):
            values.update(zip(summed, inner))
            term = 1
            for letters, t in zip(terms, tensors):
                term = term * get(t, [values[letter] for letter in letters])
            total = total + term
        return total

    return build([sizes[letter] for letter in output], entry)


T = [[[1, 2, 3], [4, 5, 6]],
     [[7, 8, 9], [10, 11, 12]]]
w = [1, 1, 2]

print("shape", shape(T))
print("T[1][0][2]", T[1][0][2])
print("sum along first axis", einsum("ijk->jk", T))
print("sum along last axis", einsum("ijk->ij", T))
print("sum of everything", einsum("ijk->", T))
print("contraction with w", einsum("ijk,k->ij", T, w))

A = [[1, 2, 3], [4, 5, 6]]
B = [[1, 0], [0, 1], [1, 1]]
print("matrix product", einsum("ik,kj->ij", A, B))
print("transpose", einsum("ij->ji", A))
print("outer product", einsum("i,j->ij", [1, 2], [3, 4, 5]))
print("trace", einsum("ii->", [[1, 2], [3, 4]]))

# the same numbers in one long row, then cut into another shape
flat = [value for row in A for value in row]
print("flat", flat)
print("reshaped to (3, 2)", build((3, 2), flat_entry))

position = (1 * 2 + 0) * 3 + 2
flat_T = [value for matrix in T for row in matrix for value in row]
print("position", position, "value", flat_T[position])

try:
    einsum("ik,kj->ij", A, A)
except ValueError as error:
    print("error:", error)
```

**Expected output**

```text
shape (2, 2, 3)
T[1][0][2] 9
sum along first axis [[8, 10, 12], [14, 16, 18]]
sum along last axis [[6, 15], [24, 33]]
sum of everything 78
contraction with w [[9, 21], [33, 45]]
matrix product [[4, 5], [10, 11]]
transpose [[1, 4], [2, 5], [3, 6]]
outer product [[3, 4, 5], [6, 8, 10]]
trace 5
flat [1, 2, 3, 4, 5, 6]
reshaped to (3, 2) [[1, 2], [3, 4], [5, 6]]
position 8 value 9
error: size mismatch for k
```

Some Python in this program goes beyond [02-02 Python data structures](../02-programming/02-python-data-structures.md).

| Code | Meaning |
|---|---|
| `shape` and `build` call themselves | Each call handles one axis and leaves the rest to the next call |
| `*tensors` | The function accepts any number of inputs and receives them as one tuple |
| `(len(t),) + shape(t[0])` | Join two tuples |
| `def entry(out_index):` inside `einsum` | A function defined inside another one can use its variables |
| `build(sizes, entry)` | A function can be passed to another function, which then calls it |
| `dict(zip(output, out_index))` | A table from each output letter to its index |
| `itertools.product(*ranges)` | `*` passes the items of a list as separate arguments |
| `sizes.setdefault(letter, size)` | Return the stored size of the letter, storing `size` first if there is none |
| `raise ValueError(...)` | Stop with an error message |
| `try:` and `except ValueError as error:` | If the indented lines raise this error, run the lines under `except` instead of stopping |

This function is for learning. Libraries compute the same results far faster; 02-05 NumPy arrays introduces one of them.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| A result has the wrong shape | The wrong axis was summed | Write the shape before and after; the summed axis disappears |
| Picture rows and columns are scrambled | Reshape was used where a transpose was needed | Transpose changes the order of axes; reshape only cuts the flat row |
| "Size mismatch" in einsum | One letter was given to two axes of different sizes | Use different letters for unrelated axes |
| An einsum result is summed when it should not be | A letter is missing after the arrow | Keep every letter you want to keep after the arrow |
| Order confused with rank | Both get called "rank" in places | Order counts axes; rank in 03-03 counts independent columns |
| Data of shape $(n, c, h, w)$ read as $(n, h, w, c)$ | Different tools order the axes differently | State the meaning of each axis next to the shape |

## Summary

- A tensor, in this book, is an array with any number of axes. The order counts the axes and the shape lists their sizes.
- Summing along an axis removes that axis.
- A contraction multiplies along a shared index and sums it away. Dot and matrix products are examples.
- In einsum notation, letters after the arrow are kept and all others are summed.
- Reshaping keeps the flat order of the entries; transposing changes it.

## Exercises

1. ★ $\mathbf{X}$ has shape $(4, 3, 32, 32)$. What is its order, how many entries does it have, and what is the shape of one example?
2. ★ Which operation is `ij,ij->i` on two matrices of the same shape?
3. ★★ $\mathbf{A}$ has shape $(2, 3, 4)$ and $\mathbf{B}$ has shape $(4, 5)$. Give the shape of `ijk,kl->ijl` and the number of multiplications.
4. ★★ Write einsum strings for the sum of each row of a matrix, the sum of squares of all entries of a matrix, and $\mathbf{x}^\top \mathbf{A} \mathbf{x}$.
5. ★★ $\mathbf{X}$ has shape $(n, c, h, w)$. You want the average brightness of each channel of each picture. Which shape does the result have, and which einsum string computes the needed sums?
6. ★★★ For shape $(n, c, h, w)$ and indices counted from 0, give the flat position of $(i, j, k, l)$. Then, in `tensors.py`, check that reshaping `A` to $(3, 2)$ and transposing `A` give different results.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The order is 4. The number of entries is $4 \times 3 \times 32 \times 32 = 12288$. One example has shape $(3, 32, 32)$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

It takes the dot product of each row of the first matrix with the same row of the second: $\sum_j A_{ij} B_{ij}$. The result is a vector.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The shape is $(2, 3, 5)$. The indices have sizes 2, 3, 4 and 5, so there are $2 \times 3 \times 4 \times 5 = 120$ multiplications.

</details>

<details markdown="1">
<summary>Solution 4</summary>

`ij->i` for the row sums, `ij,ij->` for the sum of squares, and `i,ij,j->` for $\mathbf{x}^\top \mathbf{A} \mathbf{x}$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The result has shape $(n, c)$. The string `nchw->nc` sums over height and width; dividing each entry by $h \times w$ gives the average.

</details>

<details markdown="1">
<summary>Solution 6</summary>

The position is $((ic + j)h + k)w + l$. Add these lines to the end of `tensors.py`:

<!-- ci: continues -->
```python
reshaped = build((3, 2), flat_entry)
transposed = einsum("ij->ji", A)
print(reshaped)
print(transposed)
print(reshaped == transposed)
```

**Expected output**

```text
[[1, 2], [3, 4], [5, 6]]
[[1, 4], [2, 5], [3, 6]]
False
```

</details>

## References

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://arxiv.org/abs/2006.10256
  - Supports: shape and axes of an array, and row-major or column-major storage order (section "NumPy arrays").
- Kolda, T. G., and Bader, B. W. (2009). Tensor decompositions and applications. *SIAM Review*, 51(3), 455–500. https://doi.org/10.1137/07070111X · https://www.kolda.net/publication/TensorReview.pdf
  - Supports: a tensor as a multidimensional array and its difference from tensors in physics (Sec. 1); order (Sec. 2); multiplication of a tensor by a matrix along one axis (Sec. 2.5).
- NumPy Developers. (2025). *numpy.einsum* (NumPy 2.4 manual). https://numpy.org/doc/2.4/reference/generated/numpy.einsum.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261102183234/https://numpy.org/doc/2.4/reference/generated/numpy.einsum.html))
  - Supports: subscript strings with an explicit output, and which labels are summed.

## Related chapters

- [03-02 Vectors and matrices](02-vectors-and-matrices.md)
- [03-03 Matrix decompositions](03-matrix-decompositions.md)
- 02-05 NumPy arrays

[← 03-03 Matrix decompositions](03-matrix-decompositions.md) · [Part 03](README.md) · [03-05 Derivatives and gradients →](05-derivatives-and-gradients.md)
