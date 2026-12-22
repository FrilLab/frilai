# Multivariable calculus

[한국어](../../ko/03-mathematics/06-multivariable-calculus.md) · **English**

[← 03-05 Derivatives and gradients](05-derivatives-and-gradients.md) · [Part 03](README.md) · [03-07 Probability →](07-probability.md)

## Learning objectives

After this chapter you will be able to:

- write down the Jacobian of a function with several inputs and several outputs
- use a Jacobian to estimate how the outputs change, and combine Jacobians with the chain rule
- compute a Hessian and use it to tell a minimum, a maximum and a saddle point apart
- approximate a function near a point with a Taylor polynomial of degree 1 or 2
- use a few matrix calculus formulas and check them with finite differences

## Prerequisites

- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

The gradient of 03-05 answers one question: how does **one** output change when I nudge **each** input? A layer of a neural network has many inputs and many outputs. We need one table that holds the answer for every pair of an input and an output. That table is the **Jacobian**.

A second question follows. A slope tells you which way is downhill, but not whether the slope itself is getting steeper or flatter. A bowl, a dome and a mountain pass can all be flat at one point. The **Hessian** records how the slopes change, and so tells these shapes apart.

With both, you can replace a complicated function near a point by a simple one: a plane, or a bowl-like surface. This is a **Taylor approximation**.

## Key terms

- Jacobian
- Hessian
- Taylor approximation

## Concepts and definitions

### The Jacobian

A function $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$ takes $n$ numbers and returns $m$ numbers. Each output $f_i$ is an ordinary function of $n$ variables.

> **Definition: Jacobian**
> The **Jacobian** $\mathbf{J}$ of $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$ at a point is the $m \times n$ matrix of all first partial derivatives, with entry $J_{ij} = \partial f_i / \partial x_j$ (Deisenroth et al., 2020, Sec. 5.3).

Rows belong to outputs and columns belong to inputs. Take

$$
\mathbf{f}(x_1, x_2) = \begin{bmatrix}
x_1 x_2 \\
x_1 + x_2^2 \\
3 x_1
\end{bmatrix}
$$

It has 2 inputs and 3 outputs, so the Jacobian is $3 \times 2$:

$$
\mathbf{J} = \begin{bmatrix}
x_2 & x_1 \\
1 & 2 x_2 \\
3 & 0
\end{bmatrix}
$$

When there is only one output, the Jacobian has one row. That row holds the same numbers as the gradient, so $\nabla f = \mathbf{J}^\top$ in the column convention of this book (03-05).

### The Jacobian as a local linear map

For a small change $\boldsymbol{\delta}$ of the input:

$$
\mathbf{f}(\mathbf{x} + \boldsymbol{\delta}) \approx \mathbf{f}(\mathbf{x}) + \mathbf{J} \boldsymbol{\delta}
$$

In words: near $\mathbf{x}$, the function behaves almost like multiplication by the matrix $\mathbf{J}$, plus a fixed starting value.

### The chain rule with Jacobians

If $\mathbf{f}$ feeds into $\mathbf{g}$, small changes pass through $\mathbf{J}_f$ first and then through $\mathbf{J}_g$. So the Jacobian of the composition is a matrix product (Deisenroth et al., 2020, Sec. 5.3):

$$
\mathbf{J}_{g \circ f}(\mathbf{x}) = \mathbf{J}_g(\mathbf{f}(\mathbf{x})) \mathbf{J}_f(\mathbf{x})
$$

In words: multiply the Jacobians in the order in which the change travels, the last function on the left. If $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$ and $\mathbf{g} : \mathbb{R}^m \to \mathbb{R}^k$, the shapes are $(k \times m)(m \times n) = k \times n$.

### A few matrix calculus formulas

Here $\mathbf{a}$, $\mathbf{b}$ and $\mathbf{A}$ are constants.

