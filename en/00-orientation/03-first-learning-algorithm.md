# A first learning algorithm

[한국어](../../ko/00-orientation/03-first-learning-algorithm.md) · **English**

[← 00-02](02-how-machines-learn.md) · [Part index](README.md) · [00-04 The AI landscape →](04-ai-landscape.md)

## Learning objectives

After this chapter you will be able to:

- compute the prediction and the mean squared error (MSE) of a line $\hat{y} = wx + b$ by hand
- carry out one step of gradient descent by hand with a given update rule
- check a gradient against a finite difference
- write gradient descent for a line in standard-library Python and explain each line
- compare the fitted line with the baseline from 00-02 on the same held-out data, and report the result whichever wins

## Prerequisites

- [00-02 How does a machine learn?](02-how-machines-learn.md)

The only mathematics is arithmetic. The formulas for the update rule are given here without a calculus derivation.

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 30 minutes of reading (an estimate). The program runs in well under a second | Nothing: the program downloads nothing |

Use the Python setup from [00-02](02-how-machines-learn.md#set-up-open-a-terminal-and-check-python). Make a folder for this chapter in the same way, with `mkdir frilai-00-03` and then `cd frilai-00-03`.

## Motivation and intuition

In 00-02 the model ignored its input, and "learning" meant trying three numbers. A line uses the input:

$$
\hat{y} = wx + b
$$

In words: multiply the input by $w$, then add $b$. The number $w$ says how steeply the prediction rises when $x$ grows. The number $b$ is the prediction at $x = 0$.

Now there are two numbers to choose, and each can take very many values, so we cannot try them all. Instead we start with a guess and improve it in small steps. At each step we ask: if $w$ were a little larger, would the loss go up or down? We ask the same about $b$. Then we move both numbers in the direction that lowers the loss.

Think of walking downhill in thick fog. You cannot see the bottom of the valley, but you can feel which way the ground slopes under your feet.

## Key terms

- parameter
- weight
- bias
- gradient
- gradient descent (GD)
- learning rate
- update rule
- finite difference

## Concepts and definitions

> **Definition: parameter, weight and bias**
> A parameter is a number inside a model that training adjusts. In the model $\hat{y} = wx + b$, the parameter $w$ that multiplies the input is the weight, and the parameter $b$ that is added is the bias. This "bias" is only the name of a number; it does not mean social unfairness.

> **Definition: gradient**
> The gradient of the loss is the list of its slopes, one for each parameter. Each slope says how fast the loss changes when that parameter alone changes a little (Goodfellow et al., 2016). Here it has two entries: one for $w$ and one for $b$.

> **Definition: gradient descent and learning rate**
> Gradient descent (GD) repeatedly changes the parameters by a small step in the direction opposite to the gradient. The learning rate, a positive number written $\eta$ ("eta"), sets the size of the step (Goodfellow et al., 2016; James et al., 2023).

> **Definition: finite difference**
> A finite difference estimates a slope by changing a number by a small amount $h$ and measuring how much the result changes (Goodfellow et al., 2016).

### The data and the baseline

The data, the held-out examples and the baseline are exactly those of [00-02](02-how-machines-learn.md#the-data-for-this-chapter). They are made up for teaching.

| Set | Example | Input $x$ | Label $y$ |
|---|---|---|---|
| Training | 1 | 1.0 | 0.0 |
| Training | 2 | 3.0 | 2.0 |
| Held-out | 1 | 1.5 | 0.0 |
| Held-out | 2 | 2.5 | 0.0 |

The rules, fixed before the program runs:

- **Model:** $\hat{y} = wx + b$, starting from $w = 0$ and $b = 0$.
- **Training:** 500 steps of gradient descent with learning rate 0.1, on the training data only.
- **Baseline:** always predict 0.0.
- **Evaluation:** score the fitted line and the baseline on the same two held-out examples.

## Mathematical foundations

### The loss

The loss is the MSE from 00-02 (James et al., 2023). The prediction for example $i$ is now $\hat{y}^{(i)} = w x^{(i)} + b$, so the loss depends on $w$ and $b$:

$$
\mathcal{L}(w, b) = \frac{1}{n} \sum_{i=1}^{n} \left( w x^{(i)} + b - y^{(i)} \right)^2
$$

In words: for each example, take the line's prediction minus the label and square it; then average.

### The update rule

> **Simplification:** We state the two slopes as given formulas. We leave out why they are correct (this needs calculus), how to choose the learning rate, and when the steps are guaranteed to approach the best values. The full derivation is in chapter 05-02 (linear regression).

$$
\frac{\partial \mathcal{L}}{\partial w} = \frac{2}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right) x^{(i)}
\qquad
\frac{\partial \mathcal{L}}{\partial b} = \frac{2}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right)
$$

