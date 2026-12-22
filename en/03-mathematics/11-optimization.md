# Optimization

[한국어](../../ko/03-mathematics/11-optimization.md) · **English**

[← 03-10 Numerical stability](10-numerical-stability.md) · [Part 03](README.md) · 04-01 Data collection →

## Learning objectives

After this chapter you will be able to:

- say what it means for a function to be convex, smooth and strongly convex
- predict from the learning rate whether gradient descent on a simple quadratic function converges or diverges
- implement gradient descent, momentum and stochastic gradient descent (SGD) in standard-library Python
- read a claim about convergence together with its assumptions

## Prerequisites

- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)

This chapter returns to the line fitted in [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md). The code uses the Python of [02-01](../02-programming/01-python-basics.md) and [02-02](../02-programming/02-python-data-structures.md).

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes within seconds | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

**Optimization** means finding the input at which a function is smallest. Training a model is an optimization: the input is the list of parameters and the function is the loss.

In [00-03](../00-orientation/03-first-learning-algorithm.md) gradient descent with learning rate 0.1 found the best line. Would 0.2 have been faster? It would have failed completely. This chapter shows where the boundary is and what it depends on.

Picture a ball in a valley. If the valley is a single bowl, walking downhill leads to the bottom. If it has several hollows, where you end up depends on where you start. If the bowl is very narrow in one direction and very flat in another, short steps are safe but slow.

## Key terms

- convex function
- smoothness
- strong convexity
- convergence
- stochastic gradient descent (SGD)
- minibatch
- momentum

## Concepts and definitions

We want to minimize a function $f$ of a vector $\mathbf{x}$. Write $\mathbf{x}^{\ast}$ for a point where $f$ is smallest. **Gradient descent** ([03-05](05-derivatives-and-gradients.md)) repeats, with learning rate (step size) $\gamma > 0$,

$$
\mathbf{x}_{t+1} = \mathbf{x}_t - \gamma \nabla f(\mathbf{x}_t)
$$

In words: the next point is the current one minus the step size times the gradient. The number $\gamma$ plays the role of $\eta$ in 00-03.

> **Definition: convergence**
> A sequence of points **converges** to $\mathbf{x}^{\ast}$ if the distance to $\mathbf{x}^{\ast}$ gets and stays as small as you like. It **diverges** here if it moves away without bound.

> **Definition: convex function**
> $f$ is **convex** if for all points $\mathbf{x}$, $\mathbf{y}$ and every $s$ between 0 and 1, $f(s \mathbf{x} + (1 - s) \mathbf{y}) \le s f(\mathbf{x}) + (1 - s) f(\mathbf{y})$ (Boyd and Vandenberghe, 2004, Sec. 3.1.1; Garrigos and Gower, 2024, Def. 2.7).

In words: the straight line between two points on the graph never goes below the graph. In a convex problem, every local minimum is also a global minimum (Boyd and Vandenberghe, 2004, Sec. 4.2.2). A convex function may still have many minimizers or none.

