# Statistics

[한국어](../../ko/03-mathematics/08-statistics.md) · **English**

[← 03-07 Probability](07-probability.md) · [Part 03](README.md) · 03-09 Information theory →

## Learning objectives

After this chapter you will be able to:

- summarize data with the mean, median, variance and standard deviation
- derive a maximum likelihood estimate with a derivative
- compute a confidence interval and say exactly what its 95% refers to
- compute a p-value for a simple test and say what it does and does not mean
- estimate the uncertainty of a statistic with the bootstrap

## Prerequisites

- [03-05 Derivatives and gradients](05-derivatives-and-gradients.md)
- [03-07 Probability](07-probability.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes within a few seconds | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

Model A answers 71 of 100 test questions correctly and model B answers 68. Is A better? Another 100 questions might give the opposite order. **Statistics** is about what a limited set of data can and cannot tell us about something larger.

In 03-07 we knew the probabilities and asked about the data. Statistics goes the other way: we have the data and ask about the unknown probabilities behind it.

## Key terms

- population and sample
- estimator
- standard error
- likelihood and maximum likelihood estimation (MLE)
- confidence interval
- null hypothesis
- p-value
- bootstrap

## Concepts and definitions

### Population, sample and inference

The **population** is everything we want to know about, such as all the questions users could ask. A **sample** is the part we observed. A number that describes the population, such as the true share of correct answers $p$, is unknown and fixed. A number computed from the sample is a **statistic**.

Drawing conclusions about the population from a sample is **statistical inference**. In machine learning, "inference" often means running a trained model. This chapter means the statistical sense.

All methods below assume that the sample is drawn in a way that represents the population, and that its items are independent. No formula repairs a sample that was collected badly.

### Summary statistics

For values $x_1, \ldots, x_n$:

| Statistic | Definition | Meaning |
|---|---|---|
| mean $\bar{x}$ | $\frac{1}{n} \sum_{i=1}^{n} x_i$ | the balance point |
| median | the middle value after sorting; with even $n$, the average of the two middle values | half the values lie on each side |
| sample variance $s^2$ | $\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2$ | spread |
| sample standard deviation $s$ | $\sqrt{s^2}$ | spread, in the unit of the data |

One very large value can move the mean a lot and hardly moves the median. The variance divides by $n - 1$ and not by $n$: deviations are measured from the sample's own mean, which lies closer to the data than the true mean does, and dividing by $n - 1$ corrects for that on average (Deisenroth et al., 2020, Sec. 6.4.2).

### Estimators and the standard error

> **Definition: estimator**
> An **estimator** is a rule that computes a guess of an unknown quantity from a sample. The guess for one particular sample is the **estimate**.

Another sample would give another estimate. The estimator therefore has a distribution of its own, the **sampling distribution**. Its standard deviation is the **standard error**.

For the mean of $n$ independent values with variance $\sigma^2$, variances add (03-07), and dividing by $n$ divides the variance by $n^2$. So $\mathrm{Var}(\bar{X}) = n \sigma^2 / n^2 = \sigma^2 / n$. The standard error is $\sigma / \sqrt{n}$, estimated by $s / \sqrt{n}$. To halve it you need four times as much data.

For a share of successes $\hat{p} = k/n$, each trial has variance $p(1-p)$, so the estimated standard error is $\sqrt{\hat{p}(1-\hat{p})/n}$.

## Mathematical foundations

### Maximum likelihood estimation

Flip a coin $n$ times with unknown probability $p$ of heads and see $k$ heads. The **likelihood** is the probability of the observed data, seen as a function of $p$. For one particular order of the results:

$$
L(p) = p^k (1 - p)^{n - k}
$$

**Maximum likelihood estimation** chooses the $p$ with the largest $L(p)$: the value under which the data were most probable (Deisenroth et al., 2020, Sec. 8.3.1). The logarithm turns the product into a sum and has its maximum at the same place:

$$
\ell(p) = k \log p + (n - k) \log (1 - p)
$$

Differentiate with the rules of 03-05. For the second term the chain rule gives a factor of −1:

$$
\ell'(p) = \frac{k}{p} - \frac{n - k}{1 - p}
$$

Set it to 0: $k (1 - p) = (n - k) p$, so

$$
\hat{p} = \frac{k}{n}
$$

The derivative of $\ell'$ is $-k/p^2 - (n-k)/(1-p)^2$, which is negative for $0 < k < n$, so this is a maximum. For $k = 0$ or $k = n$ the largest value is at the end, $p = 0$ or $p = 1$, and the formula $k/n$ still holds.

The likelihood is not the probability that $p$ is the true value. It ranks values of $p$ by how well they predict the data.

Many losses in machine learning are negative log-likelihoods, and training then is maximum likelihood estimation.

### Confidence intervals

A single number hides how uncertain it is. A **confidence interval** reports a range.

> **Definition: confidence interval**
> A **95% confidence interval** is the result of a procedure that, if repeated on many new samples, produces intervals of which 95% contain the true value, provided that the assumptions of the procedure hold (NIST/SEMATECH, n.d.; Greenland et al., 2016).

For a share of successes and a large sample, a simple procedure is

$$
\hat{p} \pm 1.96 \sqrt{\frac{\hat{p} (1 - \hat{p})}{n}}
$$

In words: the estimate plus and minus about two standard errors.

> **Simplification:** This uses the fact that for large $n$ the sampling distribution is close to the bell-shaped normal distribution, which has 95% of its probability within 1.96 standard deviations of its center; we do not derive it. The simple formula covers the true value less often than 95% when $n$ is small or $p$ is near 0 or 1. Better methods, such as the Wilson interval, are described by NIST/SEMATECH (n.d.). The program below shows the problem.

The 95% describes the **procedure**. The true value $p$ is fixed, and one computed interval, say 0.61 to 0.79, either contains it or does not.

| A 95% interval of 0.61 to 0.79 does **not** mean | Why not |
|---|---|
| "with probability 95%, $p$ is in this range" | The 95% is the long-run success rate of the method. A probability for $p$ itself needs a prior and is called a credible interval, a different method. |
| "95% of the data lie in this range" | The interval is about the unknown share, not about single values. |
| "95% of repeated estimates will fall in this range" | It is new **intervals** that contain the true value 95% of the time. |
| "values outside are ruled out" | They fit the data less well, under the assumptions used. |
| "two overlapping intervals show no difference" | A test of the difference itself can still find one. |

(Greenland et al., 2016; NIST/SEMATECH, n.d.)

### Hypothesis tests and p-values

A test asks whether data are surprising if some specific assumption is true. That assumption is the **null hypothesis** $H_0$, for example "the coin is fair", that is, $p = 0.5$. Choose in advance how to measure how far a result is from what $H_0$ predicts; this number is the **test statistic**. Here it is the distance of the number of heads from $n/2$.

> **Definition: p-value**
> The **p-value** is the probability, computed assuming that the null hypothesis **and all other assumptions of the model** are true, of a test statistic at least as extreme as the one observed (Greenland et al., 2016; NIST/SEMATECH, n.d.).

For 60 heads in 100 flips, the p-value is the probability that a fair coin, flipped independently 100 times, gives at least 60 or at most 40 heads. It is about 0.057.

A small p-value says the data fit the model with $H_0$ poorly. If a limit $\alpha$, often 0.05, was fixed **before** seeing the data, we **reject** $H_0$ when $p \le \alpha$. When $H_0$ and the other assumptions are true, this rejects wrongly in at most a share $\alpha$ of repeated studies.

| A p-value does **not** mean | Why not |
|---|---|
| "the probability that $H_0$ is true, given the data" | It is computed **assuming** $H_0$ is true. |
| "the probability that chance alone produced the result" | That would be the probability that the assumptions hold; again, they were assumed. |
| "1 − p is the probability that the effect is real" | Nothing in the calculation gives that probability. |
| "p > 0.05 shows there is no effect" | The data may just be too few to tell. |
| "a small p means a large or important effect" | With much data, a tiny difference gives a small p. |
| "the chance that a repeat study succeeds" | The p-value describes this data under $H_0$, not a future study. |

(Greenland et al., 2016; Wasserstein and Lazar, 2016)

Report the size of the effect and its interval, not only whether $p$ passed a limit (Wasserstein and Lazar, 2016).

Testing many things finds something by chance. With 20 independent tests of true null hypotheses at $\alpha = 0.05$, the probability of at least one rejection is at most $1 - 0.95^{20}$, about 0.64, and equals it when each test rejects with probability exactly 0.05. Choosing what to report after seeing the results makes a p-value misleading.

### The bootstrap

For many statistics, such as the median, there is no simple formula for the standard error. The **bootstrap** imitates drawing new samples by drawing from the sample you have (Efron, 1979):

1. Draw $n$ values from the sample **with replacement**: the same value can be drawn more than once.
2. Compute the statistic of this new sample.
3. Repeat many times. The spread of the results estimates the spread of the statistic.

For an approximate 95% interval, sort the results and take the values that cut off 2.5% at each end. This is the **percentile** method (NIST/SEMATECH, n.d.).

> **Simplification:** The bootstrap treats your sample as if it were the population. It cannot invent information that the sample lacks, so it works poorly for very small samples, for extreme values such as the maximum, and for dependent data. Its intervals are approximate.

## Step by step

A model answers 70 of 100 independent test questions correctly.

| Step | Computation | Value |
|---|---|---|
| estimate | $\hat{p} = 70/100$ | 0.7 |
| standard error | $\sqrt{0.7 \times 0.3 / 100}$ | 0.0458 |
| margin | $1.96 \times 0.0458$ | 0.0898 |
| 95% interval | $0.7 \pm 0.0898$ | 0.610 to 0.790 |

A correct reading: "The estimate is 0.70. The 95% interval, computed with the normal approximation and assuming independent questions, is 0.61 to 0.79." A second model with 68 correct answers lies well inside this range. Comparing two models needs a method for the difference itself (16-03 Statistical evaluation).

## Implementation from first principles

Save this as `statistics_demo.py`. All data are made up. Some Python in it is new.

| Code | Meaning |
|---|---|
| `math.fsum(values)` | An accurate sum of decimal numbers that gives the same result on every Python version |
| `math.sqrt(x)`, `math.log(x)` | Square root and natural logarithm |
| `sorted(data)` | A new list in increasing order |
| `n // 2` | Division that drops the remainder |
| `sum(1 for _ in range(n) if condition)` | Count how often the condition is true |
| `data[int(random.random() * len(data))]` | One item picked at random |
| `low <= p <= high` | True if `p` lies between the two |
| `f"{value:.2g}"` | Write `value` with 2 significant digits |
| `bootstrap(times, mean, 10000)` | The function `mean` is passed in and called inside as `statistic` |

```python
import math
import random

# waiting times of 20 requests, in milliseconds (made up)
times = [12, 15, 11, 19, 14, 13, 22, 16, 12, 95, 17, 15, 13, 18, 14, 21, 16, 12, 14, 23]


def mean(data):
    return sum(data) / len(data)


def median(data):
    ordered = sorted(data)
    half = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[half]
    return (ordered[half - 1] + ordered[half]) / 2


def sample_variance(data):
    center = mean(data)
    return math.fsum((x - center) ** 2 for x in data) / (len(data) - 1)


s = math.sqrt(sample_variance(times))
print("mean", mean(times), "median", median(times))
print("sd", round(s, 3), "standard error", round(s / math.sqrt(len(times)), 3))


# maximum likelihood for 70 successes in 100 trials
def log_likelihood(p, k, n):
    return k * math.log(p) + (n - k) * math.log(1 - p)


for p in [0.6, 0.7, 0.8]:
    slope = 70 / p - 30 / (1 - p)
    h = 1e-6
    numerical = (log_likelihood(p + h, 70, 100) - log_likelihood(p - h, 70, 100)) / (2 * h)
    print("p", p, "log-likelihood", round(log_likelihood(p, 70, 100), 3),
          "slope", round(slope, 3) + 0.0,
          "check", math.isclose(slope, numerical, abs_tol=1e-4))


def interval(k, n):
    share = k / n
    margin = 1.96 * math.sqrt(share * (1 - share) / n)
    return share - margin, share + margin


low, high = interval(70, 100)
print("interval", round(low, 3), round(high, 3))


# how often does the procedure contain the true value?
def coverage(true_p, n, repeats):
    hits = 0
    for _ in range(repeats):
        k = sum(1 for _ in range(n) if random.random() < true_p)
        low, high = interval(k, n)
        if low <= true_p <= high:
            hits = hits + 1
    return hits / repeats


random.seed(0)
print("coverage p=0.7 n=100", coverage(0.7, 100, 2000))
print("coverage p=0.95 n=20", coverage(0.95, 20, 2000))


# exact two-sided p-value for a fair coin
def p_value(k, n):
    distance = abs(2 * k - n)
    ways = 1  # number of ways to get 0 heads
    extreme = 0
    for heads in range(n + 1):
        if abs(2 * heads - n) >= distance:
            extreme = extreme + ways
        ways = ways * (n - heads) // (heads + 1)
    return extreme / 2 ** n


for k, n in [(60, 100), (600, 1000), (5100, 10000)]:
    print("heads", k, "of", n, "share", k / n, "p-value", f"{p_value(k, n):.2g}")


# bootstrap
def bootstrap(data, statistic, repeats):
    results = []
    for _ in range(repeats):
        resample = [data[int(random.random() * len(data))] for _ in data]
        results.append(statistic(resample))
    results.sort()
    cut = repeats * 25 // 1000  # 2.5 percent
    return results[cut], results[repeats - 1 - cut]


random.seed(1)
print("bootstrap interval of the mean", bootstrap(times, mean, 10000))
```

**Expected output**

```text
mean 19.6 median 15.0
sd 18.08 standard error 4.043
p 0.6 log-likelihood -63.247 slope 41.667 check True
p 0.7 log-likelihood -61.086 slope 0.0 check True
p 0.8 log-likelihood -63.903 slope -62.5 check True
interval 0.61 0.79
coverage p=0.7 n=100 0.955
coverage p=0.95 n=20 0.632
heads 60 of 100 share 0.6 p-value 0.057
heads 600 of 1000 share 0.6 p-value 2.7e-10
heads 5100 of 10000 share 0.51 p-value 0.047
bootstrap interval of the mean (14.5, 28.35)
```

> **Observation:** In this run (the code block above), about 95% of the intervals contain the true value for $p = 0.7$ and $n = 100$, and far fewer than 95% for $p = 0.95$ and $n = 20$. The simple formula does not keep its promise for the small sample.

The three p-value lines show two things. The share 0.60 is the same for 100 and 1000 flips, but the p-value is far smaller with more data. A share of 0.51 has a p-value below 0.05 with 10,000 flips, although the difference from 0.5 is small.

The bootstrap interval of the mean is wide and not symmetric around the mean, because of the single waiting time of 95 ms.

The program uses only `random.random()` for randomness, whose sequence Python keeps the same for the same seed (Python Software Foundation, 2026).

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "95% chance that $p$ is in my interval" | The 95% of the procedure was moved to one result | Say that the method covers the true value in 95% of repetitions |
| "p = 0.03, so there is a 3% chance that $H_0$ holds" | The p-value was read backwards | It is a probability of data, assuming $H_0$ |
| "Not significant, so no difference" | Missing evidence read as evidence of absence | Look at the interval; it shows which values remain compatible |
| Stopping as soon as $p < 0.05$ | The sample size depends on the results | Fix the size and the test in advance |
| One of many metrics reported | Selection after looking | Report all tests made |
| Test questions reused to choose the model | The sample is no longer independent of the choice | Keep data for the final evaluation apart |

## Summary

- A statistic computed from a sample varies from sample to sample. The standard error measures how much.
- Maximum likelihood chooses the parameter under which the data are most probable; for a share it is $k/n$.
- A 95% confidence interval comes from a method that covers the true value in 95% of repetitions, if its assumptions hold. It does not give a 95% probability to one interval.
- A p-value is the probability, assuming the null hypothesis and the other assumptions, of a result at least as extreme. It is not the probability that the hypothesis is true, and not the size of an effect.
- The bootstrap estimates uncertainty by resampling the data with replacement.

## Exercises

1. ★ Find the mean, median and sample variance of 2, 4, 4, 10.
2. ★ In 10 trials there are 7 successes. Give the maximum likelihood estimate of $p$ and its estimated standard error.
3. ★★ True or false? (a) A 95% interval of 0.61 to 0.79 means $p$ is in it with probability 0.95. (b) $p = 0.03$ means $H_0$ is true with probability 0.03. (c) $p = 0.4$ shows that there is no effect. (d) If $H_0$ and all assumptions are true, a test at $\alpha = 0.05$ rejects in at most 5% of repetitions.
4. ★★ The standard error of a mean is 2 with 100 values. About how many values are needed for a standard error of 1?
5. ★★ Compute by hand the two-sided p-value for 9 heads in 10 flips of a fair coin.
6. ★★★ In `statistics_demo.py`, compute a bootstrap interval for the median of the waiting times with `random.seed(1)`. Compare it with the interval of the mean.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The mean is 5 and the median is 4. The sum of squared deviations is $9 + 1 + 1 + 25 = 36$, so the sample variance is $36/3 = 12$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$\hat{p} = 0.7$ and the standard error is $\sqrt{0.7 \times 0.3 / 10}$, about 0.145.

</details>

<details markdown="1">
<summary>Solution 3</summary>

(a) False: the 0.95 belongs to the method, not to this interval. (b) False: the p-value is computed assuming $H_0$. (c) False: the data may be too few. (d) True: this is what the level $\alpha$ means.

</details>

<details markdown="1">
<summary>Solution 4</summary>

The standard error falls with $1/\sqrt{n}$, so halving it needs 4 times as many values: about 400.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The results at least as far from 5 as 9 are 0, 1, 9 and 10 heads. Their numbers of ways are $1 + 10 + 10 + 1 = 22$ out of $2^{10} = 1024$, so $p = 22/1024$, about 0.021.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Add these lines to the end of `statistics_demo.py`:

<!-- ci: continues -->
```python
random.seed(1)
print("bootstrap interval of the median", bootstrap(times, median, 10000))
```

**Expected output**

```text
bootstrap interval of the median (13.5, 17.5)
```

The interval of the median is much narrower than that of the mean: the one large value hardly affects the median. The two intervals answer different questions, about the typical request and about the average cost per request.

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: empirical mean and covariance and the biased and unbiased forms (Sec. 6.4.2); maximum likelihood estimators (Sec. 8.3); maximum likelihood and the logarithm of the likelihood (Sec. 8.3.1). Free PDF, draft of 2024-01-15.
- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics*, 7(1), 1–26. https://doi.org/10.1214/aos/1176344552
  - Supports: the bootstrap, resampling with replacement from the observed sample and approximating the sampling distribution by repetition (Secs. 1 and 2).
- Greenland, S., Senn, S. J., Rothman, K. J., Carlin, J. B., Poole, C., Goodman, S. N., and Altman, D. G. (2016). Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *European Journal of Epidemiology*, 31(4), 337–350. https://doi.org/10.1007/s10654-016-0149-3 · https://pmc.ncbi.nlm.nih.gov/articles/PMC4877414/
  - Supports: the meaning of p-values and confidence intervals and their common misreadings, including overlapping intervals and the role of all model assumptions (sections on misinterpretations of single P values, of P value comparisons and predictions, and of confidence intervals).
- NIST/SEMATECH. (n.d.). *e-Handbook of statistical methods*. National Institute of Standards and Technology. https://doi.org/10.18434/M32189 (accessed 2026-12-22)
  - Supports: the confidence level as a property of the method over many samples ([Sec. 1.3.5.2](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), [archived copy](https://web.archive.org/web/20261220141118/https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm)); the Wilson interval for a proportion ([Sec. 7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), [archived copy](https://web.archive.org/web/20261218102834/https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)); null hypothesis, test statistic and rejection ([Sec. 7.1.3](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm), [archived copy](https://web.archive.org/web/20261213083345/https://itl.nist.gov/div898/handbook/prc/section1/prc13.htm)); resampling with replacement and interval limits from the sorted results ([Sec. 1.3.3.4](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), [archived copy](https://web.archive.org/web/20261107003710/https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm)).
- Python Software Foundation. (2026). *random — Generate pseudo-random numbers* (Python 3.14 documentation). https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: reproducibility of `random.random()` for a fixed seed (section "Notes on Reproducibility").
- Wasserstein, R. L., and Lazar, N. A. (2016). The ASA statement on p-values: context, process, and purpose. *The American Statistician*, 70(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108 · https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
  - Supports: the six principles on p-values, including that they do not measure the probability of a hypothesis or the size of an effect, and the need for full reporting.

## Related chapters

- [03-07 Probability](07-probability.md)
- 03-09 Information theory
- 16-03 Statistical evaluation

[← 03-07 Probability](07-probability.md) · [Part 03](README.md) · 03-09 Information theory →