| Function of $\mathbf{x}$ | Result | Kind of result |
|---|---|---|
| $\mathbf{a}^\top \mathbf{x}$ | $\mathbf{a}$ | gradient |
| $\mathbf{A} \mathbf{x}$ | $\mathbf{A}$ | Jacobian |
| $\mathbf{x}^\top \mathbf{x}$ | $2 \mathbf{x}$ | gradient |
| $\mathbf{x}^\top \mathbf{A} \mathbf{x}$ | $(\mathbf{A} + \mathbf{A}^\top) \mathbf{x}$ | gradient, for square $\mathbf{A}$ |
| $\Vert \mathbf{A} \mathbf{x} - \mathbf{b} \Vert^2$ | $2 \mathbf{A}^\top (\mathbf{A} \mathbf{x} - \mathbf{b})$ | gradient |

Deisenroth et al. (2020, Sec. 5.5) list identities of this kind. They write gradients as row vectors, so their results are the transposes of these.

The last row follows from the chain rule. Let $\mathbf{r} = \mathbf{A}\mathbf{x} - \mathbf{b}$. The Jacobian of $\mathbf{r}$ is $\mathbf{A}$, and the function $\mathbf{r}^\top \mathbf{r}$ has the one-row Jacobian $2 \mathbf{r}^\top$. The product is $2 \mathbf{r}^\top \mathbf{A}$, whose transpose is $2 \mathbf{A}^\top \mathbf{r}$. The gradient of the loss in 03-05 is this formula divided by the number of examples.

### The Hessian

> **Definition: Hessian**
> The **Hessian** $\mathbf{H}$ of $f : \mathbb{R}^n \to \mathbb{R}$ at a point is the $n \times n$ matrix of all second partial derivatives, with entry $H_{ij} = \partial^2 f / \partial x_i \partial x_j$ (Deisenroth et al., 2020, Sec. 5.7).

The symbol $\partial^2 f / \partial x_i \partial x_j$ means: differentiate with respect to $x_j$, then differentiate the result with respect to $x_i$. If the second derivatives are continuous, the order does not matter, so $\mathbf{H}$ is symmetric (Deisenroth et al., 2020, Sec. 5.7). The Hessian is the Jacobian of the gradient.

## Mathematical foundations

### Taylor approximation

For one variable, a function that is smooth enough is close to a polynomial near $x$:

$$
f(x + \delta) \approx f(x) + f'(x) \delta + \frac{1}{2} f''(x) \delta^2
$$

Here $f''$ is the derivative of $f'$. With several variables, the gradient and the Hessian take the places of $f'$ and $f''$ (Deisenroth et al., 2020, Sec. 5.8):

$$
f(\mathbf{x} + \boldsymbol{\delta}) \approx f(\mathbf{x}) + \nabla f(\mathbf{x})^\top \boldsymbol{\delta} + \frac{1}{2} \boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}
$$

In words: start at the value, add the change that the slopes predict, then add a correction for how the slopes themselves change. Stopping after the slope term gives the **first-order** approximation. Keeping the last term gives the **second-order** one.

> **Simplification:** We do not prove how large the error is. For functions with enough continuous derivatives, the error of the first-order approximation shrinks roughly with the square of the step, and that of the second-order one with the cube. You will observe this in exercise 6. The precise statement is Taylor's theorem in calculus textbooks.

### Minimum, maximum or saddle

A point where the gradient is $\mathbf{0}$ is called **stationary**. There the slope term vanishes, so the sign of $\boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}$ decides what happens nearby. For two variables, write

$$
\mathbf{H} = \begin{bmatrix}
a & b \\
b & c
\end{bmatrix}
$$

and $\boldsymbol{\delta} = (u, v)^\top$. Then $\boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta} = a u^2 + 2 b u v + c v^2$. When $a$ is not 0, completing the square gives

$$
a \left( u + \frac{b}{a} v \right)^2 + \frac{ac - b^2}{a} v^2
$$

Both squares are never negative, so the signs of the two factors in front decide:

| Condition | Sign for every nonzero step | Kind of stationary point |
|---|---|---|
| $ac - b^2 > 0$ and $a > 0$ | positive | minimum, among nearby points |
| $ac - b^2 > 0$ and $a < 0$ | negative | maximum, among nearby points |
| $ac - b^2 < 0$ | positive in some directions, negative in others | **saddle point** |
| $ac - b^2 = 0$ | can be zero in some direction | this test does not decide |

(When $a = 0$ and $b$ is not 0, $ac - b^2$ is negative and the form again takes both signs.) The number $ac - b^2$ is the **determinant** of the matrix. In terms of 03-03, a symmetric matrix gives a positive form in every direction when all its eigenvalues are positive.