In words: read $\partial \mathcal{L} / \partial w$ as the slope of the loss with respect to $w$. For $w$, multiply each error by its input, add these up, and multiply by 2 divided by the number of examples. For $b$, do the same without the input.

One step then updates both parameters (James et al., 2023):

$$
w \leftarrow w - \eta \frac{\partial \mathcal{L}}{\partial w}
\qquad
b \leftarrow b - \eta \frac{\partial \mathcal{L}}{\partial b}
$$

In words: the arrow means "replace with". Subtract the learning rate times the slope from each parameter. A positive slope means the loss rises as the parameter grows, so the parameter goes down. A negative slope moves it up. Compute both slopes from the old values before changing either parameter.

A step that is small enough does not increase the loss, but a step that is too large can (Goodfellow et al., 2016; James et al., 2023).

### The finite-difference check

A wrong formula can be hard to notice, so we check it against a second calculation that uses only the loss itself. For the weight:

$$
\frac{\partial \mathcal{L}}{\partial w} \approx \frac{\mathcal{L}(w + h, b) - \mathcal{L}(w - h, b)}{2h}
$$

In words: compute the loss with $w$ slightly larger and slightly smaller, subtract, and divide by the distance between the two values of $w$. The same is done for $b$. This "centered" form is more accurate than changing $w$ on one side only (Goodfellow et al., 2016).

For this particular loss there is more to say. $\mathcal{L}$ is a square in $w$, so $\mathcal{L}(w \pm h, b) = \mathcal{L}(w, b) \pm h s + h^2 a$, where $s$ is the slope and $a$ is the average of the squared inputs. Subtracting the two cancels everything except $2hs$. So the centered difference equals the slope exactly in exact arithmetic. In a computer a small rounding error remains, because $h$ must not be so small that it is lost in rounding (Goodfellow et al., 2016). The program therefore accepts a gap smaller than 0.000001.

## Step by step

**1. Start.** With $w = 0$ and $b = 0$ every prediction is 0. The errors (prediction minus label) on the training data are 0 and −2.

| $x$ | $y$ | Prediction | Error | Error × $x$ |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | −2 | −6 |

The training MSE is (0 + 4) / 2 = 2.

**2. Slopes.** There are $n = 2$ examples, so 2 / $n$ = 1.

- Slope for $w$: 1 × (0 + (−6)) = −6
- Slope for $b$: 1 × (0 + (−2)) = −2

**3. Update.** With $\eta = 0.1$:

- $w$ = 0 − 0.1 × (−6) = 0.6
- $b$ = 0 − 0.1 × (−2) = 0.2

**4. New loss.** The predictions are 0.8 and 2.0, the errors are 0.8 and 0, and the training MSE is (0.64 + 0) / 2 = 0.32. It went down from 2.

**5. Repeat.** Each further step does the same with the new $w$ and $b$. The program does this 500 times.

**6. Where the steps are heading.** Two points with different inputs lie on exactly one line. Through (1, 0) and (3, 2) that line has $w = 1$ and $b = -1$, and its training MSE is 0. The least-squares formula for a line gives the same values (James et al., 2023; see exercise 5).

**7. Held-out comparison.** The line $\hat{y} = x - 1$ predicts 0.5 and 1.5 for the held-out inputs 1.5 and 2.5. Both labels are 0.

| Predictor | Training MSE | Held-out MSE |
|---|---|---|
| Line $\hat{y} = x - 1$ | 0 | (0.25 + 2.25) / 2 = 1.25 |
| Baseline, always 0 | 2 | 0 |
| For reference: the constant 1 selected in 00-02 | 1 | 1 |

