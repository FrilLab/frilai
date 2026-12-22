# Matrix decompositions

[한국어](../../ko/03-mathematics/03-matrix-decompositions.md) · **English**

[← 03-02 Vectors and matrices](02-vectors-and-matrices.md) · [Part 03](README.md) · [03-04 Tensors →](04-tensors.md)

## Learning objectives

After this chapter you will be able to:

- find the rank of a small matrix and say what the number means
- project a vector onto a line and check that what is left over is at a right angle to it
- solve a small least squares problem
- find the eigenvalues and eigenvectors of a matrix with two rows and two columns
- read a singular value decomposition and build a simpler approximation of a matrix from it

## Prerequisites

- [03-02 Vectors and matrices](02-vectors-and-matrices.md)

You need the formula for the roots of a quadratic equation, $\lambda^2 + p\lambda + q = 0$. To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.12 to 3.14. If you still need Python, follow the [installation steps in 00-02](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

The number 12 is easier to understand once you write it as $2 \times 2 \times 3$. A matrix can also be written as a product of simpler matrices. This is a **matrix decomposition**, and it shows what the matrix does.

Three questions lead through the chapter.

- How much independent information is in a table of numbers? If one column is just twice another, it adds nothing. The **rank** counts the columns that do add something.
- If no exact answer exists, what is the closest one? A **projection** finds the closest point, and **least squares** uses it to fit a line through points that are not on one line.
- Are there directions in which a matrix does nothing but stretch? These are **eigenvectors**. The **singular value decomposition** finds such stretching directions for every matrix.

## Key terms

- linear combination
- linear independence
- rank
- projection
- residual
- least squares
- eigenvalue and eigenvector
- orthogonal matrix
- singular value decomposition (SVD) and singular value

## Concepts and definitions

### Linear combinations and independence

A **linear combination** of vectors multiplies each one by a number and adds the results, such as $3\mathbf{u} - 2\mathbf{v}$. In 03-02 you saw that $\mathbf{A}\mathbf{x}$ is a linear combination of the columns of $\mathbf{A}$. The set of all vectors that $\mathbf{A}\mathbf{x}$ can reach is called the **column space** of $\mathbf{A}$.

> **Definition: linear independence**
> Vectors are **linearly independent** if the only linear combination that gives the zero vector is the one with all numbers equal to 0. Otherwise they are **linearly dependent** (Deisenroth et al., 2020, Sec. 2.5).

The vectors $(1, 2)^\top$ and $(2, 4)^\top$ are dependent, because $2 \times (1, 2)^\top - (2, 4)^\top = (0, 0)^\top$. One of them is a copy of the other, only longer. The vectors $(1, 0)^\top$ and $(1, 1)^\top$ are independent.

### Rank

> **Definition: rank**
> The **rank** of a matrix is the largest number of its columns that are linearly independent. It always equals the largest number of independent rows (Deisenroth et al., 2020, Sec. 2.6.2).

The rank of an $m \times p$ matrix is at most the smaller of $m$ and $p$. When it reaches that limit, the matrix has **full rank**.

$$
\mathbf{D} = \begin{bmatrix}
1 & 2 \\
2 & 4
\end{bmatrix}
$$

$\mathbf{D}$ has rank 1. Every output $\mathbf{D}\mathbf{x}$ is a multiple of $(1, 2)^\top$, so $\mathbf{D}$ squashes the whole plane onto one line. Information is lost, and no matrix can undo it.

### Projection: the closest point

Picture flat ground with the sun straight overhead. The shadow of the tip of a stick is the point of the ground closest to that tip. A projection does the same with vectors.

Take a line through the origin in the direction of a vector $\mathbf{b}$ other than zero. The **orthogonal projection** of $\mathbf{x}$ onto this line is the point of the line closest to $\mathbf{x}$ (Deisenroth et al., 2020, Sec. 3.8.1):

$$
\pi(\mathbf{x}) = \frac{\mathbf{b}^\top \mathbf{x}}{\mathbf{b}^\top \mathbf{b}} \mathbf{b}
$$

In words: the fraction is a single number that says how far to walk along $\mathbf{b}$. (Here $\pi$ is the name of a function, not the number 3.14.)

The difference $\mathbf{r} = \mathbf{x} - \pi(\mathbf{x})$ is called the **residual**: what the line cannot explain. It is orthogonal to $\mathbf{b}$, that is, $\mathbf{b}^\top \mathbf{r} = 0$. Projecting a second time changes nothing, because the point is already on the line.

## Mathematical foundations

### Least squares

Suppose $\mathbf{X}$ has shape $(n, d)$ and we want weights $\mathbf{w} \in \mathbb{R}^d$ with $\mathbf{X}\mathbf{w}$ equal to the labels $\mathbf{y} \in \mathbb{R}^n$. With more examples than weights there is usually no exact solution: $\mathbf{y}$ is not in the column space of $\mathbf{X}$. So we ask for the closest point instead, and choose $\mathbf{w}$ to make this as small as possible:

$$
\lVert \mathbf{y} - \mathbf{X}\mathbf{w} \rVert^2 = \sum_{i=1}^{n} \left( y^{(i)} - (\mathbf{x}^{(i)})^\top \mathbf{w} \right)^2
$$

In words: add up the squared misses. Dividing by $n$ gives the mean squared error, and the same $\mathbf{w}$ minimizes both.

The closest point of the column space is the projection of $\mathbf{y}$ onto it. So the residual $\mathbf{y} - \mathbf{X}\mathbf{w}$ must be orthogonal to every column of $\mathbf{X}$, which in one line is $\mathbf{X}^\top (\mathbf{y} - \mathbf{X}\mathbf{w}) = \mathbf{0}$. Rearranged, these are the **normal equations** (Deisenroth et al., 2020, Sec. 3.8.2):

$$
\mathbf{X}^\top \mathbf{X} \mathbf{w} = \mathbf{X}^\top \mathbf{y}
$$

If the columns of $\mathbf{X}$ are independent, there is exactly one solution $\mathbf{w}$.

> **Simplification:** Solving the normal equations is a clear method for small examples. With many nearly dependent columns it loses accuracy in floating-point arithmetic, and numerical libraries use other methods. Accuracy is the subject of 03-10 Numerical stability.

### Eigenvalues and eigenvectors

Most vectors change direction when a matrix acts on them. Some do not.

> **Definition: eigenvalue and eigenvector**
> Let $\mathbf{A}$ be a square matrix. If a vector $\mathbf{v} \neq \mathbf{0}$ and a number $\lambda$ ("lambda") satisfy $\mathbf{A}\mathbf{v} = \lambda \mathbf{v}$, then $\mathbf{v}$ is an **eigenvector** of $\mathbf{A}$ and $\lambda$ is its **eigenvalue** (Deisenroth et al., 2020, Sec. 4.2).

In words: on an eigenvector the whole matrix acts like the single number $\lambda$. If $\mathbf{v}$ is an eigenvector, so is $2\mathbf{v}$ or $-\mathbf{v}$. Only the direction matters, and programs may report either sign.

**How to find them for two rows and two columns.** Write $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ as $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$. A solution other than zero exists exactly when the columns of $\mathbf{A} - \lambda\mathbf{I}$ are dependent. For a matrix with rows $(a, b)$ and $(c, d)$, that happens exactly when $ad - bc = 0$. The number $ad - bc$ is the **determinant**. Applied to $\mathbf{A} - \lambda\mathbf{I}$ this gives

$$
(a - \lambda)(d - \lambda) - bc = 0
$$

which is a quadratic equation for $\lambda$.

### Symmetric matrices and the eigendecomposition

A matrix is **symmetric** if $\mathbf{S}^\top = \mathbf{S}$. A square matrix $\mathbf{Q}$ is **orthogonal** if its columns have length 1 and are orthogonal to each other, so that $\mathbf{Q}^\top \mathbf{Q} = \mathbf{I}$. It turns and mirrors, but never changes lengths.

A symmetric matrix always has real eigenvalues and can be written as

$$
\mathbf{S} = \mathbf{Q} \mathbf{\Lambda} \mathbf{Q}^\top
$$

where the columns of $\mathbf{Q}$ are eigenvectors of length 1 and $\mathbf{\Lambda}$ is a diagonal matrix of eigenvalues (the spectral theorem, Deisenroth et al., 2020, Sec. 4.2). This is the **eigendecomposition**. Read from right to left, it says: turn so that the eigenvectors lie on the axes, stretch each axis by its eigenvalue, and turn back.

Matrices that are not symmetric can behave worse. The quarter turn $\mathbf{R}$ of 03-02 has no real eigenvector, since it changes every direction. Some other square matrices have too few independent eigenvectors to be decomposed at all (Deisenroth et al., 2020, Sec. 4.4).

### Singular value decomposition

The **singular value decomposition** works for every matrix, square or not (Deisenroth et al., 2020, Sec. 4.5). A matrix $\mathbf{A}$ of shape $(m, p)$ can be written as

$$
\mathbf{A} = \mathbf{U} \mathbf{\Sigma} \mathbf{V}^\top
$$

- $\mathbf{V}$, of shape $(p, p)$, is orthogonal. Its columns $\mathbf{v}_i$ are directions in the input.
- $\mathbf{\Sigma}$, of shape $(m, p)$, is zero except on its diagonal. The diagonal entries $\sigma_i \geq 0$ ("sigma") are the **singular values**, ordered from large to small.
- $\mathbf{U}$, of shape $(m, m)$, is orthogonal. Its columns $\mathbf{u}_i$ are directions in the output.

In words: turn, stretch along the axes, turn again. In symbols, $\mathbf{A}\mathbf{v}_i = \sigma_i \mathbf{u}_i$.

The link to eigenvalues: $\mathbf{A}^\top \mathbf{A}$ is symmetric, its eigenvectors are the $\mathbf{v}_i$, and its eigenvalues are the $\sigma_i^2$. The number of singular values that are not zero is the rank.

The decomposition can also be read as a sum of simple matrices. With $r$ the rank,

$$
\mathbf{A} = \sum_{i=1}^{r} \sigma_i \mathbf{u}_i \mathbf{v}_i^\top
$$

Each $\mathbf{u}_i \mathbf{v}_i^\top$ is a column times a row, a matrix of rank 1. Keeping only the first $k$ terms gives the closest matrix of rank at most $k$, in the sense of the next paragraph (the Eckart–Young theorem, Deisenroth et al., 2020, Sec. 4.6).

The error, measured as the largest stretch of the difference, is $\sigma_{k+1}$. Small singular values therefore mark parts that can be dropped. This is the idea behind compressing data and behind low-rank methods for large models.

## Step by step

**1. Eigenvectors of a symmetric matrix.**

$$
\mathbf{S} = \begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix}
$$

