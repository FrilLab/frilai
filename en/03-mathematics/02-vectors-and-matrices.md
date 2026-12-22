# Vectors and matrices

[한국어](../../ko/03-mathematics/02-vectors-and-matrices.md) · **English**

[← 03-01 Notation and functions](01-notation-and-functions.md) · [Part 03](README.md) · [03-03 Matrix decompositions →](03-matrix-decompositions.md)

## Learning objectives

After this chapter you will be able to:

- add vectors and multiply them by a number, and picture both in the plane
- compute a dot product, a norm, a distance and the angle between two vectors
- say the shape of a matrix and pick out one entry, row or column
- multiply a matrix by a vector and by a matrix, after checking that the shapes fit
- describe what a small matrix does to points in the plane

## Prerequisites

- [02-02 Python data structures](../02-programming/02-python-data-structures.md) (lists inside lists)
- [03-01 Notation and functions](01-notation-and-functions.md)

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, central processing unit (CPU) only | About 35 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.10 or later. If you still need Python, follow the [setup in 00-02](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A single number can hold one fact, such as a height. Most things need several facts at once. Describe a flat by its floor area, number of rooms and age, and you have a list of three numbers. That list is a **vector**.

Put many flats under one another and you have a table with one row for each flat and one column for each fact. That table is a **matrix**.

Vectors also have a picture. The pair $(3, 4)$ is an arrow from the origin that goes 3 steps right and 4 steps up. The picture gives words to arithmetic: how long is the arrow, do two arrows point the same way, and what happens to all arrows when a matrix acts on them?

## Key terms

- scalar
- vector
- matrix
- transpose
- dot product
- norm
- matrix multiplication

## Concepts and definitions

### Vectors

> **Definition: vector**
> A vector with $d$ components is an ordered list of $d$ real numbers. The set of all of them is $\mathbb{R}^d$. In this book a vector is a column by default.

$$
\mathbf{x} = \begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_d
\end{bmatrix} \in \mathbb{R}^d
$$

In words: $\mathbf{x}$ is a column of $d$ numbers, and $x_j$ is the $j$-th of them. A single number is called a **scalar**.

The **transpose** sign $\top$ turns a column into a row. To save space we write a column as $(3, 4)^\top$.

> **Simplification:** Mathematicians define vectors more generally, as anything that can be added and scaled according to certain rules (Deisenroth et al., 2020, Sec. 2.4). Lists of real numbers are all this chapter needs.

**Addition** works component by component, and needs two vectors of the same size. **Scalar multiplication** multiplies every component.

$$
\mathbf{a} = (3, 4)^\top, \quad \mathbf{b} = (4, 3)^\top, \quad \mathbf{a} + \mathbf{b} = (7, 7)^\top, \quad 2\mathbf{a} = (6, 8)^\top
$$

In the picture, adding means walking along $\mathbf{a}$ and then along $\mathbf{b}$. Multiplying by 2 doubles the length and keeps the direction. Multiplying by $-1$ reverses the direction.

### Norm: how long is a vector?

> **Definition: Euclidean norm**
> The Euclidean norm of $\mathbf{x} \in \mathbb{R}^d$ is $\lVert \mathbf{x} \rVert_2 = \sqrt{x_1^2 + x_2^2 + \cdots + x_d^2}$. It is the length of the arrow (Deisenroth et al., 2020, Sec. 3.1).

For $\mathbf{a} = (3, 4)^\top$ the norm is $\sqrt{9 + 16} = 5$. This is the theorem of Pythagoras.

A **norm** is any way of measuring length that follows three rules: only the zero vector has length 0; scaling a vector by $c$ scales its length by the absolute value of $c$; and the length of a sum is at most the sum of the lengths (Deisenroth et al., 2020, Sec. 3.1). Another common one is the $L_1$ norm, or Manhattan norm, which adds the absolute values:

$$
\lVert \mathbf{x} \rVert_1 = \sum_{j=1}^{d} \lvert x_j \rvert
$$

For $\mathbf{a}$ it is 7: the walking distance in a city with square blocks. When no subscript is written, $\lVert \mathbf{x} \rVert$ means the Euclidean norm.

The **distance** between two points is the norm of their difference, $\lVert \mathbf{a} - \mathbf{b} \rVert$.

### Dot product: how much do two vectors agree?

> **Definition: dot product**
> The dot product of $\mathbf{a}, \mathbf{b} \in \mathbb{R}^d$ is the number $\mathbf{a}^\top \mathbf{b} = \sum_{j=1}^{d} a_j b_j$ (Deisenroth et al., 2020, Sec. 3.2).

Multiply matching components and add. Two facts connect it to geometry:

- $\mathbf{x}^\top \mathbf{x} = \lVert \mathbf{x} \rVert^2$.
- For vectors other than zero, with angle $\omega$ between them (Deisenroth et al., 2020, Sec. 3.4):

$$
\cos \omega = \frac{\mathbf{a}^\top \mathbf{b}}{\lVert \mathbf{a} \rVert \lVert \mathbf{b} \rVert}
$$

In words: the dot product divided by both lengths is the cosine of the angle. If it is positive, the arrows point in broadly the same direction. If it is negative, broadly opposite. If it is 0, they are at a right angle, and we call them **orthogonal**.

### Matrices

> **Definition: matrix**
> A matrix $\mathbf{A} \in \mathbb{R}^{m \times p}$ is a rectangular table of real numbers with $m$ rows and $p$ columns. Its **shape** is $(m, p)$. The entry in row $i$ and column $j$ is $A_{ij}$ (Deisenroth et al., 2020, Sec. 2.2).

$$
\mathbf{A} = \begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}
$$