**8. Conclusion.** The line fits the training data exactly and still does worse than the baseline on the held-out data. A low training MSE does not guarantee a low MSE on unseen examples (James et al., 2023). Gradient descent did its job: it lowered the training loss. It never saw the held-out data, and nothing in its job was about them.

Two held-out examples remain very weak evidence, as in 00-02. If their labels had been 0.5 and 1.5, the line would have had held-out MSE 0 and the baseline 1.25. We also do not change the learning rate, the number of steps or the model to improve the held-out number. That would use the held-out data to choose.

## Implementation from first principles

Save this as `gradient_descent.py` in your `frilai-00-03` folder.

```python
# Data: the same (input x, label y) pairs as chapter 00-02
train_examples = [(1.0, 0.0), (3.0, 2.0)]
heldout_examples = [(1.5, 0.0), (2.5, 0.0)]  # never used to choose

# Fixed before the program runs
baseline = 0.0
learning_rate = 0.1
steps = 500
h = 0.000001  # small change used by the finite-difference check
tolerance = 0.000001  # largest allowed gap between the two slopes


def mean_squared_error(w, b, examples):
    total = 0.0
    for x, y in examples:
        error = w * x + b - y  # prediction minus label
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


def finite_difference(w, b, examples):
    up = mean_squared_error(w + h, b, examples)
    down = mean_squared_error(w - h, b, examples)
    slope_w = (up - down) / (2.0 * h)
    up = mean_squared_error(w, b + h, examples)
    down = mean_squared_error(w, b - h, examples)
    slope_b = (up - down) / (2.0 * h)
    return slope_w, slope_b


# Check 1: the gradient formulas against finite differences, at two points
for w, b in [(0.0, 0.0), (0.6, 0.2)]:
    grad_w, grad_b = gradient(w, b, train_examples)
    slope_w, slope_b = finite_difference(w, b, train_examples)
    print("at w", w, "b", b)
    print("  gradient", round(grad_w, 4), round(grad_b, 4))
    print("  finite difference", round(slope_w, 4), round(slope_b, 4))
    assert abs(grad_w - slope_w) < tolerance
    assert abs(grad_b - slope_b) < tolerance
print("check 1 passed: gradient matches finite difference")

# Training: training data only
w = 0.0
b = 0.0
loss = mean_squared_error(w, b, train_examples)
print("step 0 w", w, "b", b, "training MSE", loss)
for step in range(1, steps + 1):
    grad_w, grad_b = gradient(w, b, train_examples)
    w = w - learning_rate * grad_w  # the update rule
    b = b - learning_rate * grad_b
    new_loss = mean_squared_error(w, b, train_examples)
    assert new_loss < loss  # check 2: the loss went down
    loss = new_loss
    if step in [1, 2, 10, 100, 500]:
        print("step", step, "w", round(w, 4), "b", round(b, 4),
              "training MSE", round(loss, 6))
print("check 2 passed: training loss decreased at every step")

# Held-out comparison, with the same examples for both
line_loss = mean_squared_error(w, b, heldout_examples)
baseline_loss = mean_squared_error(0.0, baseline, heldout_examples)  # w = 0
print("held-out MSE of fitted line", round(line_loss, 4))
print("held-out MSE of baseline", baseline_loss)

# Check 3: the values that the hand calculation predicts
assert abs(w - 1.0) < 0.001
assert abs(b - (-1.0)) < 0.001
assert abs(line_loss - 1.25) < 0.001
assert baseline_loss == 0.0
print("check 3 passed: fitted line and held-out comparison")
```

**Expected output**