The equation is $(2 - \lambda)^2 - 1 = 0$, so $2 - \lambda = \pm 1$ and $\lambda = 3$ or $\lambda = 1$. For $\lambda = 3$, $(\mathbf{S} - 3\mathbf{I})\mathbf{v} = \mathbf{0}$ says $-v_1 + v_2 = 0$, so $\mathbf{v} = (1, 1)^\top$. For $\lambda = 1$ it says $v_1 + v_2 = 0$, so $\mathbf{v} = (1, -1)^\top$. The two are orthogonal.

**2. A singular value decomposition.**

$$
\mathbf{A} = \begin{bmatrix}
3 & 0 \\
4 & 5
\end{bmatrix}, \quad
\mathbf{A}^\top \mathbf{A} = \begin{bmatrix}
25 & 20 \\
20 & 25
\end{bmatrix}
$$

The eigenvalues of $\mathbf{A}^\top \mathbf{A}$ are 45 and 5, with eigenvectors along $(1, 1)^\top$ and $(1, -1)^\top$. So $\sigma_1 = \sqrt{45} \approx 6.71$ and $\sigma_2 = \sqrt{5} \approx 2.24$. Dividing each eigenvector by its length $\sqrt{2}$ gives $\mathbf{v}_i$, and $\mathbf{u}_i = \mathbf{A}\mathbf{v}_i / \sigma_i$ gives directions along $(1, 3)^\top$ and $(3, -1)^\top$.