> **Definition: smoothness and strong convexity**
> A differentiable $f$ is **$L$-smooth** if $\lVert \nabla f(\mathbf{x}) - \nabla f(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$ for all $\mathbf{x}$, $\mathbf{y}$. It is **$\mu$-strongly convex**, with $\mu > 0$, if $f(\mathbf{x}) - \frac{\mu}{2} \lVert \mathbf{x} \rVert^2$ is convex (Garrigos and Gower, 2024, Def. 2.24 and Lemma 2.12).

In words: smooth means the gradient cannot change faster than $L$; strongly convex means the function curves upward at least as much as a bowl of curvature $\mu$. For a function of one number with a second derivative, this says $\mu \le f''(x) \le L$. For several variables, the second partial derivatives form a matrix, the **Hessian**, and its eigenvalues ([03-03](03-matrix-decompositions.md)) lie between $\mu$ and $L$ (Boyd and Vandenberghe, 2004, Sec. 9.1.2; Garrigos and Gower, 2024, Lemmas 2.15 and 2.26).

> **Simplification:** We use the Hessian only as a table of curvatures. It is developed in 03-06 Multivariable calculus.

The ratio $L / \mu$ is the **condition number** of the problem ([03-10](10-numerical-stability.md)). A large ratio means a long narrow valley (Goodfellow et al., 2016, Sec. 4.3.1).

## Mathematical foundations

### One variable: why the step size has a limit

Take $f(x) = \frac{a}{2} x^2$ with $a > 0$. Its gradient is $a x$, so one step is

$$
x_{t+1} = x_t - \gamma a x_t = (1 - \gamma a) x_t
$$

In words: every step multiplies the distance from the minimum by the same factor. The points converge to 0 from every start exactly when $\lvert 1 - \gamma a \rvert < 1$, that is, when $0 < \gamma < 2 / a$.

| Step size | Factor $1 - \gamma a$ | Behavior |
|---|---|---|
| $\gamma < 1 / a$ | between 0 and 1 | approaches from one side |
| $\gamma = 1 / a$ | 0 | arrives in one step |
| $1 / a < \gamma < 2 / a$ | between −1 and 0 | jumps over the minimum, but gets closer |
| $\gamma = 2 / a$ | −1 | jumps back and forth forever |
| $\gamma > 2 / a$ | below −1 | diverges |

A quadratic function of several variables with a positive Hessian splits into such directions, one for each eigenvalue. All of them must converge, so the largest eigenvalue $L$ sets the limit $\gamma < 2 / L$. The smallest eigenvalue $\mu$ is the slowest direction. This exact rule is for **quadratic** functions.

### Two convergence theorems for gradient descent

For more general functions there are guarantees under stated assumptions. Both need $f$ to be $L$-smooth, a minimizer $\mathbf{x}^{\ast}$ to exist and $0 < \gamma \le 1 / L$ (Garrigos and Gower, 2024, Theorems 3.4 and 3.6).

If $f$ is **convex**:

$$
f(\mathbf{x}_t) - f(\mathbf{x}^{\ast}) \le \frac{\lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2}{2 \gamma t}
$$

In words: the excess over the minimum value shrinks at least as fast as $1 / t$.

If $f$ is also **$\mu$-strongly convex**:

$$
\lVert \mathbf{x}_t - \mathbf{x}^{\ast} \rVert^2 \le (1 - \gamma \mu)^t \lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2
$$

In words: the squared distance shrinks by at least the same factor at every step.

These are **sufficient** conditions. A step size above $1 / L$ may still work, as it does for quadratic functions up to $2 / L$. Without convexity, gradient descent may stop at a local minimum or another flat point, and these two bounds do not apply.

### The loss of 00-03

The training data are $(1, 0)$ and $(3, 2)$. The loss is the mean squared error of $\hat{y} = wx + b$. It is a quadratic function of $(w, b)$ with the constant Hessian

$$
\mathbf{H} = \begin{bmatrix}
10 & 4 \\
4 & 2
\end{bmatrix}
$$

In words: the loss curves strongly in one direction and weakly in another. The eigenvalues are $L \approx 11.66$ and $\mu \approx 0.343$, a condition number of about 34. So the boundary is $2 / L \approx 0.172$. The learning rate 0.1 of 00-03 is inside it, although above $1 / L \approx 0.086$. The rate 0.2 is outside.

### Stochastic gradient descent

A training loss is an average over $n$ examples, $f = \frac{1}{n} \sum_{i=1}^{n} f_i$. The full gradient reads all $n$ of them for one step. **Stochastic gradient descent** picks an example $i$ at random and uses its gradient alone:

$$
\mathbf{x}_{t+1} = \mathbf{x}_t - \gamma_t \nabla f_i(\mathbf{x}_t)
$$

In words: step against the gradient of one randomly chosen example. Averaged over the choice of $i$, this gradient is the full gradient, but a single step can point elsewhere. Using a few examples at a time, a **minibatch**, reduces the noise (Goodfellow et al., 2016, Sec. 8.3.1).

The guarantee changes accordingly. Assume that each $f_i$ is convex and $L_i$-smooth, $L_{\max}$ is the largest $L_i$, $f$ is $\mu$-strongly convex, $i$ is chosen uniformly and independently at each step, and the step size is constant with $0 < \gamma < 1 / (2 L_{\max})$. Then (Garrigos and Gower, 2024, Theorem 5.8)

$$
\mathbb{E} \lVert \mathbf{x}_t - \mathbf{x}^{\ast} \rVert^2 \le (1 - \gamma \mu)^t \lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2 + \frac{2 \gamma}{\mu} \sigma^2
$$

where $\sigma^2$ is the average of $\lVert \nabla f_i(\mathbf{x}^{\ast}) \rVert^2$. In words: on average over the random choices, the error shrinks down to a floor that does not vanish with more steps. A smaller $\gamma$ lowers the floor and slows the approach. If every example is fitted exactly at $\mathbf{x}^{\ast}$, then $\sigma = 0$ and there is no floor.

To go further with noisy data, the step size can be decreased over time. A classical sufficient condition, under further assumptions on $f$, is that the step sizes $\gamma_t$ add up to infinity while their squares add up to a finite number (Goodfellow et al., 2016, Eqs. 8.12 and 8.13).

### Momentum

**Momentum** keeps a velocity $\mathbf{v}$ that collects past gradients (Goodfellow et al., 2016, Sec. 8.3.2, Eqs. 8.15 and 8.16):

$$
\mathbf{v} \leftarrow \beta \mathbf{v} - \gamma \nabla f(\mathbf{x})
\qquad
\mathbf{x} \leftarrow \mathbf{x} + \mathbf{v}
$$

In words: keep a fraction $\beta$, from 0 up to but not including 1, of the previous movement and add the new gradient step. With $\beta = 0$ this is gradient descent. In a narrow valley the back-and-forth parts of successive gradients partly cancel, while the parts along the valley add up.

> **Simplification:** We give no convergence theorem for momentum. The theorems above do not cover it; results with their own assumptions and parameter rules are in Garrigos and Gower (2024, Ch. 7).

## Step by step

Follow the slowest and the fastest direction of the 00-03 loss with $\gamma = 0.1$.

**1. Factors.** $1 - 0.1 \times 11.66 = -0.166$ and $1 - 0.1 \times 0.343 = 0.966$.

**2. Fast direction.** The distance is multiplied by −0.166: it changes sign and almost disappears within a few steps.

**3. Slow direction.** The distance is multiplied by 0.966: after 50 steps about $0.966^{50} \approx 0.18$ of it is left.

**4. Meaning.** The slow direction decides how long training takes.

**5. With** $\gamma = 0.2$ the fast factor is $1 - 0.2 \times 11.66 = -1.33$. The distance in that direction grows by a third at every step.

## Implementation from first principles

Save the four blocks below, in order, in one file `optimization.py`. The first runs gradient descent on the 00-03 data with several learning rates and compares a run with the strong-convexity bound.

```python
import math

# the two points of chapter 00-03
train = [(1.0, 0.0), (3.0, 2.0)]


def loss(w, b, examples):
    total = 0.0
    for x, y in examples:
        error = w * x + b - y
        total = total + error * error
    return total / len(examples)


def gradient(w, b, examples):
    total_w = 0.0
    total_b = 0.0
    for x, y in examples:
        error = w * x + b - y
        total_w = total_w + 2.0 * error * x
        total_b = total_b + 2.0 * error
    return total_w / len(examples), total_b / len(examples)


def curvatures(examples):
    n = len(examples)
    a = 0.0  # second derivative in w
    c = 0.0  # mixed second derivative
    for x, y in examples:
        a = a + 2.0 * x * x / n
        c = c + 2.0 * x / n
    d = 2.0  # second derivative in b
    middle = (a + d) / 2
    half = math.sqrt((a - d) * (a - d) / 4 + c * c)
    return middle - half, middle + half


def gradient_descent(examples, rate, steps, beta=0.0):
    w = 0.0
    b = 0.0
    vw = 0.0  # velocity, used by momentum
    vb = 0.0
    history = [loss(w, b, examples)]
    for step in range(steps):
        gw, gb = gradient(w, b, examples)
        vw = beta * vw - rate * gw
        vb = beta * vb - rate * gb
        w = w + vw
        b = b + vb
        history.append(loss(w, b, examples))
    return w, b, history


mu, smoothness = curvatures(train)
print("mu", round(mu, 4), "L", round(smoothness, 4))
print("condition number", round(smoothness / mu, 2))
print("1/L", round(1 / smoothness, 4), "2/L", round(2 / smoothness, 4))

for rate in [0.01, 0.08, 0.1, 0.17, 0.2]:
    w, b, history = gradient_descent(train, rate, 50)
    print(f"rate {rate}: loss after 1, 10, 50 steps:",
          f"{history[1]:.2e} {history[10]:.2e} {history[50]:.2e}")

# compare with the bound for strongly convex and smooth functions; rate <= 1/L
for steps in [10, 50, 500]:
    w, b, history = gradient_descent(train, 0.08, steps)
    squared = (w - 1.0) * (w - 1.0) + (b + 1.0) * (b + 1.0)
    bound = (1 - 0.08 * mu) ** steps * 2.0  # 2.0: squared distance at the start
    print(f"steps {steps}: squared distance {squared:.2e} bound {bound:.2e}")
```

**Expected output**

```text
mu 0.3431 L 11.6569
condition number 33.97
1/L 0.0858 2/L 0.1716
rate 0.01: loss after 1, 10, 50 steps: 1.62e+00 4.17e-01 2.08e-01
rate 0.08: loss after 1, 10, 50 steps: 2.85e-01 1.68e-01 1.81e-02
rate 0.1: loss after 1, 10, 50 steps: 3.20e-01 1.46e-01 8.92e-03
rate 0.17: loss after 1, 10, 50 steps: 1.90e+00 1.27e+00 2.69e-01
rate 0.2: loss after 1, 10, 50 steps: 3.28e+00 5.23e+02 4.59e+12
steps 10: squared distance 9.78e-01 bound 1.51e+00
steps 50: squared distance 1.06e-01 bound 4.97e-01
steps 500: squared distance 1.39e-12 bound 1.81e-06
```

- Up to 0.17 the loss goes down. At 0.17 it goes down slowly, because the fast factor is close to −1.
- At 0.2 the loss grows. The first value, 3.28, is the one found in exercise 4 of 00-03. If the loop went on long enough, the numbers would overflow ([03-10](10-numerical-stability.md)).
- For rate 0.08, which is at most $1 / L$, the squared distance stays below the bound. The bound is often far from tight.

The second block shows a function that is not convex, $x^4 - 3x^2 + x$.

<!-- ci: continues -->
```python
# a function that is not convex: the start decides where we end up
def wavy(x):
    return x * x * x * x - 3 * x * x + x


def wavy_slope(x):
    return 4 * x * x * x - 6 * x + 1


for start in [-2.0, 2.0]:
    x = start
    for step in range(200):
        x = x - 0.02 * wavy_slope(x)
    print("start", start, "end", round(x, 4), "value", round(wavy(x), 4))
```

**Expected output**

```text
start -2.0 end -1.3008 value -3.5139
start 2.0 end 1.1309 value -1.0702
```

Both runs stop where the slope is zero, but at different points. Only the first has the lower value. The second is a local minimum.

The third block adds momentum.

<!-- ci: continues -->
```python
# momentum against plain gradient descent, same rate
for beta in [0.0, 0.5, 0.7]:
    w, b, history = gradient_descent(train, 0.08, 500, beta)
    first = None
    for step, value in enumerate(history):
        if value < 1e-6:
            first = step
            break
    print("beta", beta, "first step with loss below 1e-6:", first)
```

**Expected output**

```text
beta 0.0 first step with loss below 1e-6: 227
beta 0.5 first step with loss below 1e-6: 106
beta 0.7 first step with loss below 1e-6: 46
```

Here momentum needs fewer steps. This is an observation about this function and these values of $\beta$, not a general promise: a poor $\beta$ or step size can make momentum slower or unstable.

The last block runs SGD. It uses `random.seed` to fix the sequence and only `random.random()` to choose examples. Python promises that `random()` gives the same sequence for the same seed in later versions (Python Software Foundation, n.d.). The second data set is the four training points of exercise 6 in 00-03, which do not lie on one line.

<!-- ci: continues -->
```python
import random

noisy = [(0.0, 1.0), (1.0, 3.0), (2.0, 4.0), (3.0, 6.0)]  # not on one line
best_w, best_b = 1.6, 1.1  # least-squares line of these four points


def sgd(examples, rate, steps, decay=0.0, seed=0):
    random.seed(seed)
    w = 0.0
    b = 0.0
    for t in range(steps):
        i = int(random.random() * len(examples))  # one example at random
        gw, gb = gradient(w, b, [examples[i]])
        step_size = rate / (1 + decay * t)
        w = w - step_size * gw
        b = b - step_size * gb
    return w, b


def distance(w, b, target_w, target_b):
    return math.sqrt((w - target_w) * (w - target_w) + (b - target_b) * (b - target_b))


print("first five indices", end="")
random.seed(0)
for k in range(5):
    print("", int(random.random() * 4), end="")
print()

for name, examples, target in [("exact fit", train, (1.0, -1.0)),
                               ("noisy", noisy, (best_w, best_b))]:
    for steps in [200, 2000, 20000]:
        w, b = sgd(examples, 0.02, steps)
        print(name, "steps", steps, f"distance {distance(w, b, *target):.1e}")

for steps in [200, 2000, 20000]:
    w, b = sgd(noisy, 0.02, steps, decay=0.01)
    print("noisy, decaying rate, steps", steps,
          f"distance {distance(w, b, best_w, best_b):.1e}")
```

**Expected output**

```text
first five indices 3 3 1 1 2
exact fit steps 200 distance 3.5e-01
exact fit steps 2000 distance 1.3e-06
exact fit steps 20000 distance 2.4e-15
noisy steps 200 distance 3.4e-02
noisy steps 2000 distance 6.7e-03
noisy steps 20000 distance 6.0e-02
noisy, decaying rate, steps 200 distance 1.3e-01
noisy, decaying rate, steps 2000 distance 1.2e-02
noisy, decaying rate, steps 20000 distance 4.4e-03
```

- On the exact fit, $\sigma = 0$: SGD with a constant rate keeps approaching the answer.
- On the noisy data with a constant rate, more steps do not reliably bring the point closer. It keeps jumping within a region around the answer.
- With a decreasing rate the distance falls as the steps grow, in this run.

These are single runs with one seed. The theorem speaks about the average over all random choices, so one run can be above or below it.

Some Python in this program may be new.

| Code | Meaning |
|---|---|
| `beta=0.0` | The value used when the caller gives none |
| `history.append(...)` | Add an item to the end of a list |
| `enumerate(history)` | Walk a list with the position of each item |
| `random.random()` | A number from 0 up to but not including 1 |
| `int(... * len(examples))` | Cut off the fraction, which gives an index |
| `*target` | Pass the items of `target` as separate arguments |
| `end=""` | `print` does not start a new line |

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| The loss grows or becomes `inf` or `nan` | Step size too large | Reduce it; try a factor of 10 smaller |
| Training is very slow | Step size too small, or an ill-conditioned problem | Try a larger step, rescale the inputs, or use momentum |
| SGD loss stops falling and jitters | Noise floor of a constant step size | Decrease the step size over time, or use a larger minibatch |
| Two runs give different results | The seed is not fixed, or the start differs | Set the seed; record it |
| "Gradient descent finds the global minimum" | Convexity was assumed silently | State whether the function is convex |
| A theorem seems violated | An assumption does not hold, or an average bound was compared with one run | Check each assumption |

## Summary

- Convexity makes every local minimum global. Smoothness limits how fast the gradient changes; strong convexity gives a minimum amount of curvature.
- On a quadratic function, gradient descent converges exactly when $0 < \gamma < 2 / L$ (with all curvatures positive).
- The condition number $L / \mu$ explains slow progress.
- SGD uses random examples. With a constant step and noisy data it reaches only a neighborhood of the minimum.
- Momentum reuses past steps; it helped on the example here.
- A convergence claim is only as good as its assumptions.

## Exercises

1. ★ Which of these functions of one number are convex: $x^2$, $\lvert x \rvert$, $-x^2$, $x^4 - 3x^2 + x$?
2. ★★ For $f(x) = 2x^2$, what does gradient descent do with $\gamma$ equal to 0.1, 0.25, 0.5 and 0.6?
3. ★★ For the training points $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 6)$ the Hessian of the mean squared error has rows $(7, 3)$ and $(3, 2)$. Find $L$, $\mu$ and the largest learning rate below which gradient descent converges.
4. ★★ On the 00-03 data, take two momentum steps by hand from $(w, b) = (0, 0)$ with $\gamma = 0.08$ and $\beta = 0.5$. The velocity starts at 0.
5. ★★ A convex, $L$-smooth function has $\lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2 = 2$. With $\gamma = 0.08 \le 1 / L$, how many steps does the theorem need to guarantee an excess of at most 0.01?
6. ★★★ Add to `optimization.py` a function that runs SGD on the noisy data with seeds 0 to 19 and returns the average squared distance to $(1.6, 1.1)$. Compare rates 0.02 and 0.005 after 2000 and 8000 steps. What do you see?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