A saddle looks like a mountain pass: along the ridge you are at the lowest point, and along the path you are at the highest.

## Step by step

Take $f(x_1, x_2) = x_1^3 + x_1 x_2 + x_2^2$.

**1. Gradient and Hessian.**

$$
\nabla f = \begin{bmatrix}
3 x_1^2 + x_2 \\
x_1 + 2 x_2
\end{bmatrix}
$$

$$
\mathbf{H} = \begin{bmatrix}
6 x_1 & 1 \\
1 & 2
\end{bmatrix}
$$

**2. At the point $(1, 1)^\top$:** $f = 3$, the gradient is $(4, 3)^\top$, and $\mathbf{H}$ has rows $(6, 1)$ and $(1, 2)$.

**3. Estimate $f(1.1, 1.2)$,** so $\boldsymbol{\delta} = (0.1, 0.2)^\top$.

| Term | Computation | Value |
|---|---|---|
| value | $f(1, 1)$ | 3 |
| slope term | $4 \times 0.1 + 3 \times 0.2$ | 1.0 |
| curvature term | $\frac{1}{2} (6 \times 0.01 + 2 \times 1 \times 0.02 + 2 \times 0.04)$ | 0.09 |

The first-order estimate is 4.0 and the second-order estimate is 4.09. The true value is $1.331 + 1.32 + 1.44 = 4.091$.

**4. Stationary points.** The second component of the gradient gives $x_2 = -x_1 / 2$. Then $3 x_1^2 - x_1 / 2 = 0$, so $x_1 = 0$ or $x_1 = 1/6$.

| Point | $a$ | $ac - b^2$ | Kind |
|---|---|---|---|
| $(0, 0)$ | 0 | −1 | saddle |
| $(1/6, -1/12)$ | 1 | 1 | minimum among nearby points |

The second point is not the smallest value of $f$ everywhere: $x_1^3$ goes to minus infinity as $x_1$ does.

## Implementation from first principles

Save this as `multivariable.py`. It checks the formulas above with the central finite difference of 03-05. Some Python in it is new.

| Code | Meaning |
|---|---|
| `zip(a, b)` | Walk through two lists side by side, giving one pair at a time |
| `[list(row) for row in zip(*m)]` | Turn the columns of the matrix `m` into rows: the transpose |
| `sum(a * b for a, b in zip(u, v))` | Like a list comprehension inside `sum`, without building the list |
| `all(...)` | True if every item is true |
| `jacobian(f, x)` | A function `f` is passed to another function, which calls it, as in 03-05 |
| two `for` parts inside `all(...)` | The second loop runs once for each item of the first |
| `math.isclose(a, b, abs_tol=1e-5)` | True if `a` and `b` differ by about $10^{-5}$ at most |
| `value + 0.0` | Turns `-0.0` into `0.0` for printing |