```text
at w 0.0 b 0.0
  gradient -6.0 -2.0
  finite difference -6.0 -2.0
at w 0.6 b 0.2
  gradient 0.8 0.8
  finite difference 0.8 0.8
check 1 passed: gradient matches finite difference
step 0 w 0.0 b 0.0 training MSE 2.0
step 1 w 0.6 b 0.2 training MSE 0.32
step 2 w 0.52 b 0.12 training MSE 0.256
step 10 w 0.6474 b -0.1487 training MSE 0.145688
step 100 w 0.9848 b -0.9632 training MSE 0.000272
step 500 w 1.0 b -1.0 training MSE 0.0
check 2 passed: training loss decreased at every step
held-out MSE of fitted line 1.25
held-out MSE of baseline 0.0
check 3 passed: fitted line and held-out comparison
```

### The program line by line

Lines that start with `#` are comments, as in 00-02.

| Code | Meaning |
|---|---|
| `train_examples = ...`, `heldout_examples = ...` | The data of 00-02, as lists of (input, label) pairs |
| `baseline = 0.0` | The baseline prediction, declared before any result |
| `learning_rate = 0.1`, `steps = 500` | $\eta$ and the number of updates |
| `h`, `tolerance` | The small change for the finite difference, and the largest gap we accept |
| `def mean_squared_error(w, b, examples):` | The loss $\mathcal{L}(w, b)$ on a list of examples |
| `total = 0.0`, `for x, y in examples:` | Add up over the examples, one at a time |
| `error = w * x + b - y` | $\hat{y} - y$ for one example |
| `return total / len(examples)` | Divide by $n$ |
| `def gradient(w, b, examples):` | The two slope formulas |
| `total_w = total_w + 2.0 * error * x` | The sum for the slope of $w$, including the factor 2 |
| `total_b = total_b + 2.0 * error` | The same for $b$, without $x$ |
| `return total_w / len(examples), total_b / len(examples)` | Return two values at once, separated by a comma (Python Software Foundation, n.d.-b) |
| `def finite_difference(w, b, examples):` | Estimate both slopes from the loss alone |
| `up = ...`, `down = ...`, `slope_w = (up - down) / (2.0 * h)` | The centered difference for $w$; the next three lines do it for $b$ |
| `for w, b in [(0.0, 0.0), (0.6, 0.2)]:` | Check at two points: the start, and the point after step 1 worked out above |
| `grad_w, grad_b = gradient(...)` | Give names to the two returned values |
| `round(grad_w, 4)` | Round to 4 decimal places, for printing only (Python Software Foundation, n.d.-a) |
| `assert abs(grad_w - slope_w) < tolerance` | Stop with an error if formula and finite difference disagree |
| `w = 0.0`, `b = 0.0` | The starting guess |
| `for step in range(1, steps + 1):` | `range` gives the whole numbers from 1 to 500; the end value itself is left out (Python Software Foundation, n.d.-b) |
| `grad_w, grad_b = gradient(...)` | Both slopes, computed from the old $w$ and $b$ |
| `w = w - learning_rate * grad_w` | The update rule for $w$; the next line does $b$ |
| `assert new_loss < loss` | Stop if a step failed to lower the training loss |
| `if step in [1, 2, 10, 100, 500]:` | Print only at these steps |
| `line_loss = ...` | Held-out MSE of the fitted line. The held-out data appear here for the first time |
| `mean_squared_error(0.0, baseline, heldout_examples)` | The baseline written as a line with weight 0 and bias 0.0, so both use the same function |
| Last four `assert` lines | Compare with the hand calculation: $w$ near 1, $b$ near −1, held-out MSE near 1.25 and 0 |

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| The loss grows from step to step | The learning rate is too large, or the update adds the gradient | Subtract the gradient, and try a smaller learning rate |
| The finite-difference check fails for $w$ only | The factor `x` is missing from the slope of $w$ | Compare with the formula |
| Both checks fail by a factor of 2 | The factor 2 is missing | Keep `2.0 *` in both sums |
| $b$ is computed with the new $w$ | The slope of $b$ was recomputed after $w$ changed | Compute both slopes first, then update both |
| The learning rate or number of steps is changed until the held-out MSE drops | The held-out data are being used to choose | Choose settings with the training data only |
| `AssertionError` after you changed the data or settings | The checks expect the original values | While you experiment, remove the `assert` lines and the `print` lines that say "passed" |

## Summary