This matrix has shape $(3, 2)$ and $A_{32} = 6$: row first, then column.

A vector with $d$ components is a matrix with $d$ rows and 1 column. The **transpose** $\mathbf{A}^\top$ swaps rows and columns:

$$
(\mathbf{A}^\top)_{ij} = A_{ji}, \quad
\mathbf{A}^\top = \begin{bmatrix}
1 & 3 & 5 \\
2 & 4 & 6
\end{bmatrix}
$$

Matrices of the same shape are added entry by entry, and a scalar multiplies every entry.

The **elementwise product** $\mathbf{A} \odot \mathbf{B}$ multiplies matching entries of two matrices of the same shape. It is **not** the matrix product below.

## Mathematical foundations

### Matrix times vector

Let $\mathbf{A}$ have shape $(m, p)$ and $\mathbf{x}$ have $p$ components. Then $\mathbf{A}\mathbf{x}$ has $m$ components:

$$
(\mathbf{A}\mathbf{x})_i = \sum_{j=1}^{p} A_{ij} x_j
$$

In words: component $i$ of the result is the dot product of row $i$ of $\mathbf{A}$ with $\mathbf{x}$.

There is a second reading of the same calculation: $\mathbf{A}\mathbf{x}$ is a mix of the **columns** of $\mathbf{A}$, weighted by the components of $\mathbf{x}$.

$$
\begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}
\begin{bmatrix}
10 \\
1
\end{bmatrix} =
10 \begin{bmatrix}
1 \\
3 \\
5
\end{bmatrix} +
1 \begin{bmatrix}
2 \\
4 \\
6
\end{bmatrix} =
\begin{bmatrix}
12 \\
34 \\
56
\end{bmatrix}
$$

### Matrix times matrix

For $\mathbf{A}$ of shape $(m, p)$ and $\mathbf{B}$ of shape $(p, q)$, the product $\mathbf{C} = \mathbf{A}\mathbf{B}$ has shape $(m, q)$ (Deisenroth et al., 2020, Sec. 2.2.1):

$$
C_{ik} = \sum_{j=1}^{p} A_{ij} B_{jk}
$$

In words: the entry in row $i$ and column $k$ is the dot product of row $i$ of $\mathbf{A}$ with column $k$ of $\mathbf{B}$.

The shape rule is worth saying aloud: $(m, p)$ times $(p, q)$ gives $(m, q)$. The two inner sizes must match, and the outer sizes remain.

Matrix multiplication can be grouped freely, $(\mathbf{A}\mathbf{B})\mathbf{C} = \mathbf{A}(\mathbf{B}\mathbf{C})$, but the order cannot be swapped: in general $\mathbf{A}\mathbf{B} \neq \mathbf{B}\mathbf{A}$. Also $(\mathbf{A}\mathbf{B})^\top = \mathbf{B}^\top \mathbf{A}^\top$. The **identity matrix** $\mathbf{I}$, a square matrix of shape $(d, d)$ with ones on the diagonal and zeros elsewhere, changes nothing: $\mathbf{I}\mathbf{x} = \mathbf{x}$ (Deisenroth et al., 2020, Sec. 2.2).