```python
import math


def shifted(x, j, h):
    moved = list(x)  # copy, so that x is not changed
    moved[j] = moved[j] + h
    return moved


def transpose(m):
    return [list(row) for row in zip(*m)]


def jacobian(f, x, h=1e-5):
    columns = []
    for j in range(len(x)):
        up = f(shifted(x, j, h))
        down = f(shifted(x, j, -h))
        columns.append([(u - d) / (2 * h) for u, d in zip(up, down)])
    return transpose(columns)  # one column per input was collected


def hessian(f, x, h=1e-4):
    result = []
    for i in range(len(x)):
        row = []
        for j in range(len(x)):
            total = (f(shifted(shifted(x, i, h), j, h))
                     - f(shifted(shifted(x, i, h), j, -h))
                     - f(shifted(shifted(x, i, -h), j, h))
                     + f(shifted(shifted(x, i, -h), j, -h)))
            row.append(total / (4 * h * h))
        result.append(row)
    return result


def matches(a, b):
    return all(math.isclose(p, q, abs_tol=1e-5)
               for row_a, row_b in zip(a, b)
               for p, q in zip(row_a, row_b))


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def matvec(m, v):
    return [dot(row, v) for row in m]


# Jacobian of a function from 2 numbers to 3 numbers
def f(x):
    return [x[0] * x[1], x[0] + x[1] ** 2, 3 * x[0]]


x = [2.0, 3.0]
by_formula = [[x[1], x[0]], [1.0, 2 * x[1]], [3.0, 0.0]]
print("Jacobian", by_formula)
print("check", matches(by_formula, jacobian(f, x)))

delta = [0.1, -0.1]
estimate = [value + change for value, change in zip(f(x), matvec(by_formula, delta))]
print("estimate", rounded(estimate))
print("true", rounded(f([x[0] + delta[0], x[1] + delta[1]])))

# chain rule: the sum of squares of A x - b
A = [[1.0, 2.0], [0.0, 1.0], [3.0, 1.0]]
b = [1.0, 2.0, 3.0]


def residual(x):
    return [p - q for p, q in zip(matvec(A, x), b)]


def squared_length(x):
    r = residual(x)
    return [dot(r, r)]  # a list with one output


point = [1.0, 1.0]
gradient = [2 * value for value in matvec(transpose(A), residual(point))]
print("residual", residual(point))
print("gradient", gradient, "check", matches([gradient], jacobian(squared_length, point)))


# Hessian and Taylor approximation
def g(x):
    return x[0] ** 3 + x[0] * x[1] + x[1] ** 2


def g_gradient(x):
    return [3 * x[0] ** 2 + x[1], x[0] + 2 * x[1]]


def g_hessian(x):
    return [[6 * x[0], 1.0], [1.0, 2.0]]


start = [1.0, 1.0]
H = g_hessian(start)
print("Hessian", H)
print("check with values", matches(H, hessian(g, start)))
print("check with gradient", matches(H, jacobian(g_gradient, start)))

step = [0.1, 0.2]
first = g(start) + dot(g_gradient(start), step)
second = first + 0.5 * dot(step, matvec(H, step))
true = g([start[0] + step[0], start[1] + step[1]])
print("first order", round(first, 6))
print("second order", round(second, 6))
print("true value", round(true, 6))


def kind(m):
    a = m[0][0]
    determinant = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    if determinant < 0:
        return "saddle"
    if determinant > 0 and a > 0:
        return "minimum"
    if determinant > 0:
        return "maximum"
    return "undecided"


for stationary in [[0.0, 0.0], [1 / 6, -1 / 12]]:
    print(rounded(stationary), "gradient", rounded(g_gradient(stationary)),
          kind(g_hessian(stationary)))
```

**Expected output**

```text
Jacobian [[3.0, 2.0], [1.0, 6.0], [3.0, 0.0]]
check True
estimate [6.1, 10.5, 6.3]
true [6.09, 10.51, 6.3]
residual [2.0, -1.0, 1.0]
gradient [10.0, 8.0] check True
Hessian [[6.0, 1.0], [1.0, 2.0]]
check with values True
check with gradient True
first order 4.0
second order 4.09
true value 4.091
[0.0, 0.0] gradient [0.0, 0.0] saddle
[0.1667, -0.0833] gradient [0.0, 0.0] minimum
```

The checks compare numbers with a tolerance, because a finite difference is only close to the true derivative.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| A matrix product does not fit | The Jacobian was written with inputs as rows | Rows are outputs, columns are inputs: $m \times n$ |
| Chain rule gives the wrong result | The Jacobians were multiplied in the wrong order | The Jacobian of the last function goes on the left |
| Jacobians evaluated at the wrong place | $\mathbf{J}_g$ was computed at $\mathbf{x}$ | Compute it at $\mathbf{f}(\mathbf{x})$ |
| Second-order estimate is off by a factor | The $\frac{1}{2}$ was forgotten | Keep $\frac{1}{2} \boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}$ |
| A stationary point is called a minimum | Only the gradient was checked | Look at the Hessian, or at values nearby |
| A Taylor estimate is far from the true value | The step is too large | Use it only near the starting point |

## Summary

- The Jacobian of $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$ is the $m \times n$ matrix of partial derivatives. Near a point, $\mathbf{f}$ changes by about $\mathbf{J}\boldsymbol{\delta}$.
- The Jacobian of a composition is the product of the Jacobians.
- The Hessian holds the second partial derivatives. It is symmetric when they are continuous.
- A Taylor approximation uses the value, the gradient and, for second order, the Hessian.
- At a stationary point the Hessian can show a minimum, a maximum or a saddle, and sometimes it does not decide.