- A line $\hat{y} = wx + b$ has two parameters, a weight and a bias.
- Gradient descent repeatedly subtracts the learning rate times the gradient from the parameters.
- A finite difference checks the gradient formulas using only the loss.
- On this data the best line on the training set is $\hat{y} = x - 1$, with training MSE 0.
- On the held-out data that line has MSE 1.25 and the baseline has MSE 0. The baseline wins.
- A lower training loss does not promise a lower held-out loss, and two held-out examples are very weak evidence.

## Exercises

1. ★ What do $w$, $b$ and the learning rate mean? Which data are used to change $w$ and $b$?
2. ★★ Carry out step 2 by hand: start from $w = 0.6$ and $b = 0.2$ with $\eta = 0.1$. Give the new parameters and the training MSE.
3. ★★ At $w = 0$, $b = 0$, estimate both slopes with $h = 0.01$, first one-sided, $(\mathcal{L}(w + h, b) - \mathcal{L}(w, b)) / h$, then centered. Compare with −6 and −2.
4. ★★ Take one step from $w = 0$, $b = 0$ with $\eta = 0.2$. What happens to the training MSE?
5. ★★★ For a line, the least-squares values are $w = \sum (x^{(i)} - \bar{x})(y^{(i)} - \bar{y}) / \sum (x^{(i)} - \bar{x})^2$ and $b = \bar{y} - w\bar{x}$, where $\bar{x}$ and $\bar{y}$ are the averages (James et al., 2023). Apply them to the training data. Why is it reasonable that minimizing the MSE gives the same line as this formula, which minimizes the sum of squared errors?
6. ★★★ New data: training points (0, 1), (1, 3), (2, 4), (3, 6) and held-out points (1.5, 4), (2.5, 5). The baseline, declared before any result, always predicts 3.5, the average of the training labels. Write a function `gradient_descent(examples, learning_rate, steps)` that runs the training loop of the program and returns $w$ and $b$. Fit the line to the new training data and compare it with the baseline on the held-out points.

## Solutions

<details>
<summary>Solution 1</summary>

$w$ is how much the prediction rises when $x$ grows by 1. $b$ is the prediction at $x = 0$. The learning rate sets the size of each step. Only the training data change $w$ and $b$.

</details>

<details>
<summary>Solution 2</summary>

The predictions are 0.8 and 2.0, and the errors are 0.8 and 0. The slope for $w$ is 0.8 × 1 + 0 × 3 = 0.8, and the slope for $b$ is 0.8 + 0 = 0.8. So $w$ = 0.6 − 0.08 = 0.52 and $b$ = 0.2 − 0.08 = 0.12. The new errors are 0.64 and −0.32, so the training MSE is (0.4096 + 0.1024) / 2 = 0.256.

</details>

<details>
<summary>Solution 3</summary>

At $w = 0.01$ the errors are 0.01 and −1.97, so the loss is 1.9405. One-sided for $w$: (1.9405 − 2) / 0.01 = −5.95. At $w = -0.01$ the loss is 2.0605, so centered: (1.9405 − 2.0605) / 0.02 = −6.

At $b = 0.01$ the loss is 1.9801 and at $b = -0.01$ it is 2.0201. One-sided for $b$: (1.9801 − 2) / 0.01 = −1.99. Centered: (1.9801 − 2.0201) / 0.02 = −2.

The one-sided estimate is off by a small amount that shrinks with $h$. The centered one is exact for this loss.

</details>

<details>
<summary>Solution 4</summary>

$w$ = 0 − 0.2 × (−6) = 1.2 and $b$ = 0 − 0.2 × (−2) = 0.4. The errors are 1.6 and 2.0, so the training MSE is (2.56 + 4) / 2 = 3.28. It is larger than the starting value 2: the step went past the low point and too far up the other side.

</details>

<details>
<summary>Solution 5</summary>

$\bar{x}$ = 2 and $\bar{y}$ = 1. The top sum is (−1)(−1) + (1)(1) = 2 and the bottom sum is 1 + 1 = 2, so $w = 1$ and $b$ = 1 − 1 × 2 = −1. The MSE is the sum of squared errors divided by $n$. Dividing by the fixed number $n$ does not change which $w$ and $b$ give the smallest value.