### Data as a matrix

With $n$ examples of $d$ features each, the data matrix $\mathbf{X}$ has shape $(n, d)$. Each example $\mathbf{x}^{(i)}$ is a column vector, so row $i$ of $\mathbf{X}$ is $(\mathbf{x}^{(i)})^\top$. Then, for a vector of weights $\mathbf{w} \in \mathbb{R}^d$,

$$
\hat{\mathbf{y}} = \mathbf{X}\mathbf{w}
$$

has $n$ components, one for each example: $\hat{y}^{(i)} = (\mathbf{x}^{(i)})^\top \mathbf{w}$. One line of notation scores every example at once. Linear models, in 05-02 Linear regression, start here.

### What a matrix does to the plane

A matrix of shape $(2, 2)$ is a function from $\mathbb{R}^2$ to $\mathbb{R}^2$: it sends the point $\mathbf{x}$ to the point $\mathbf{A}\mathbf{x}$. It is a **linear** function: $\mathbf{A}(\mathbf{x} + \mathbf{y}) = \mathbf{A}\mathbf{x} + \mathbf{A}\mathbf{y}$ and $\mathbf{A}(c\mathbf{x}) = c\mathbf{A}\mathbf{x}$ (Deisenroth et al., 2020, Sec. 2.7).

$$
\mathbf{S} = \begin{bmatrix}
2 & 0 \\
0 & 1
\end{bmatrix}, \quad
\mathbf{R} = \begin{bmatrix}
0 & -1 \\
1 & 0
\end{bmatrix}, \quad
\mathbf{M} = \begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
$$


| Matrix | Effect on $(x_1, x_2)^\top$ | Picture |
|---|---|---|
| $\mathbf{S}$ | $(2x_1, x_2)^\top$ | stretches sideways |
| $\mathbf{R}$ | $(-x_2, x_1)^\top$ | turns 90 degrees anticlockwise |
| $\mathbf{M}$ | $(x_1, -x_2)^\top$ | mirrors across the horizontal axis |

Rotations in general are treated by Deisenroth et al. (2020, Sec. 3.9).

The columns of $\mathbf{A}$ tell you where the two unit arrows $(1, 0)^\top$ and $(0, 1)^\top$ go. Applying $\mathbf{B}$ first and then $\mathbf{A}$ is the single matrix $\mathbf{A}\mathbf{B}$, a composition as in 03-01: the matrix on the right acts first.

## Step by step

**1. Vectors.** Take $\mathbf{a} = (3, 4)^\top$ and $\mathbf{b} = (4, 3)^\top$.

- $\mathbf{a}^\top \mathbf{b} = 3 \times 4 + 4 \times 3 = 24$.
- $\lVert \mathbf{a} \rVert = 5$ and $\lVert \mathbf{b} \rVert = 5$.
- $\cos \omega = 24 / 25 = 0.96$, so the arrows point almost the same way: $\omega$ is about 16 degrees.
- $\mathbf{a} - \mathbf{b} = (-1, 1)^\top$, so the distance is $\sqrt{2} \approx 1.41$.

**2. A matrix product.** Take

$$
\mathbf{A} = \begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}, \quad
\mathbf{B} = \begin{bmatrix}
1 & 0 \\
1 & 1
\end{bmatrix}
$$

Shapes: $(3, 2)$ times $(2, 2)$ gives $(3, 2)$.

| Entry | Row of $\mathbf{A}$ · column of $\mathbf{B}$ | Value |
|---|---|---|
| $C_{11}$ | $1 \times 1 + 2 \times 1$ | 3 |
| $C_{12}$ | $1 \times 0 + 2 \times 1$ | 2 |
| $C_{21}$ | $3 \times 1 + 4 \times 1$ | 7 |
| $C_{22}$ | $3 \times 0 + 4 \times 1$ | 4 |
| $C_{31}$ | $5 \times 1 + 6 \times 1$ | 11 |
| $C_{32}$ | $5 \times 0 + 6 \times 1$ | 6 |

$$
\mathbf{A}\mathbf{B} = \begin{bmatrix}
3 & 2 \\
7 & 4 \\
11 & 6
\end{bmatrix}
$$