The first term $\sigma_1 \mathbf{u}_1 \mathbf{v}_1^\top$ is

$$
\mathbf{A}_1 = \begin{bmatrix}
1.5 & 1.5 \\
4.5 & 4.5
\end{bmatrix}
$$

It has rank 1 and is the closest such matrix to $\mathbf{A}$.

**3. Least squares.** Fit $\hat{y} = w_1 + w_2 x$ to the points $(1, 1)$, $(2, 2)$ and $(3, 2)$, which are not on one line. The column of ones carries the constant $w_1$.

$$
\mathbf{X} = \begin{bmatrix}
1 & 1 \\
1 & 2 \\
1 & 3
\end{bmatrix}, \quad
\mathbf{y} = \begin{bmatrix}
1 \\
2 \\
2
\end{bmatrix}
$$

The normal equations are $3 w_1 + 6 w_2 = 5$ and $6 w_1 + 14 w_2 = 11$. Their solution is $w_1 = 2/3$ and $w_2 = 1/2$. The residual is $(-1/6, 1/3, -1/6)^\top$. Its entries add to 0, so it is orthogonal to the column of ones.

## Implementation from first principles

Save this as `decompose.py`. As in 03-02, a matrix is a list of rows. The rank is found by **elimination**: subtracting a multiple of one row from another, which does not change the rank (Deisenroth et al., 2020, Sec. 2.6.2), until the independent rows are easy to count.

