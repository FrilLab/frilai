# Derivatives and gradients

[한국어](../../ko/03-mathematics/05-derivatives-and-gradients.md) · **English**

[← 03-04 Tensors](04-tensors.md) · [Part 03](README.md) · [03-06 Multivariable calculus →](06-multivariable-calculus.md)

## Learning objectives

After this chapter you will be able to:

- explain a derivative as the slope of a function at one point
- differentiate simple functions with a few rules, including the chain rule
- compute partial derivatives and collect them in a gradient
- use the gradient to say in which direction a function grows fastest
- check a derivative numerically with a finite difference

## Prerequisites

- [03-02 Vectors and matrices](02-vectors-and-matrices.md)

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.12 to 3.14. If you still need Python, follow the [installation steps in 00-02](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

Training a model means adjusting numbers so that the loss gets smaller. To do that you must know, for each number, what happens to the loss if you nudge it. Does the loss go up or down? Fast or slowly?

A **derivative** answers this for one number. A **gradient** collects the answers for all of them. If you have read [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md), you used two slope formulas there to fit a line. This chapter shows where such formulas come from.

Picture a walk on a hillside. The derivative tells you how steep the ground is in one direction, say due east. The gradient is an arrow on your map that points straight uphill.

## Key terms

- derivative
- partial derivative
- gradient
- chain rule
- finite difference

## Concepts and definitions

### The derivative

The line $y = 3x + 1$ has slope 3: every step of 1 to the right raises $y$ by 3. A curve has a different slope at every point. To measure the slope at $x$, take a second point a small distance $h$ away and compute the slope of the straight line through both:

$$
\frac{f(x + h) - f(x)}{h}
$$

For $f(x) = x^2$ this is $((x + h)^2 - x^2) / h = 2x + h$. As $h$ gets closer to 0, the value gets closer to $2x$.

> **Definition: derivative**
> The derivative of $f$ at $x$, written $f'(x)$ or $\frac{df}{dx}$, is the value that $(f(x + h) - f(x)) / h$ approaches as $h$ approaches 0. That value is called the limit. If there is no such value, $f$ is not differentiable at $x$ (Deisenroth et al., 2020, Sec. 5.1).

In words: for a small change $h$ of the input, the output changes by about $f'(x)$ times $h$:

$$
f(x + h) \approx f(x) + f'(x) h
$$

A positive derivative means that $f$ rises as $x$ grows. A negative one means that it falls. At the bottom of a smooth valley the derivative is 0, but it is also 0 at the top of a hill and at some flat points that are neither.

> **Simplification:** We treat the limit as an idea, "as close as you like", without its formal definition. It is found in calculus textbooks.

### Rules

| Function | Derivative | Condition |
|---|---|---|
| $c$, a constant | $0$ | |
| $x^n$ | $n x^{n-1}$ | $n$ a positive integer |
| $c f(x)$ | $c f'(x)$ | |
| $f(x) + g(x)$ | $f'(x) + g'(x)$ | |
| $f(x) g(x)$ | $f'(x) g(x) + f(x) g'(x)$ | |
| $e^x$ | $e^x$ | |
| $\log x$ | $1/x$ | $x > 0$ |

The sum and product rules are in Deisenroth et al. (2020, Sec. 5.1), and the last two rows in NIST (2026, §4.7). For example, the derivative of $3x^2 - 4x + 5$ is $6x - 4$.

### Partial derivatives and the gradient

A loss depends on many numbers. Take a function of two, $f(x_1, x_2)$.

> **Definition: partial derivative and gradient**
> The **partial derivative** $\frac{\partial f}{\partial x_j}$ is the derivative with respect to $x_j$ while all other variables are held fixed. The **gradient** $\nabla f(\mathbf{x})$ is the vector of all $d$ partial derivatives of $f : \mathbb{R}^d \to \mathbb{R}$ (Deisenroth et al., 2020, Sec. 5.2).

$$
\nabla f(\mathbf{x}) = \begin{bmatrix}
\partial f / \partial x_1 \\
\vdots \\
\partial f / \partial x_d
\end{bmatrix}
$$

The symbol $\nabla$ is read "nabla" or "the gradient of". The round $\partial$ says that other variables exist and are held still.

For $f(x_1, x_2) = x_1^2 + 3 x_2^2$, hold $x_2$ fixed to get $\partial f / \partial x_1 = 2 x_1$, and hold $x_1$ fixed to get $\partial f / \partial x_2 = 6 x_2$. At the point $(1, 1)^\top$ the gradient is $(2, 6)^\top$.

In this book the gradient is a column vector, like the point $\mathbf{x}$, so that $\mathbf{x} - \eta \nabla f$ is well defined. Some books, among them Deisenroth et al. (2020), write it as a row vector.

## Mathematical foundations

### Chain rule

A model is a composition of functions (03-01). The **chain rule** differentiates a composition (Deisenroth et al., 2020, Sec. 5.1). For $h(x) = g(f(x))$:

$$
h'(x) = g'(f(x)) f'(x)
$$

In words: multiply the rates. If $f$ turns a small change into 2 times as much, and $g$ turns that into 5 times as much, the whole changes 10 times as much.

Example: $h(x) = (2x + 1)^4$. The inner function is $u = 2x + 1$ with derivative 2, and the outer function is $u^4$ with derivative $4u^3$. So $h'(x) = 8 (2x + 1)^3$, and $h'(1) = 216$.

With several variables the rule adds one product for each route from the input to the output (Deisenroth et al., 2020, Sec. 5.2.2). If $f$ depends on $u_1$ and $u_2$, and both depend on $t$:

$$
\frac{df}{dt} = \frac{\partial f}{\partial u_1} \frac{du_1}{dt} + \frac{\partial f}{\partial u_2} \frac{du_2}{dt}
$$

Applying the chain rule step by step through many layers is what back-propagation does (06-02).

### The direction of steepest ascent

Move from $\mathbf{x}$ by a small distance $t$ in the direction of a vector $\mathbf{u}$ of length 1. The partial derivatives add up:

$$
f(\mathbf{x} + t \mathbf{u}) \approx f(\mathbf{x}) + t \nabla f(\mathbf{x})^\top \mathbf{u}
$$

So the slope in the direction $\mathbf{u}$ is the dot product $\nabla f^\top \mathbf{u}$. By the angle formula of 03-02, it equals $\lVert \nabla f \rVert \cos \omega$, because $\mathbf{u}$ has length 1. It is largest when $\omega = 0$, along the gradient; smallest along the opposite direction; and zero at a right angle. That is why **gradient descent** steps against the gradient (Deisenroth et al., 2020, Sec. 7.1):

$$
\mathbf{x} \leftarrow \mathbf{x} - \eta \nabla f(\mathbf{x})
$$

This promise holds for small steps only. A step that is too large can overshoot and increase $f$.

### The gradient of the line of 00-03

The model $\hat{y} = wx + b$ with mean squared error has the loss

$$
\mathcal{L}(w, b) = \frac{1}{n} \sum_{i=1}^{n} \left( w x^{(i)} + b - y^{(i)} \right)^2
$$

Write $e_i = w x^{(i)} + b - y^{(i)}$ for the error of example $i$. Each term is $e_i^2$. The outer derivative is $2 e_i$. The inner derivative is $x^{(i)}$ with respect to $w$ and 1 with respect to $b$. By the chain rule and the sum rule:

$$
\frac{\partial \mathcal{L}}{\partial w} = \frac{2}{n} \sum_{i=1}^{n} e_i x^{(i)}
$$

$$
\frac{\partial \mathcal{L}}{\partial b} = \frac{2}{n} \sum_{i=1}^{n} e_i
$$

These are the formulas of 00-03. With a matrix $\mathbf{X}$ whose rows are $(x^{(i)}, 1)$ and $\boldsymbol{\theta} = (w, b)^\top$, both fit in one line:

$$
\nabla \mathcal{L}(\boldsymbol{\theta}) = \frac{2}{n} \mathbf{X}^\top (\mathbf{X}\boldsymbol{\theta} - \mathbf{y})
$$

Setting this gradient to zero gives the normal equations of [03-03](03-matrix-decompositions.md).

### Checking with finite differences

A **finite difference** estimates a derivative from function values only. The **forward** difference is the fraction in the definition with a small $h$. The **central** difference looks to both sides:

$$
f'(x) \approx \frac{f(x + h) - f(x - h)}{2h}
$$

For smooth functions the central difference is much more accurate. For $f(x) = x^3$ at $x = 2$, where the true derivative is 12, the forward difference gives $12 + 6h + h^2$ and the central one $12 + h^2$ in exact arithmetic.

A smaller $h$ is not always better. A computer keeps about 16 significant digits, so $f(x + h)$ and $f(x)$ become nearly equal and their difference is mostly rounding error. Choose a moderate $h$. More on this in 03-10 Numerical stability.

## Step by step

Take the two points $(1, 0)$ and $(3, 2)$ of 00-03 and start at $w = 0$, $b = 0$.

**1. Errors.** $e_1 = 0 - 0 = 0$ and $e_2 = 0 - 2 = -2$. The loss is $(0 + 4) / 2 = 2$.

**2. Gradient.**

| Partial derivative | Computation | Value |
|---|---|---|
| $\partial \mathcal{L} / \partial w$ | $\frac{2}{2} (0 \times 1 + (-2) \times 3)$ | −6 |
| $\partial \mathcal{L} / \partial b$ | $\frac{2}{2} (0 + (-2))$ | −2 |

**3. Meaning.** Both are negative: increasing $w$ or $b$ a little lowers the loss.

**4. One step** with $\eta = 0.1$: $w = 0 - 0.1 \times (-6) = 0.6$ and $b = 0 - 0.1 \times (-2) = 0.2$. The new loss is 0.32.

## Implementation from first principles

Save this as `derivatives.py`. The function `numerical_gradient` needs only the function itself, so it can check a formula that you derived by hand.

```python
import math


def forward(f, x, h):
    return (f(x + h) - f(x)) / h


def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def cube(x):
    return x * x * x


# the true derivative of x cubed at 2 is 12
for h in [0.1, 0.01, 0.001]:
    print("h", h, "forward", round(forward(cube, 2.0, h), 6),
          "central", round(central(cube, 2.0, h), 6))
print("h 1e-15 forward", round(forward(cube, 2.0, 1e-15), 2))


def numerical_gradient(f, point, h=1e-5):
    gradient = []
    for j in range(len(point)):
        up = list(point)
        down = list(point)
        up[j] = up[j] + h
        down[j] = down[j] - h  # only coordinate j changes
        gradient.append((f(up) - f(down)) / (2 * h))
    return gradient


def close(u, v):
    return all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(u, v))


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]  # + 0.0 turns -0.0 into 0.0


def fourth_power(x):
    return (2 * x + 1) ** 4


# rules for one variable, checked at x = 1
checks = [
    ("chain rule", fourth_power, 216.0),
    ("exp", math.exp, math.e),
    ("log", math.log, 1.0),
]
for name, f, by_formula in checks:
    estimate = central(f, 1.0, 1e-5)
    print(name, round(estimate, 4), math.isclose(estimate, by_formula, rel_tol=1e-6))


def bowl(x):
    return x[0] ** 2 + 3 * x[1] ** 2


point = [1.0, 1.0]
gradient = [2 * point[0], 6 * point[1]]
print("gradient", gradient, "check", close(gradient, numerical_gradient(bowl, point)))

# slope in several directions of length 1
length = math.hypot(gradient[0], gradient[1])
directions = {
    "east": [1.0, 0.0],
    "north": [0.0, 1.0],
    "along gradient": [gradient[0] / length, gradient[1] / length],
    "against gradient": [-gradient[0] / length, -gradient[1] / length],
    "right angle": [-gradient[1] / length, gradient[0] / length],
}
for name, u in directions.items():
    slope = gradient[0] * u[0] + gradient[1] * u[1]
    print(name, round(slope, 4) + 0.0)

# the line of chapter 00-03
examples = [(1.0, 0.0), (3.0, 2.0)]


def loss(theta):
    w, b = theta
    return sum((w * x + b - y) ** 2 for x, y in examples) / len(examples)


def loss_gradient(theta):
    w, b = theta
    errors = [w * x + b - y for x, y in examples]
    slope_w = 2 * sum(e * x for e, (x, y) in zip(errors, examples)) / len(examples)
    slope_b = 2 * sum(errors) / len(examples)
    return [slope_w, slope_b]


theta = [0.0, 0.0]
for step in range(2):
    g = loss_gradient(theta)
    print("theta", rounded(theta), "loss", round(loss(theta), 4),
          "gradient", rounded(g),
          "check", close(g, numerical_gradient(loss, theta)))
    theta = [t - 0.1 * g_j for t, g_j in zip(theta, g)]
```

**Expected output**

```text
h 0.1 forward 12.61 central 12.01
h 0.01 forward 12.0601 central 12.0001
h 0.001 forward 12.006001 central 12.000001
h 1e-15 forward 10.66
chain rule 216.0 True
exp 2.7183 True
log 1.0 True
gradient [2.0, 6.0] check True
east 2.0
north 6.0
along gradient 6.3246
against gradient -6.3246
right angle 0.0
theta [0.0, 0.0] loss 2.0 gradient [-6.0, -2.0] check True
theta [0.6, 0.2] loss 0.32 gradient [0.8, 0.8] check True
```

Some Python in this program may be new.

| Code | Meaning |
|---|---|
| `forward(cube, 2.0, h)` | A function is passed to another function, which calls it as `f` |
| `h=1e-5` | The value used when the caller gives no `h`; `1e-5` means $10^{-5}$ |
| `list(point)` | A copy of the list |
| `[... for value in values]` | A list built by a loop |
| `zip(u, v)` | Walk two lists side by side |
| `all(...)` | True if every item is true |
| `sum(...)` | Add up all the items |
| `directions.items()` | The pairs of name and value in the table `directions` |
| `abs(x)` | The absolute value |

The line with `h 1e-15` prints 10.66 where the true value is 12: rounding has taken over.

A check at a few points can find a wrong formula. It cannot prove that a formula is right everywhere.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| The chain rule result is too small by a constant factor | The inner derivative was forgotten | Multiply the outer derivative by the inner one |
| The loss grows during gradient descent | The step goes along the gradient, or the learning rate is too large | Subtract the gradient; try a smaller $\eta$ |
| The numerical check fails for a very small $h$ | Rounding error dominates | Use a moderate $h$, such as $10^{-5}$ for values near 1 |
| One partial derivative changes other variables too | They were not held fixed | Change one coordinate at a time |
| A derivative of 0 read as "minimum found" | Maxima and other flat points also have 0 | Look at values nearby |
| A check passes at a kink but the derivative does not exist | The central difference averages both sides | Compare the forward and backward differences |

## Summary

- A derivative is a slope at a point: $f(x + h) \approx f(x) + f'(x) h$.
- The chain rule multiplies rates along a composition.
- A partial derivative changes one variable and holds the others fixed. The gradient collects them.
- The gradient points in the direction of steepest increase; gradient descent steps the other way.
- A central finite difference checks a derivative formula. Too small an $h$ suffers from rounding.

## Exercises

1. ★ Differentiate $3x^2 - 4x + 5$ and evaluate the derivative at $x = 2$.
2. ★ Find both partial derivatives of $f(x_1, x_2) = x_1^2 x_2 + x_2^3$.
3. ★★ Use the chain rule on $(x^2 + 1)^3$ and evaluate at $x = 1$.
4. ★★ What is the gradient of $f(\mathbf{x}) = \mathbf{a}^\top \mathbf{x}$? Of $f(\mathbf{x}) = \mathbf{x}^\top \mathbf{x}$?
5. ★★ For $f(x_1, x_2) = x_1^2 + 3 x_2^2$, take one gradient descent step from $(1, 1)^\top$ with $\eta = 0.1$ and another with $\eta = 0.5$. Compare the values of $f$.
6. ★★★ The absolute value $\lvert x \rvert$ has no derivative at 0. In `derivatives.py`, compute the forward difference with $h = 0.001$ and with $h = -0.001$, and the central difference, all at 0. Explain the results.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The derivative is $6x - 4$, which is 8 at $x = 2$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$\partial f / \partial x_1 = 2 x_1 x_2$ and $\partial f / \partial x_2 = x_1^2 + 3 x_2^2$.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The derivative is $3 (x^2 + 1)^2 \times 2x$. At $x = 1$ it is $3 \times 4 \times 2 = 24$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

$\mathbf{a}^\top \mathbf{x} = \sum_j a_j x_j$, so the partial derivative for $x_j$ is $a_j$ and the gradient is $\mathbf{a}$. $\mathbf{x}^\top \mathbf{x} = \sum_j x_j^2$ has the partial derivatives $2 x_j$, so the gradient is $2\mathbf{x}$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The gradient is $(2, 6)^\top$ and $f(1, 1) = 4$. With $\eta = 0.1$ the new point is $(0.8, 0.4)^\top$ and $f = 0.64 + 0.48 = 1.12$. With $\eta = 0.5$ it is $(0, -2)^\top$ and $f = 12$: the step was too large and overshot in the second direction.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Add these lines to the end of `derivatives.py`:

<!-- ci: continues -->
```python
print(forward(abs, 0.0, 0.001))
print(forward(abs, 0.0, -0.001))
print(central(abs, 0.0, 0.001))
```

**Expected output**

```text
1.0
-1.0
0.0
```

The slope is 1 from the right and −1 from the left. They differ, so no single derivative exists. The central difference averages them and reports 0, which hides the problem.

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: the derivative as a limit and the sum, product and chain rules (Sec. 5.1); partial derivatives, gradients written as row vectors and the multivariate chain rule (Sec. 5.2); gradient descent in the direction of the negative gradient and the effect of the step size (Sec. 7.1). Free PDF, draft of 2024-01-15.
- NIST. (2026). *Digital library of mathematical functions* (Release 1.2.9, Sec. 4.7). National Institute of Standards and Technology. https://dlmf.nist.gov/4.7 (accessed 2026-12-22; [archived copy of Release 1.2.8](https://web.archive.org/web/20261215152825/https://dlmf.nist.gov/4.7))
  - Supports: the derivatives of the natural logarithm and the exponential function (Eqs. 4.7.1 and 4.7.7).

## Related chapters

- [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md)
- [03-01 Notation and functions](01-notation-and-functions.md)
- [03-03 Matrix decompositions](03-matrix-decompositions.md)
- [03-06 Multivariable calculus](06-multivariable-calculus.md)
- 03-10 Numerical stability
- 03-11 Optimization

[← 03-04 Tensors](04-tensors.md) · [Part 03](README.md) · [03-06 Multivariable calculus →](06-multivariable-calculus.md)