The reverse product $\mathbf{B}\mathbf{A}$ does not exist: $(2, 2)$ times $(3, 2)$ has inner sizes 2 and 3.

## Implementation from first principles

Save this as `vectors.py`. A vector is a list, and a matrix is a list of rows.

Formulas count from 1 and Python counts from 0, so the entry $A_{ij}$ is `A[i - 1][j - 1]`. For example, $A_{32} = 6$ is `A[2][1]`.

The expression `zip(u, v)` hands a loop one item from each list at a time. `range(n)` gives the numbers from 0 to `n - 1`. The functions `math.sqrt`, `math.acos` and `math.degrees` take a square root, find an angle from its cosine, and turn radians into degrees.

```python
import math

a = [3.0, 4.0]
b = [4.0, 3.0]


def dot(u, v):
    assert len(u) == len(v)  # sizes must match
    total = 0.0
    for u_j, v_j in zip(u, v):  # zip walks two lists side by side
        total = total + u_j * v_j
    return total


def norm(u):
    return math.sqrt(dot(u, u))


def column(matrix, k):  # k counts from 0
    entries = []
    for row in matrix:
        entries.append(row[k])
    return entries


def matvec(matrix, x):
    result = []
    for row in matrix:
        result.append(dot(row, x))
    return result


def matmul(left, right):
    result = []
    for row in left:
        new_row = []
        for k in range(len(right[0])):  # k = 0, 1, ... one for each column
            new_row.append(dot(row, column(right, k)))
        result.append(new_row)
    return result


difference = []
for a_j, b_j in zip(a, b):
    difference.append(a_j - b_j)
cosine = dot(a, b) / (norm(a) * norm(b))
print("dot", dot(a, b))
print("norms", norm(a), norm(b))
print("cosine", round(cosine, 4))
# math.acos returns radians
print("angle in degrees", round(math.degrees(math.acos(cosine)), 2))
print("distance", round(norm(difference), 4))

A = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
B = [[1.0, 0.0], [1.0, 1.0]]
print("Ax", matvec(A, [10.0, 1.0]))
print("AB", matmul(A, B))

turn = [[0.0, -1.0], [1.0, 0.0]]  # 90 degrees anticlockwise
print("turned", matvec(turn, a))
print("turned twice", matvec(matmul(turn, turn), a))
```

**Expected output**

```text
dot 24.0
norms 5.0 5.0
cosine 0.96
angle in degrees 16.26
distance 1.4142
Ax [12.0, 34.0, 56.0]
AB [[3.0, 2.0], [7.0, 4.0], [11.0, 6.0]]
turned [-4.0, 3.0]
turned twice [-3.0, -4.0]
```

Real projects use a library such as NumPy, which is much faster. It is the subject of 02-05 NumPy arrays. These loops show what the library computes.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "Shapes do not match" | The inner sizes of a product differ | Write both shapes side by side; you may need a transpose or the other order |
| $\mathbf{A}\mathbf{B}$ computed entry by entry | Confusion with $\odot$ | Use rows times columns |
| $A_{ij}$ read as column $i$, row $j$ | Order of indices | Row first, then column |
| $\lVert \mathbf{x} \rVert$ reported as the sum of squares | The square root was forgotten | The sum of squares is $\lVert \mathbf{x} \rVert^2$ |
| A large dot product read as "very similar" | The dot product also grows with length | Compare directions with the cosine |
| Division by zero in the cosine | One vector is all zeros | The angle is not defined for the zero vector |

## Summary

- A vector is an ordered list of numbers, pictured as an arrow. A matrix is a table with shape (rows, columns).
- The norm measures length. The dot product multiplies matching components and adds; with the norms it gives the angle.
- In a matrix product, each entry is a row dotted with a column: $(m, p)$ times $(p, q)$ gives $(m, q)$.
- Order matters: in general $\mathbf{A}\mathbf{B} \neq \mathbf{B}\mathbf{A}$.
- A matrix is also a linear function that moves points. Its columns show where the unit arrows go.
- Data form a matrix of shape $(n, d)$, and $\mathbf{X}\mathbf{w}$ scores every example at once.

## Exercises