$x^2$ and $\lvert x \rvert$ are convex ($\lvert x \rvert$ is not smooth at 0). $-x^2$ curves downward. $x^4 - 3x^2 + x$ has the second derivative $12x^2 - 6$, which is negative near 0, so it is not convex.

</details>

<details markdown="1">
<summary>Solution 2</summary>

The gradient is $4x$, so each step multiplies $x$ by $1 - 4\gamma$: 0.6 (converges), 0 (arrives in one step), −1 (jumps between two points) and −1.4 (diverges).

</details>

<details markdown="1">
<summary>Solution 3</summary>

The eigenvalues $\lambda$ solve $\lambda^2 - 9 \lambda + 5 = 0$, so $\lambda = (9 \pm \sqrt{61}) / 2$. Then $L \approx 8.41$, $\mu \approx 0.59$ and the boundary is $2 / L \approx 0.24$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

At $(0, 0)$ the gradient is $(-6, -2)$, so $\mathbf{v} = (0.48, 0.16)$ and the point is $(0.48, 0.16)$. The errors there are 0.64 and −0.4, so the gradient is $(-0.56, 0.24)$. Then $\mathbf{v} = 0.5 (0.48, 0.16) - 0.08 (-0.56, 0.24) = (0.2848, 0.0608)$ and the point is $(0.7648, 0.2208)$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The bound is $2 / (2 \times 0.08 \times t) \le 0.01$, so $t \ge 1250$. This is a guarantee; the actual number of steps needed can be much smaller.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Add these lines to the end of `optimization.py`:

<!-- ci: continues -->
```python
def mean_squared_distance(rate, steps, seeds):
    total = 0.0
    for seed in range(seeds):
        w, b = sgd(noisy, rate, steps, seed=seed)
        total = total + distance(w, b, best_w, best_b) * distance(w, b, best_w, best_b)
    return total / seeds


for rate in [0.02, 0.005]:
    for steps in [2000, 8000]:
        value = mean_squared_distance(rate, steps, 20)
        print("rate", rate, "steps", steps, f"mean squared distance {value:.1e}")
```

**Expected output**

```text
rate 0.02 steps 2000 mean squared distance 1.2e-03
rate 0.02 steps 8000 mean squared distance 1.1e-03
rate 0.005 steps 2000 mean squared distance 4.0e-04
rate 0.005 steps 8000 mean squared distance 2.6e-04
```

Going from 2000 to 8000 steps changes little at rate 0.02: the floor has been reached. The smaller rate reaches a lower error, as the factor $\gamma$ in the theorem suggests.

</details>

## References

- Boyd, S., and Vandenberghe, L. (2004). *Convex optimization*. Cambridge University Press. https://doi.org/10.1017/CBO9780511804441 · https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf
  - Supports: definition of convex functions and second-order conditions (Secs. 3.1.1 and 3.1.4); local minima of convex problems are global (Sec. 4.2.2); strong convexity (Sec. 9.1.2).
- Garrigos, G., and Gower, R. M. (2024). Handbook of convergence theorems for (stochastic) gradient methods (preprint). arXiv:2301.11235v3. https://arxiv.org/abs/2301.11235v3
  - Supports: convexity, strong convexity and smoothness (Def. 2.7, Lemmas 2.12, 2.15 and 2.26, Def. 2.24); gradient descent theorems (Theorems 3.4 and 3.6); SGD with a constant step size (Theorem 5.8); momentum results (Ch. 7).
- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html)) · https://www.deeplearningbook.org/contents/optimization.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261121041640/https://www.deeplearningbook.org/contents/optimization.html))
  - Supports: the condition number of the Hessian and slow progress of gradient descent (Sec. 4.3.1); SGD, minibatches and decreasing step sizes (Sec. 8.3.1); momentum (Sec. 8.3.2).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: random — Generate pseudo-random numbers*. https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: `random()` keeps producing the same sequence for the same seed (section "Notes on Reproducibility").

## Related chapters

- [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md)
- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)
- [03-10 Numerical stability](10-numerical-stability.md)
- 05-02 Linear regression
- 06-05 Optimizers

[← 03-10 Numerical stability](10-numerical-stability.md) · [Part 03](README.md) · 04-01 Data collection →