## Exercises

1. ★ What is the shape of the Jacobian of a function from $\mathbb{R}^5$ to $\mathbb{R}^3$? Of the Hessian of a function from $\mathbb{R}^5$ to $\mathbb{R}$?
2. ★ Find the Hessian of $f(x_1, x_2) = x_1^2 x_2$.
3. ★★ For $\mathbf{f}(x_1, x_2) = (x_1 + x_2, x_1 x_2)^\top$, find the Jacobian at $(1, 2)^\top$ and use it to estimate $\mathbf{f}(1.1, 2.1)$.
4. ★★ Classify the stationary point $(0, 0)$ of $x_1^2 - x_2^2$, of $x_1^2 + x_1 x_2 + x_2^2$ and of $x_1^4 + x_2^4$.
5. ★★ For $\mathbf{A}$ with rows $(1, 0)$ and $(0, 2)$, $\mathbf{b} = (1, 1)^\top$ and $\mathbf{x} = (0, 0)^\top$, compute the gradient of $\Vert \mathbf{A}\mathbf{x} - \mathbf{b} \Vert^2$.
6. ★★★ In `multivariable.py`, compute the errors of the first-order and second-order estimates of $g$ at $(1, 1)^\top$ for the steps $\boldsymbol{\delta} = s (1, 2)^\top$ with $s = 0.1$ and $s = 0.01$. By what factor does each error shrink?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The Jacobian is $3 \times 5$. The Hessian is $5 \times 5$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

The gradient is $(2 x_1 x_2, x_1^2)^\top$. The Hessian has rows $(2 x_2, 2 x_1)$ and $(2 x_1, 0)$.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The Jacobian has rows $(1, 1)$ and $(x_2, x_1) = (2, 1)$. Here $\mathbf{f}(1, 2) = (3, 2)^\top$ and $\mathbf{J}\boldsymbol{\delta} = (0.2, 0.3)^\top$, so the estimate is $(3.2, 2.3)^\top$. The true value is $(3.2, 2.31)^\top$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

For $x_1^2 - x_2^2$: $\mathbf{H}$ has $a = 2$, $b = 0$, $c = -2$, so $ac - b^2 = -4$: a saddle. For $x_1^2 + x_1 x_2 + x_2^2$: $a = 2$, $b = 1$, $c = 2$, so $ac - b^2 = 3$ with $a > 0$: a minimum. For $x_1^4 + x_2^4$: all second derivatives are 0 at the origin, so the test does not decide. The point is a minimum, because fourth powers are never negative.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The residual is $(-1, -1)^\top$. The gradient is $2 \mathbf{A}^\top (-1, -1)^\top = (-2, -4)^\top$.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Add these lines to the end of `multivariable.py`:

<!-- ci: continues -->
```python
for s in [0.1, 0.01]:
    step = [s, 2 * s]
    first = g(start) + dot(g_gradient(start), step)
    second = first + 0.5 * dot(step, matvec(H, step))
    true = g([start[0] + step[0], start[1] + step[1]])
    print(s, round(true - first, 6), round(true - second, 6))
```

**Expected output**

```text
0.1 0.091 0.001
0.01 0.000901 1e-06
```

Shrinking the step 10 times shrinks the first-order error from 0.091 to 0.000901, about 100 times. The second-order error shrinks from 0.001 to 0.000001, 1000 times. It equals $s^3$ exactly, the cubic term that a polynomial of degree 2 leaves out.

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: the Jacobian and the chain rule as a product of derivatives (Sec. 5.3); gradient identities for matrices, written in row convention (Sec. 5.5); the Hessian and its symmetry (Sec. 5.7); first-order linearization and the multivariate Taylor series (Sec. 5.8). Free PDF, draft of 2024-01-15.

## Related chapters

- [03-03 Matrix decompositions](03-matrix-decompositions.md)
- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)
- 03-10 Numerical stability
- 03-11 Optimization

[← 03-05 Derivatives and gradients](05-derivatives-and-gradients.md) · [Part 03](README.md) · [03-07 Probability →](07-probability.md)