1. ★ For $\mathbf{u} = (1, -2, 2)^\top$, find $2\mathbf{u}$, $\lVert \mathbf{u} \rVert_1$ and $\lVert \mathbf{u} \rVert_2$.
2. ★ A matrix $\mathbf{A}$ has shape $(4, 3)$ and $\mathbf{B}$ has shape $(3, 5)$. What is the shape of $\mathbf{A}\mathbf{B}$? Of $\mathbf{B}^\top \mathbf{A}^\top$? Does $\mathbf{B}\mathbf{A}$ exist?
3. ★★ Are $(2, 1)^\top$ and $(-1, 2)^\top$ orthogonal? Compute the distance between them.
4. ★★ Compute $\mathbf{P}\mathbf{Q}$ and $\mathbf{Q}\mathbf{P}$ for the matrices below. What do you notice?

$$
\mathbf{P} = \begin{bmatrix}
1 & 1 \\
0 & 1
\end{bmatrix}, \quad
\mathbf{Q} = \begin{bmatrix}
1 & 0 \\
1 & 1
\end{bmatrix}
$$

5. ★★ Three examples with two features are $(1, 2)^\top$, $(0, 1)^\top$ and $(3, 0)^\top$. Write $\mathbf{X}$ and compute $\mathbf{X}\mathbf{w}$ for $\mathbf{w} = (2, -1)^\top$. What is the entry $X_{31}$, and how do you write it in Python if `X` is a list of rows?
6. ★★★ Find the matrix that first mirrors a point across the horizontal axis and then turns it 90 degrees anticlockwise. What does it do to $(3, 4)^\top$? Check your answer by changing `vectors.py`.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

$2\mathbf{u} = (2, -4, 4)^\top$. The $L_1$ norm is $1 + 2 + 2 = 5$. The Euclidean norm is $\sqrt{1 + 4 + 4} = 3$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$\mathbf{A}\mathbf{B}$ has shape $(4, 5)$. $\mathbf{B}^\top \mathbf{A}^\top$ has shape $(5, 4)$; it is the transpose of $\mathbf{A}\mathbf{B}$. $\mathbf{B}\mathbf{A}$ does not exist, because the inner sizes are 5 and 4.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The dot product is $2 \times (-1) + 1 \times 2 = 0$, so they are orthogonal. The difference is $(3, -1)^\top$, so the distance is $\sqrt{10} \approx 3.16$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

$\mathbf{P}\mathbf{Q}$ has rows $(2, 1)$ and $(1, 1)$. $\mathbf{Q}\mathbf{P}$ has rows $(1, 1)$ and $(1, 2)$. They differ: the order of matrix multiplication matters.

</details>

<details markdown="1">
<summary>Solution 5</summary>

$\mathbf{X}$ has shape $(3, 2)$, with one example in each row: $(1, 2)$, $(0, 1)$ and $(3, 0)$. Each component of $\mathbf{X}\mathbf{w}$ is one row dotted with $\mathbf{w}$, so $\mathbf{X}\mathbf{w} = (0, -1, 6)^\top$. The entry $X_{31}$ is in row 3 and column 1, so it is 3; in Python it is `X[2][0]`.

</details>

<details markdown="1">
<summary>Solution 6</summary>

The mirror acts first, so it stands on the right. With the names used above, the matrix is $\mathbf{R}\mathbf{M}$. Its rows are $(0, 1)$ and $(1, 0)$. It swaps the two components, so $(3, 4)^\top$ becomes $(4, 3)^\top$. In the program:

<!-- ci: continues -->
```python
mirror = [[1.0, 0.0], [0.0, -1.0]]
print(matvec(matmul(turn, mirror), a))
```

**Expected output**

```text
[4.0, 3.0]
```

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: matrices, matrix addition and multiplication, the identity matrix and the transpose (Sec. 2.2, Definition 2.1, Eq. 2.13); general vector spaces (Sec. 2.4); linear mappings and their matrices (Sec. 2.7); norms (Sec. 3.1); the dot product (Sec. 3.2); distances (Sec. 3.3); angles and orthogonality (Sec. 3.4); rotations (Sec. 3.9). Free PDF, draft of 2024-01-15.

## Related chapters

- [03-01 Notation and functions](01-notation-and-functions.md)
- 02-05 NumPy arrays
- [03-03 Matrix decompositions](03-matrix-decompositions.md)
- [03-04 Tensors](04-tensors.md)
- 05-02 Linear regression

[← 03-01 Notation and functions](01-notation-and-functions.md) · [Part 03](README.md) · [03-03 Matrix decompositions →](03-matrix-decompositions.md)