```python
import math


def dot(u, v):
    return sum(u_j * v_j for u_j, v_j in zip(u, v))


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def matvec(matrix, x):
    return [dot(row, x) for row in matrix]


def matmul(left, right):
    columns = transpose(right)
    return [[dot(row, column) for column in columns] for row in left]


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]  # + 0.0 turns -0.0 into 0.0


def rank(matrix, tolerance=1e-10):
    rows = [row[:] for row in matrix]  # work on a copy
    found = 0
    for k in range(len(rows[0])):
        if found == len(rows):
            break
        best = found  # the remaining row with the largest number in column k
        for i in range(found + 1, len(rows)):
            if abs(rows[i][k]) > abs(rows[best][k]):
                best = i
        if abs(rows[best][k]) <= tolerance:
            continue  # nothing new in this column
        rows[found], rows[best] = rows[best], rows[found]
        for i in range(found + 1, len(rows)):
            factor = rows[i][k] / rows[found][k]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[found])]
        found = found + 1
    return found


def project(x, b):
    step = dot(b, x) / dot(b, b)
    return [step * b_j for b_j in b]


def solve_2x2(matrix, right_side):
    (a, b), (c, d) = matrix
    determinant = a * d - b * c
    assert abs(determinant) > 1e-10  # the columns must be independent
    return [(d * right_side[0] - b * right_side[1]) / determinant,
            (a * right_side[1] - c * right_side[0]) / determinant]


def symmetric_eigen(matrix):
    (a, b), (c, d) = matrix
    assert b == c and b != 0  # this short version needs both
    middle = (a + d) / 2
    radius = math.hypot((a - d) / 2, b)
    values = [middle + radius, middle - radius]  # roots of the quadratic
    vectors = []
    for value in values:
        v = [b, value - a]
        length = math.sqrt(dot(v, v))
        vectors.append([v[0] / length, v[1] / length])
    return values, vectors


print("rank", rank([[1.0, 2.0], [2.0, 4.0]]))
print("rank", rank([[1.0, 0.0, 1.0], [0.0, 1.0, 1.0], [1.0, 1.0, 2.0]]))

# projection onto a line
x = [3.0, 1.0]
b = [2.0, 2.0]
shadow = project(x, b)
residual = [x[0] - shadow[0], x[1] - shadow[1]]
print("projection", rounded(shadow), "residual", rounded(residual))
print("b dot residual", round(dot(b, residual), 4) + 0.0)

# least squares through three points
X = [[1.0, 1.0], [1.0, 2.0], [1.0, 3.0]]
y = [1.0, 2.0, 2.0]
XtX = matmul(transpose(X), X)
Xty = matvec(transpose(X), y)
w = solve_2x2(XtX, Xty)
r = [target - guess for target, guess in zip(y, matvec(X, w))]
print("weights", rounded(w))
print("residual", rounded(r))
print("X transposed times residual", rounded(matvec(transpose(X), r)))

# eigenvalues and eigenvectors
S = [[2.0, 1.0], [1.0, 2.0]]
values, vectors = symmetric_eigen(S)
print("eigenvalues", rounded(values))
for value, v in zip(values, vectors):
    print("S v equals value times v:",
          rounded(matvec(S, v)) == rounded([value * v_j for v_j in v]))

# singular values from the eigenvalues of A transposed times A
A = [[3.0, 0.0], [4.0, 5.0]]
values, vectors = symmetric_eigen(matmul(transpose(A), A))
print("singular values", rounded([math.sqrt(value) for value in values]))

pieces = []
for v in vectors:
    Av = matvec(A, v)  # equals sigma times u
    pieces.append([[Av_i * v_j for v_j in v] for Av_i in Av])
print("first piece", [rounded(row) for row in pieces[0]])
print("second piece", [rounded(row) for row in pieces[1]])
total = [[p + q for p, q in zip(row_p, row_q)]
         for row_p, row_q in zip(pieces[0], pieces[1])]
print("sum of pieces", [rounded(row) for row in total])
```