</details>

<details>
<summary>Solution 6</summary>

Add these lines to the end of `gradient_descent.py`. The function reuses `gradient` and `mean_squared_error`; `learning_rate` and `steps` keep their values, 0.1 and 500.

<!-- ci: continues -->
```python
def gradient_descent(examples, learning_rate, steps):
    w = 0.0
    b = 0.0
    for step in range(steps):
        grad_w, grad_b = gradient(w, b, examples)  # the same slopes as before
        w = w - learning_rate * grad_w
        b = b - learning_rate * grad_b
    return w, b


# New data: training and held-out points follow the same rising trend
more_train = [(0.0, 1.0), (1.0, 3.0), (2.0, 4.0), (3.0, 6.0)]
more_heldout = [(1.5, 4.0), (2.5, 5.0)]
more_baseline = 3.5  # declared in advance: average training label

w, b = gradient_descent(more_train, learning_rate, steps)
print("new data w", round(w, 4), "b", round(b, 4))
print("training MSE", round(mean_squared_error(w, b, more_train), 4))
line_loss = mean_squared_error(w, b, more_heldout)
baseline_loss = mean_squared_error(0.0, more_baseline, more_heldout)
print("held-out MSE of fitted line", round(line_loss, 4))
print("held-out MSE of baseline", baseline_loss)
assert line_loss < baseline_loss
```

The new lines print the following after the earlier output.

**Expected output**

```text
new data w 1.6 b 1.1
training MSE 0.05
held-out MSE of fitted line 0.13
held-out MSE of baseline 1.25
```

The fitted line is $\hat{y} = 1.6x + 1.1$. It predicts 3.5 and 5.1 for the held-out inputs, so its held-out MSE is (0.25 + 0.01) / 2 = 0.13, lower than the baseline's (0.25 + 2.25) / 2 = 1.25. Here the held-out points follow the same rising trend as the training points, so what the line learned carries over. Two held-out examples are still weak evidence.

</details>

## References

- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html)) · https://www.deeplearningbook.org/contents/guidelines.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261120134710/https://www.deeplearningbook.org/contents/guidelines.html))
  - Supports: gradient, gradient descent and the learning rate (Sec. 4.3, Eq. 4.5); a step that is too large can move uphill (Sec. 4.3.1, after Eq. 4.9); finite differences, the centered difference being more accurate, and the perturbation having to survive rounding (Sec. 11.5, Eqs. 11.5–11.7; the book's centered form uses $\pm h/2$).
  - Verified: 2026-12-22, drafting AI agent, against the authors' web edition; the published-edition errata list showed no entry for these passages. The archived copies were not compared. A separate agent review (Sentinel) verified it.
- James, G., Witten, D., Hastie, T., Tibshirani, R., and Taylor, J. (2023). *An introduction to statistical learning with applications in Python*. Springer. https://doi.org/10.1007/978-3-031-38747-0 · https://www.statlearning.com/
  - Supports: mean squared error and that the lowest training MSE does not guarantee the lowest test MSE (Sec. 2.2.1, Eqs. 2.5 and 2.6); least-squares line coefficients (Sec. 3.1.1, Eq. 3.4); the gradient descent update and that a small enough learning rate does not increase the objective (Sec. 10.7.1, Eqs. 10.26 and 10.27). Authors' free PDF, first printing, July 5, 2023.
  - Verified: 2026-12-22, drafting AI agent, against the authors' PDF; Crossref showed no update notice for the DOI. A separate agent review (Sentinel) verified it.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/library/functions.html#round
  - Supports: `round` with a number of decimal places (entry `round`).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) verified it.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python tutorial*. https://docs.python.org/3.14/tutorial/controlflow.html · https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: `range` (Sec. 4.3) and several values separated by commas forming a tuple that can be unpacked into names (Sec. 5.3).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) verified it.

## Related chapters

- [00-02 How does a machine learn?](02-how-machines-learn.md)
- 05-02 Linear regression (the full derivation of the update rule)

[← 00-02](02-how-machines-learn.md) · [Part index](README.md) · [00-04 The AI landscape →](04-ai-landscape.md)
