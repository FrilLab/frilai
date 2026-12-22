# Numerical stability

[한국어](../../ko/03-mathematics/10-numerical-stability.md) · **English**

← 03-09 Information theory · [Part 03](README.md) · [03-11 Optimization →](11-optimization.md)

## Learning objectives

After this chapter you will be able to:

- tell overflow, underflow and rounding error apart, and say what Python does in each case
- compute log-sum-exp and softmax so that large or very negative inputs do no harm
- distinguish an ill-conditioned problem from an unstable way of computing
- choose a step size for a finite difference and explain the trade-off
- check a gradient formula numerically

## Prerequisites

- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)

The code uses the Python of [02-01](../02-programming/01-python-basics.md) and [02-02](../02-programming/02-python-data-structures.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 35 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A formula that is right on paper can give a wrong answer on a computer. A Python `float` has a limited size and a limited number of digits ([01-02](../01-computing/02-number-representation.md)). Suppose a model gives two classes the scores 1000 and 1001. The probability of each class is easy to work out, but the direct formula needs $e^{1000}$, which does not fit in a `float`.

The cure is rarely more powerful hardware. It is usually a different but equal formula. This chapter shows the two or three rewrites that you will meet again and again.

Think of weighing a letter by weighing a truck with and without it. The arithmetic is correct, but the scale cannot see the difference.

## Key terms

- underflow
- softmax
- log-sum-exp
- condition number
- numerical stability
- truncation error
- rounding error

## Concepts and definitions

### Three ways to lose a number

> **Definition: overflow, underflow and rounding error**
> **Overflow** happens when a result is too large in magnitude for the number format. **Underflow** happens when a result that is not zero is so close to zero that the format stores zero or keeps very few digits. **Rounding error** is the difference between the exact result and the nearest number that the format can store (Goodfellow et al., 2016, Sec. 4.1).

For the 64-bit `float`, the largest finite value is about $1.8 \times 10^{308}$, and a rounding step changes a value by a relative amount of at most about $1.1 \times 10^{-16}$ (Blanchard et al., 2021, Table 1.1). The exponential function reaches the limit early: $e^x$ overflows when $x$ is larger than about 710, and it underflows to zero when $x$ is below about −745. In the 32-bit format the upper limit is only about 89, and in the 16-bit format about 11 (Blanchard et al., 2021, Table 1.2).

Python does not treat every case alike. `math.exp(1000)` raises `OverflowError` (Python Software Foundation, n.d.), the product `1e308 * 10` quietly becomes `inf`, and `math.exp(-1000)` quietly becomes `0.0`. A quiet `inf` or `0.0` is the more dangerous one, because the program goes on.

### Softmax and log-sum-exp

> **Definition: softmax and log-sum-exp**
> For a vector $\mathbf{x}$ of $k$ scores, **softmax** gives $k$ positive numbers that add up to 1, and **log-sum-exp** is the logarithm of the sum of the exponentials (Blanchard et al., 2021, Sec. 1).

$$
\mathrm{softmax}(\mathbf{x})_i = \frac{e^{x_i}}{\sum_{j=1}^{k} e^{x_j}}
\qquad
\mathrm{lse}(\mathbf{x}) = \log \sum_{j=1}^{k} e^{x_j}
$$

In words: softmax raises $e$ to each score and divides by the total, so that a larger score gets a larger share. Log-sum-exp is the logarithm of that total. The scores themselves are often called **logits**.

### Conditioning and stability

Two different things can make a result inaccurate.

> **Definition: condition number**
> The **condition number** of a problem says how much the relative change in the output can exceed a small relative change in the input. A problem with a large condition number is **ill-conditioned** (Blanchard et al., 2021, Sec. 2; Goodfellow et al., 2016, Sec. 4.2).

For a function of one number with $f(x) \ne 0$, a derivative gives it:

$$
\kappa(x) = \left\lvert \frac{x f'(x)}{f(x)} \right\rvert
$$

In words: a relative input error is multiplied by about $\kappa$. Subtracting 1 from a number near 1 is ill-conditioned: for $f(x) = x - 1$ at $x = 1.001$, $\kappa$ is about 1001.

Conditioning belongs to the **problem**. **Numerical stability** belongs to the **method**: a stable method does not make the error much worse than the conditioning forces it to be. A stable method cannot repair an ill-conditioned problem, and an unstable method can spoil a well-conditioned one.

## Mathematical foundations

### The shift

Let $m$ be the largest score. Because $e^{x_i} = e^{m} e^{x_i - m}$, the factor $e^m$ can be taken out of the sum:

$$
\log \sum_{j=1}^{k} e^{x_j} = m + \log \sum_{j=1}^{k} e^{x_j - m}
$$

In words: subtract the largest score, do the work, and add it back. In softmax the factor $e^m$ appears above and below the line and cancels:

$$
\mathrm{softmax}(\mathbf{x})_i = \frac{e^{x_i - m}}{\sum_{j=1}^{k} e^{x_j - m}}
$$

After the shift every exponent is 0 or negative, so no exponential can overflow. At least one term is $e^0 = 1$, so the sum is at least 1 and the division is safe. Terms that underflow are tiny next to that 1 (Goodfellow et al., 2016, Sec. 4.1; Blanchard et al., 2021, Sec. 4).

### The logarithm of softmax

A loss often needs $\log \mathrm{softmax}(\mathbf{x})_i$. Computing softmax first can produce 0, whose logarithm does not exist. Use the difference instead:

$$
\log \mathrm{softmax}(\mathbf{x})_i = x_i - \mathrm{lse}(\mathbf{x})
$$

In words: the logarithm of a share is the score minus the logarithm of the total. The gradient of log-sum-exp is softmax (Blanchard et al., 2021, Sec. 1), which gives us something to check below.

### The step of a finite difference

The error of a finite difference has two parts (Baydin et al., 2018, Sec. 2.1):

- the **truncation error**, because $h$ is not zero. It shrinks with $h$: in proportion to $h$ for the forward difference and to $h^2$ for the central one.
- the **rounding error**, because $f(x + h)$ and $f(x - h)$ are stored with about 16 digits. Subtracting two close numbers leaves few correct digits, and dividing by a small $h$ enlarges what is wrong. It grows as $h$ shrinks.

> **Assumption:** The values of $x$, $f$ and its derivatives are all of size about 1, and $u \approx 10^{-16}$ is the relative rounding step. Then the errors are roughly $h + u / h$ for the forward difference and $h^2 + u / h$ for the central one.

The two parts balance near $h \approx \sqrt{u} \approx 10^{-8}$ for the forward difference and near $h \approx u^{1/3} \approx 5 \times 10^{-6}$ for the central one. These are orders of magnitude, not exact best values. When the sizes of $x$ or $f$ are very different from 1, try several values of $h$.

> **Simplification:** We do not derive these orders from the Taylor expansion. Taylor approximation belongs to 03-06 Multivariable calculus.

## Step by step

Compute softmax and log-sum-exp of $(1000, 1001)$ by hand.

**1. Largest score.** $m = 1001$.

**2. Shift.** The scores become $(-1, 0)$.

**3. Exponentials.** $e^{-1} \approx 0.3679$ and $e^{0} = 1$. Their sum is about 1.3679.

**4. Softmax.** $0.3679 / 1.3679 \approx 0.2689$ and $1 / 1.3679 \approx 0.7311$.

**5. Log-sum-exp.** $1001 + \log 1.3679 \approx 1001 + 0.3133 = 1001.3133$.

Only the difference between the two scores mattered for softmax. The same shares come out for $(1, 2)$ and for $(-1000, -999)$.

## Implementation from first principles

Save the three blocks below, in order, in one file `stability.py`. The first block compares the direct formula with the shifted one.

```python
import math


def naive_softmax(values):
    exps = [math.exp(v) for v in values]
    total = 0.0
    for e in exps:
        total = total + e
    return [e / total for e in exps]


def log_sum_exp(values):
    largest = max(values)
    total = 0.0
    for v in values:
        total = total + math.exp(v - largest)  # every exponent is 0 or less
    return largest + math.log(total)


def softmax(values):
    largest = max(values)
    exps = [math.exp(v - largest) for v in values]
    total = 0.0
    for e in exps:
        total = total + e
    return [e / total for e in exps]


def rounded(values):
    return [round(v, 4) for v in values]


print("1e308 * 10 =", 1e308 * 10)
print("exp(-1000) =", math.exp(-1000))

for values in [[1.0, 2.0], [1000.0, 1001.0], [-1000.0, -999.0]]:
    print("values", values)
    try:
        print("  naive  ", rounded(naive_softmax(values)))
    except OverflowError:
        print("  naive   failed: OverflowError")
    except ZeroDivisionError:
        print("  naive   failed: ZeroDivisionError")
    print("  stable ", rounded(softmax(values)))
    print("  log-sum-exp", round(log_sum_exp(values), 4))

logits = [0.0, 1000.0]
print("softmax", softmax(logits))
lse = log_sum_exp(logits)
print("log-softmax", [v - lse for v in logits])
```

**Expected output**

```text
1e308 * 10 = inf
exp(-1000) = 0.0
values [1.0, 2.0]
  naive   [0.2689, 0.7311]
  stable  [0.2689, 0.7311]
  log-sum-exp 2.3133
values [1000.0, 1001.0]
  naive   failed: OverflowError
  stable  [0.2689, 0.7311]
  log-sum-exp 1001.3133
values [-1000.0, -999.0]
  naive   failed: ZeroDivisionError
  stable  [0.2689, 0.7311]
  log-sum-exp -998.6867
softmax [0.0, 1.0]
log-softmax [-1000.0, 0.0]
```

The direct formula works only for the first pair. For large scores `math.exp` raises an error. For very negative scores every exponential is 0, and the division is 0 by 0.

The second block shows cancellation, `math.log1p`, and an ill-conditioned system of two equations.

<!-- ci: continues -->
```python
x = 1e16
print("x + 1 == x:", x + 1 == x)
print("direct   ", math.sqrt(x + 1) - math.sqrt(x))
print("rewritten", 1 / (math.sqrt(x + 1) + math.sqrt(x)))

z = 1e-18
print("log(1 + z) =", math.log(1 + z))
print("log1p(z)   =", math.log1p(z))


def solve_2x2(a, b):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    first = (b[0] * a[1][1] - a[0][1] * b[1]) / det
    second = (a[0][0] * b[1] - b[0] * a[1][0]) / det
    return [first, second]


matrix = [[1.0, 1.0], [1.0, 1.0001]]
for b in [[2.0, 2.0001], [2.0, 2.0002]]:
    print("b", b, "solution", rounded(solve_2x2(matrix, b)))

# eigenvalues of a symmetric 2 x 2 matrix
p, q, r = matrix[0][0], matrix[0][1], matrix[1][1]
middle = (p + r) / 2
half = math.sqrt((p - r) * (p - r) / 4 + q * q)
print("condition number", round((middle + half) / (middle - half)))
```

**Expected output**

```text
x + 1 == x: True
direct    0.0
rewritten 5e-09
log(1 + z) = 0.0
log1p(z)   = 1e-18
b [2.0, 2.0001] solution [1.0, 1.0]
b [2.0, 2.0002] solution [0.0, 2.0]
condition number 40002
```

- $\sqrt{x + 1} - \sqrt{x}$ is well-conditioned here, but the direct way subtracts two equal stored numbers. Multiplying by the sum of the roots gives a formula with no subtraction.
- `math.log1p(z)` computes $\log(1 + z)$ without first rounding $1 + z$ (Python Software Foundation, n.d.).
- The two lines $x_1 + x_2 = 2$ and $x_1 + 1.0001 x_2 = b_2$ are almost parallel. A change of 0.0001 in $b_2$ moves the solution from $(1, 1)$ to $(0, 2)$. This is the problem itself, not the method. For a symmetric matrix like this one, the ratio of the largest to the smallest absolute eigenvalue ([03-03](03-matrix-decompositions.md)) is the condition number (Goodfellow et al., 2016, Sec. 4.2).

The third block measures the error of finite differences for $x^3$ at 1, where the true derivative is 3. Then it checks the gradient of log-sum-exp.

<!-- ci: continues -->
```python
def cube(x):
    return x * x * x


def forward(f, x, h):
    return (f(x + h) - f(x)) / h


def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


# the true derivative of x cubed at 1 is 3
print("h      forward error  central error")
for k in [1, 3, 5, 6, 8, 10, 12, 14]:
    h = float("1e-" + str(k))
    forward_error = abs(forward(cube, 1.0, h) - 3.0)
    central_error = abs(central(cube, 1.0, h) - 3.0)
    print(f"{h:.0e}  {forward_error:.0e}          {central_error:.0e}")


def numerical_gradient(f, point, h):
    gradient = []
    for j in range(len(point)):
        up = list(point)
        down = list(point)
        up[j] = up[j] + h  # only coordinate j changes
        down[j] = down[j] - h
        gradient.append((f(up) - f(down)) / (2 * h))
    return gradient


def max_difference(u, v):
    return max(abs(a - b) for a, b in zip(u, v))


point = [1000.0, 1001.0, 999.0]
formula = softmax(point)  # the gradient of log-sum-exp is softmax
print("formula", rounded(formula))
for h in [1e-1, 1e-5, 1e-12]:
    estimate = numerical_gradient(log_sum_exp, point, h)
    print(f"h {h:.0e} check", max_difference(formula, estimate) < 1e-6)

wrong = [p * 1.001 for p in formula]  # a deliberate mistake
estimate = numerical_gradient(log_sum_exp, point, 1e-5)
print("check of wrong formula", max_difference(wrong, estimate) < 1e-6)
```

**Expected output**

```text
h      forward error  central error
1e-01  3e-01          1e-02
1e-03  3e-03          1e-06
1e-05  3e-05          1e-10
1e-06  3e-06          2e-11
1e-08  4e-09          7e-09
1e-10  2e-07          2e-07
1e-12  3e-04          1e-04
1e-14  2e-03          2e-03
formula [0.2447, 0.6652, 0.09]
h 1e-01 check False
h 1e-05 check True
h 1e-12 check False
check of wrong formula False
```

The forward error is smallest near $h = 10^{-8}$ and the central error near $h = 10^{-6}$, as the estimate suggested. Smaller steps are worse. In the gradient check, the step $10^{-1}$ fails because of truncation and $10^{-12}$ fails because of rounding.

A check compares two calculations at one point, within a chosen tolerance. Passing it is evidence, not a proof.

Some Python in this program may be new.

| Code | Meaning |
|---|---|
| `try:` ... `except OverflowError:` | Run the lines under `try`; if that error happens, run the lines under `except` instead |
| `max(values)` | The largest item |
| `float("1e-" + str(k))` | Build the number $10^{-k}$ from text |
| `f"{h:.0e}"` | Format a number in scientific notation with one digit |
| `inf` | The value a `float` shows for infinity |

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `OverflowError` or `nan` in softmax | Exponentials of large scores | Subtract the largest score first |
| `ValueError` from `math.log` | A probability underflowed to 0 | Compute $x_i - \mathrm{lse}(\mathbf{x})$, not the logarithm of softmax |
| A tiny quantity comes out as 0 | Two almost equal numbers were subtracted, or 1 was added first | Rewrite the formula, or use `math.log1p` |
| A correct gradient fails the check | $h$ is too small or too large | Try $h$ near $10^{-5}$ for values of size 1, and a few other values |
| Results change a lot with tiny changes of the input | The problem is ill-conditioned | Change the problem, for example by rescaling the inputs; a better method alone does not help |
| `inf` or `0.0` appears far from where it was made | Quiet overflow or underflow | Test with `math.isfinite` near the source |

## Summary

- A `float` can overflow, underflow and round. Some failures raise an error and some are silent.
- Subtracting the largest score makes softmax and log-sum-exp safe without changing their values.
- Compute the logarithm of softmax as score minus log-sum-exp.
- Conditioning is a property of the problem, stability of the method.
- A finite difference has a truncation error and a rounding error, so a moderate step is best.

## Exercises

1. ★ What happens in Python with `math.exp(1000)`, `math.exp(-1000)` and `math.log(0.0)`?
2. ★★ Compute by hand the softmax and the log-sum-exp of $(-1000, -1000)$.
3. ★★ Show that adding the same number $c$ to every score does not change softmax. What happens to log-sum-exp?
4. ★★ Find the condition number of $f(x) = x - 1$ at $x = 1.0001$. What does it mean for an input with a relative error of $10^{-6}$?
5. ★★ For $x$ close to 0, the formula $(\sqrt{1 + x} - 1) / x$ subtracts two close numbers. Find an equal formula without that subtraction.
6. ★★★ The cross-entropy loss of one example is $-\log \mathrm{softmax}(\mathbf{x})_c$, where $c$ is the correct class (classes are numbered from 0). Add a function `cross_entropy(logits, correct)` to `stability.py` that never takes the logarithm of a probability. Try it on the logits $(0, 1000)$ with $c = 0$ and compare it with the direct formula.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The first raises `OverflowError`. The second returns `0.0` without any message. The third raises `ValueError`.

</details>

<details markdown="1">
<summary>Solution 2</summary>

The largest score is −1000, so the shifted scores are $(0, 0)$ and their exponentials add to 2. Softmax is $(0.5, 0.5)$ and log-sum-exp is $-1000 + \log 2 \approx -999.3069$.

</details>

<details markdown="1">
<summary>Solution 3</summary>

Every exponential gets the same factor: $e^{x_i + c} = e^{c} e^{x_i}$. It cancels between the top and the bottom, so softmax is unchanged. In log-sum-exp it does not cancel: $\mathrm{lse}(\mathbf{x} + c) = c + \mathrm{lse}(\mathbf{x})$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

$\kappa = \lvert x \times 1 / (x - 1) \rvert = 1.0001 / 0.0001 = 10001$. A relative input error of $10^{-6}$ can become a relative output error of about $10^{-2}$, so only about two digits can be trusted.

</details>

<details markdown="1">
<summary>Solution 5</summary>

Multiply above and below by $\sqrt{1 + x} + 1$. The top becomes $(1 + x) - 1 = x$, which cancels with the $x$ below, so the result is $1 / (\sqrt{1 + x} + 1)$.

</details>

<details markdown="1">
<summary>Solution 6</summary>

The loss is $-(x_c - \mathrm{lse}(\mathbf{x})) = \mathrm{lse}(\mathbf{x}) - x_c$. Add these lines to the end of `stability.py`:

<!-- ci: continues -->
```python
def cross_entropy(logits, correct):
    return log_sum_exp(logits) - logits[correct]


probability = softmax([0.0, 1000.0])[0]
print("probability of class 0:", probability)
try:
    print("direct", -math.log(probability))
except ValueError:
    print("direct formula failed: ValueError")
print("from logits", cross_entropy([0.0, 1000.0], 0))
```

**Expected output**

```text
probability of class 0: 0.0
direct formula failed: ValueError
from logits 1000.0
```

The true probability of class 0 is $e^{-1000}$ (to many digits). It underflows to 0, so the direct formula fails. The other formula returns 1000.

</details>

## References

- Baydin, A. G., Pearlmutter, B. A., Radul, A. A., and Siskind, J. M. (2018). Automatic differentiation in machine learning: A survey. *Journal of Machine Learning Research, 18*(153), 1–43. https://jmlr.org/papers/v18/17-468.html
  - Supports: truncation and rounding error of finite differences as the step changes, and the order of the central difference (Sec. 2.1, Eqs. 1–2, Fig. 3).
- Blanchard, P., Higham, D. J., and Higham, N. J. (2021). Accurately computing the log-sum-exp and softmax functions. *IMA Journal of Numerical Analysis, 41*(4), 2311–2330. https://doi.org/10.1093/imanum/draa038 · open version (MIMS EPrint 2019.16): https://eprints.maths.manchester.ac.uk/2728/1/paper.pdf
  - Supports: definitions of log-sum-exp and softmax and the gradient relation (Sec. 1); number-format limits and overflow thresholds (Tables 1.1 and 1.2); condition numbers (Sec. 2); the shifted algorithm (Sec. 4). Locators refer to the open version.
- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html))
  - Supports: rounding, underflow, overflow and the stabilized softmax (Sec. 4.1); conditioning and the eigenvalue ratio (Sec. 4.2).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: math — Mathematical functions*. https://docs.python.org/3.14/library/math.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261208010048/https://docs.python.org/3.14/library/math.html))
  - Supports: `log1p` (entry `math.log1p`) and `OverflowError` for results that overflow, such as `exp(1000.0)`.

## Related chapters

- [01-02 Number representation](../01-computing/02-number-representation.md)
- [03-01 Notation and functions](01-notation-and-functions.md)
- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)
- 03-09 Information theory
- [03-11 Optimization](11-optimization.md)

← 03-09 Information theory · [Part 03](README.md) · [03-11 Optimization →](11-optimization.md)