**Expected output**

```text
rank 1
rank 2
projection [2.0, 2.0] residual [1.0, -1.0]
b dot residual 0.0
weights [0.6667, 0.5]
residual [-0.1667, 0.3333, -0.1667]
X transposed times residual [0.0, 0.0]
eigenvalues [3.0, 1.0]
S v equals value times v: True
S v equals value times v: True
singular values [6.7082, 2.2361]
first piece [[1.5, 1.5], [4.5, 4.5]]
second piece [[1.5, -1.5], [-0.5, 0.5]]
sum of pieces [[3.0, 0.0], [4.0, 5.0]]
```

Some Python in this program is new since 03-02.

| Code | Meaning |
|---|---|
| `[u_j * v_j for u_j, v_j in zip(u, v)]` | A list built by a loop: one item for each pair |
| `sum(...)` | Add up all the items |
| `zip(*matrix)` | `*` passes each row as a separate argument, so `zip` walks down the columns |
| `row[:]` | A copy of the list `row` |
| `continue`, `break` | Go to the next round of the loop; leave the loop |
| `(a, b), (c, d) = matrix` | Name the four entries of a matrix with two rows |
| `math.hypot(s, t)` | $\sqrt{s^2 + t^2}$ |

The program prints each piece $\sigma_i \mathbf{u}_i \mathbf{v}_i^\top$, not $\mathbf{u}_i$ and $\mathbf{v}_i$ alone. Changing the sign of $\mathbf{v}_i$ also changes the sign of $\mathbf{u}_i$, and their product stays the same.

In real work you would call a tested library routine. These short functions handle only the small cases shown here.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Your eigenvector has the opposite sign from a program's | Any non-zero multiple of an eigenvector is an eigenvector | Compare directions, or check $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$ |
| Rank counted as the number of columns that are not zero | Columns can be dependent without being zero | Count independent columns |
| A rank computed with `== 0` comes out too high | Rounding leaves tiny numbers instead of 0 | Compare with a small tolerance |
| Projection formula divides by $\mathbf{b}^\top \mathbf{x}$ | The two dot products were swapped | Divide by $\mathbf{b}^\top \mathbf{b}$ |
| Normal equations have no unique solution | The columns of $\mathbf{X}$ are dependent, for example the same feature in two units | Remove the duplicate column |
| Singular values taken to be eigenvalues | They agree only for special matrices | Singular values are square roots of the eigenvalues of $\mathbf{A}^\top \mathbf{A}$ |

## Summary

- The rank is the number of independent columns, and also of independent rows.
- An orthogonal projection gives the closest point. The residual is at a right angle to the line or space.
- Least squares projects $\mathbf{y}$ onto the column space of $\mathbf{X}$ and leads to $\mathbf{X}^\top \mathbf{X} \mathbf{w} = \mathbf{X}^\top \mathbf{y}$.
- An eigenvector keeps its direction: $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$. A symmetric matrix has a full set of orthogonal eigenvectors.
- Every matrix has a singular value decomposition $\mathbf{U}\mathbf{\Sigma}\mathbf{V}^\top$. Keeping the largest singular values gives a low-rank approximation.

## Exercises

1. ★ What is the rank of the matrix with rows $(1, 2, 3)$ and $(2, 4, 6)$?
2. ★ Project $(2, 3)^\top$ onto the line in the direction $(1, 1)^\top$, and give the residual.
3. ★★ Find the eigenvalues and one eigenvector for each, for the matrix with rows $(4, 1)$ and $(2, 3)$.
4. ★★ Fit $\hat{y} = w x$, a line through the origin, to the points $(1, 2)$ and $(2, 3)$ by least squares.
5. ★★ Find the singular values of the matrix with rows $(0, 2)$ and $(1, 0)$.
6. ★★★ Let $\mathbf{P} = \mathbf{b}\mathbf{b}^\top / (\mathbf{b}^\top \mathbf{b})$. Show that $\mathbf{P}\mathbf{x}$ is the projection of $\mathbf{x}$ onto the line of $\mathbf{b}$ and that $\mathbf{P}\mathbf{P} = \mathbf{P}$. Check it in `decompose.py` for $\mathbf{b} = (1, 1)^\top$.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The rank is 1: the second row is twice the first.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$\mathbf{b}^\top \mathbf{x} = 5$ and $\mathbf{b}^\top \mathbf{b} = 2$, so the projection is $2.5 \times (1, 1)^\top = (2.5, 2.5)^\top$. The residual is $(-0.5, 0.5)^\top$, and its dot product with $\mathbf{b}$ is 0.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The equation is $(4 - \lambda)(3 - \lambda) - 2 = 0$, that is, $\lambda^2 - 7\lambda + 10 = 0$, so $\lambda = 5$ or $\lambda = 2$. For 5, $-v_1 + v_2 = 0$ gives $(1, 1)^\top$. For 2, $2 v_1 + v_2 = 0$ gives $(1, -2)^\top$. This matrix is not symmetric, and the two eigenvectors are not orthogonal.

</details>

<details markdown="1">
<summary>Solution 4</summary>

$\mathbf{X}$ is the single column $(1, 2)^\top$, so the normal equation is $(\mathbf{x}^\top \mathbf{x}) w = \mathbf{x}^\top \mathbf{y}$, that is, $5 w = 8$ and $w = 1.6$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

$\mathbf{A}^\top \mathbf{A}$ is diagonal with entries 1 and 4. The singular values are 2 and 1, listed from large to small. The eigenvalues of the matrix itself are $\pm\sqrt{2}$, which are different.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Matrix multiplication can be grouped freely, so $\mathbf{P}\mathbf{x} = \mathbf{b}(\mathbf{b}^\top \mathbf{x}) / (\mathbf{b}^\top \mathbf{b})$, which is the projection formula. In $\mathbf{P}\mathbf{P}$ the middle part $\mathbf{b}^\top \mathbf{b}$ cancels one of the two divisors, leaving $\mathbf{P}$. In the program:

<!-- ci: continues -->
```python
b = [1.0, 1.0]
P = [[b_i * b_j / dot(b, b) for b_j in b] for b_i in b]
print(P)
print(matmul(P, P))
```

**Expected output**

```text
[[0.5, 0.5], [0.5, 0.5]]
[[0.5, 0.5], [0.5, 0.5]]
```

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: linear independence (Sec. 2.5); rank and elimination (Sec. 2.6.2); orthogonal projections onto lines and subspaces and the normal equation (Sec. 3.8); eigenvalues, eigenvectors and the spectral theorem (Sec. 4.2); eigendecomposition and when it exists (Sec. 4.4); the singular value decomposition (Sec. 4.5); low-rank approximation and the Eckart–Young theorem (Sec. 4.6). Free PDF, draft of 2024-01-15.

## Related chapters

- [03-02 Vectors and matrices](02-vectors-and-matrices.md)
- [03-04 Tensors](04-tensors.md)
- [03-10 Numerical stability](10-numerical-stability.md)
- 05-02 Linear regression

[← 03-02 Vectors and matrices](02-vectors-and-matrices.md) · [Part 03](README.md) · [03-04 Tensors →](04-tensors.md)
