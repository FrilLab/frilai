# Probability

[한국어](../../ko/03-mathematics/07-probability.md) · **English**

[← 03-06 Multivariable calculus](06-multivariable-calculus.md) · [Part 03](README.md) · [03-08 Statistics →](08-statistics.md)

## Learning objectives

After this chapter you will be able to:

- describe a random experiment with outcomes, events and probabilities
- read a joint table and compute marginal and conditional probabilities from it
- decide whether two events are independent
- use Bayes' rule and explain why the base rate matters
- compute the expected value and variance of a random variable and check them by simulation

## Prerequisites

- [02-02 Python data structures](../02-programming/02-python-data-structures.md)
- [03-01 Notation and functions](01-notation-and-functions.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, CPU (central processing unit) only | About 40 minutes of reading, plus exercises; the program finishes within a few seconds | None after Python is installed |

The program needs Python 3.10 or later.

## Before you start

To run the code, use the setup in [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). If you still need Python, follow [its installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A message filter cannot be sure whether a message is spam. A model that names the next word cannot be sure which word comes. **Probability** is the language for saying how sure, with numbers that follow clear rules.

One surprise will run through this chapter. A detector that catches 90% of bad items and rarely raises a false alarm can still be wrong most of the time when it raises one. The reason is that bad items are rare. Ignoring how rare they are is a common and costly mistake.

## Key terms

- random variable
- probability distribution
- conditional probability
- independence
- Bayes' rule
- base rate
- expected value
- variance

## Concepts and definitions

### Outcomes and events

A **random experiment** is something whose result we do not know in advance, such as rolling a die. An **outcome** is one possible result. The set of all outcomes is the **sample space** $\Omega$. An **event** is a set of outcomes, such as "the number is even", $\lbrace 2, 4, 6 \rbrace$.

A probability $P$ gives each event a number from 0 to 1, with $P(\Omega) = 1$. If two events cannot happen together, the probability that one of them happens is the sum of their probabilities. It follows that $P(\text{not } A) = 1 - P(A)$. For any two events:

$$
P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)
$$

In words: adding $P(A)$ and $P(B)$ counts the shared outcomes twice, so take them away once.

When all outcomes are equally likely, $P(A)$ is the number of outcomes in $A$ divided by the number in $\Omega$. For a fair die, $P(\text{even}) = 3/6$.

### Random variables and distributions

> **Definition: random variable**
> A **random variable** is a function that gives a number (or a label) to each outcome. Its **probability distribution** says how probable each of its values is (Deisenroth et al., 2020, Sec. 6.1.2 and 6.2).

For two dice, the sum $S$ is a random variable. $P(S = 2) = 1/36$ and $P(S = 7) = 6/36$. For a variable with separate values, a list of values and their probabilities, which add up to 1, describes the distribution fully.

> **Simplification:** We treat variables with separate (**discrete**) values. A **continuous** variable, such as a time, can take any value in a range; then a single exact value has probability 0 and we ask for the probability of an interval, computed from a **density** by integration (Deisenroth et al., 2020, Sec. 6.2.2). The program below uses one: `random.random()` returns a number from 0 up to, but not including, 1, with all parts of equal length equally likely. So it falls below 0.3 with probability 0.3.

### Joint, marginal and conditional probability

Here is a made-up count of 20 messages: whether each is spam, and whether it contains the word "free".

| | has "free" | no "free" | total |
|---|---|---|---|
| spam | 6 | 2 | 8 |
| not spam | 3 | 9 | 12 |
| total | 9 | 11 | 20 |

Pick one message at random. The probability of two things at once is the **joint** probability: $P(\text{spam and free}) = 6/20$. The totals in the margins give **marginal** probabilities: $P(\text{spam}) = 8/20$. It is the sum over the other variable, which is called the **sum rule**.

> **Definition: conditional probability**
> The probability of $A$ given that $B$ happened is
> $P(A \mid B) = P(A \text{ and } B) / P(B)$, for $P(B) > 0$ (Deisenroth et al., 2020, Sec. 6.2 and 6.3).

In words: keep only the cases where $B$ is true, and ask which share of them also has $A$. Among the 9 messages with "free", 6 are spam, so $P(\text{spam} \mid \text{free}) = 6/9 = 2/3$.

The order matters. $P(\text{free} \mid \text{spam}) = 6/8 = 3/4$ is a different number answering a different question.

Turned around, the definition is the **product rule**: $P(A \text{ and } B) = P(A \mid B) P(B)$.

### Independence

> **Definition: independence**
> Events $A$ and $B$ are **independent** if $P(A \text{ and } B) = P(A) P(B)$ (Deisenroth et al., 2020, Sec. 6.4.5).

If $P(B) > 0$, this says $P(A \mid B) = P(A)$: learning $B$ changes nothing about $A$. In the table, $P(\text{spam}) P(\text{free}) = 0.4 \times 0.45 = 0.18$, but $P(\text{spam and free}) = 0.3$. So they are not independent: the word tells us something about spam.

## Mathematical foundations

### Bayes' rule

The product rule can be written two ways: $P(H \mid E) P(E) = P(E \mid H) P(H)$. Divide by $P(E)$, which must be above 0:

$$
P(H \mid E) = \frac{P(E \mid H) P(H)}{P(E)}
$$

Here $H$ is a hypothesis and $E$ is the evidence. The parts have names (Deisenroth et al., 2020, Sec. 6.3):

| Part | Name | Meaning |
|---|---|---|
| $P(H)$ | prior | how probable $H$ was before the evidence; for a condition in a population, the **base rate** |
| $P(E \mid H)$ | likelihood | how well $H$ explains the evidence |
| $P(E)$ | evidence | the total probability of the evidence |
| $P(H \mid E)$ | posterior | how probable $H$ is after the evidence |

When there are only two cases, $H$ and not $H$, the sum and product rules give

$$
P(E) = P(E \mid H) P(H) + P(E \mid \text{not } H) P(\text{not } H)
$$

### Expected value and variance

> **Definition: expected value and variance**
> For a discrete random variable $X$, the **expected value** is $\mathbb{E}[X] = \sum_x x P(X = x)$. The **variance** is $\mathrm{Var}(X) = \mathbb{E}[(X - \mathbb{E}[X])^2]$ (Deisenroth et al., 2020, Sec. 6.4.1).

In words: the expected value is the average of the values, weighted by their probabilities. The variance is the average squared distance from it, so it measures spread. Its square root, the **standard deviation**, has the same unit as $X$.

For a fair die, $\mathbb{E}[X] = (1 + 2 + 3 + 4 + 5 + 6)/6 = 3.5$. The die never shows 3.5: an expected value need not be a possible value.

Expected values add, $\mathbb{E}[X + Y] = \mathbb{E}[X] + \mathbb{E}[Y]$, whether or not $X$ and $Y$ are independent. For **independent** $X$ and $Y$, variances add too (Deisenroth et al., 2020, Sec. 6.4).

A variable that is 1 with probability $p$ and 0 otherwise has $\mathbb{E}[X] = p$ and $\mathrm{Var}(X) = p(1 - p)$.

## Step by step

A factory has a detector for faulty parts. These numbers are made up.

- 1% of parts are faulty: $P(F) = 0.01$. This is the base rate.
- It flags 90% of faulty parts: $P(\text{flag} \mid F) = 0.9$.
- It also flags 5% of good parts: $P(\text{flag} \mid \text{not } F) = 0.05$.

A part is flagged. How probable is it that the part is faulty? Imagine 10,000 parts.

| | parts | flagged |
|---|---|---|
| faulty | 100 | 90 |
| good | 9900 | 495 |
| total | 10000 | 585 |

Of the 585 flagged parts, only 90 are faulty: $90/585 = 2/13$, about 15%. Bayes' rule gives the same:

$$
P(F \mid \text{flag}) = \frac{0.9 \times 0.01}{0.9 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = \frac{2}{13}
$$

The false alarms come from the large group of good parts. If half of all parts were faulty, the same detector would be right for about 95% of its flags. The answer depends on the base rate, not on the detector alone.

## Implementation from first principles

Save this as `probability.py`. It first computes exactly with fractions, then simulates. Some Python in it is new.

| Code | Meaning |
|---|---|
| `from fractions import Fraction` | Take one tool from a module; `Fraction(1, 100)` is the exact number 1/100 |
| `sum(x * p for x, p in table.items())` | Like a list comprehension inside `sum`, without building the list |
| `random.seed(0)` | Start the random sequence at a fixed place, so that every run gives the same numbers |
| `random.random()` | The next number from 0 up to, but not including, 1 |
| `int(number)` | Drop the part after the decimal point of a positive number |
| `for _ in range(n)` | Repeat `n` times; `_` marks that the counter is not used |
| `wanted_class=None`, `is not None` | `None` means "no value given"; `is not None` asks whether a value was given |
| `continue` | Skip the rest of this turn of the loop |
| `0.9 if faulty else 0.05` | One of two values, chosen by a condition |

```python
import random
from fractions import Fraction

# joint counts of (class, has the word)
counts = {
    ("spam", True): 6, ("spam", False): 2,
    ("ham", True): 3, ("ham", False): 9,
}
total = sum(counts.values())


def probability(wanted_class=None, wanted_word=None):
    matching = 0
    for (kind, has_word), count in counts.items():
        if wanted_class is not None and kind != wanted_class:
            continue
        if wanted_word is not None and has_word != wanted_word:
            continue
        matching = matching + count
    return Fraction(matching, total)


p_spam = probability(wanted_class="spam")
p_word = probability(wanted_word=True)
p_both = probability("spam", True)
print("P(spam)", p_spam)
print("P(free)", p_word)
print("P(spam and free)", p_both)
print("P(spam | free)", p_both / p_word)
print("P(free | spam)", p_both / p_spam)
print("independent", p_both == p_spam * p_word)


def posterior(prior, p_flag_if_true, p_flag_if_false):
    evidence = p_flag_if_true * prior + p_flag_if_false * (1 - prior)
    return p_flag_if_true * prior / evidence


hit = Fraction(9, 10)
false_alarm = Fraction(1, 20)
for base_rate in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)]:
    answer = posterior(base_rate, hit, false_alarm)
    print("base rate", base_rate, "posterior", answer, round(float(answer), 4))

# expected value and variance of one fair die
die = {face: Fraction(1, 6) for face in range(1, 7)}
mean = sum(face * p for face, p in die.items())
variance = sum((face - mean) ** 2 * p for face, p in die.items())
print("mean", mean, "variance", variance)

# simulation: roll the die many times
random.seed(0)
for n in [100, 10000, 100000]:
    rolls = [int(random.random() * 6) + 1 for _ in range(n)]
    average = sum(rolls) / n
    spread = sum((r - average) * (r - average) for r in rolls) / n
    print("rolls", n, "average", round(average, 3), "variance", round(spread, 3))

# simulation of the detector
random.seed(1)
flagged = 0
flagged_and_faulty = 0
for _ in range(100000):
    faulty = random.random() < 0.01
    limit = 0.9 if faulty else 0.05
    if random.random() < limit:
        flagged = flagged + 1
        if faulty:
            flagged_and_faulty = flagged_and_faulty + 1
print("flagged", flagged, "of which faulty", flagged_and_faulty)
print("share", round(flagged_and_faulty / flagged, 4))
```

**Expected output**

```text
P(spam) 2/5
P(free) 9/20
P(spam and free) 3/10
P(spam | free) 2/3
P(free | spam) 3/4
independent False
base rate 1/100 posterior 2/13 0.1538
base rate 1/10 posterior 2/3 0.6667
base rate 1/2 posterior 18/19 0.9474
mean 7/2 variance 35/12
rolls 100 average 3.99 variance 2.51
rolls 10000 average 3.5 variance 2.888
rolls 100000 average 3.497 variance 2.925
flagged 5810 of which faulty 900
share 0.1549
```

> **Observation:** In this run (the code block above), the average of the rolls is closer to 3.5 with 100,000 rolls than with 100, and the simulated share of faulty parts among flagged ones is close to $2/13 \approx 0.1538$. A simulation gives an estimate, not the exact probability, and another seed gives a slightly different one.

Python promises that `random.random()` gives the same sequence for the same seed; other functions of the `random` module may change between versions (Python Software Foundation, 2026). That is why the program builds die rolls from `random.random()`.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| A flag is read as "90% chance faulty" | $P(\text{flag} \mid F)$ was taken for $P(F \mid \text{flag})$ | Use Bayes' rule with the base rate |
| Probabilities of "A or B" exceed 1 | The shared part was counted twice | Subtract $P(A \text{ and } B)$ |
| Two events are multiplied although linked | Independence was assumed | Use $P(A \mid B) P(B)$ |
| "Cannot happen together" read as "independent" | The two ideas are mixed up | If $A$ and $B$ exclude each other and both have positive probability, they are **dependent** |
| "Tails is due" after many heads | Independent flips have no memory | The next flip of a fair coin is still 1/2 |
| Base rate from one place used in another | The population changed | Use the base rate of the cases you apply it to |

## Summary

- A probability is a number from 0 to 1 on events. A random variable gives numbers to outcomes and has a distribution.
- $P(A \mid B) = P(A \text{ and } B) / P(B)$, and it is not $P(B \mid A)$.
- Independent events satisfy $P(A \text{ and } B) = P(A) P(B)$.
- Bayes' rule turns a prior and a likelihood into a posterior. A rare condition stays fairly unlikely after one imperfect test.
- The expected value is the weighted average; the variance measures spread. Simulation can check both, approximately.

## Exercises

1. ★ Two fair coins are tossed. What is the probability of at least one head?
2. ★ $X$ is 0 with probability 0.5, 1 with probability 0.3 and 5 with probability 0.2. Find $\mathbb{E}[X]$ and $\mathrm{Var}(X)$.
3. ★★ From the message table, find $P(\text{spam} \mid \text{no free})$ and $P(\text{no free} \mid \text{spam})$.
4. ★★ For the detector above, compute $P(F \mid \text{flag})$ when the base rate is 10%. Then give the probability that an **unflagged** part is faulty at a base rate of 1%.
5. ★★ Two fair dice are rolled. Is "the first die shows 3" independent of "the sum is 7"? Of "the sum is 8"?
6. ★★★ A second detector with the same rates also flags the part. Assume the two detectors err independently once you know whether the part is faulty. In `probability.py`, compute the posterior at a base rate of 1% by using the first posterior as the new prior. When could the assumption fail?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The opposite event is "two tails", with probability $1/4$. So the answer is $1 - 1/4 = 3/4$.

</details>

<details markdown="1">
<summary>Solution 2</summary>

$\mathbb{E}[X] = 0.3 + 1.0 = 1.3$. $\mathbb{E}[X^2] = 0.3 + 5 = 5.3$. The variance can also be computed as $\mathbb{E}[X^2] - \mathbb{E}[X]^2 = 5.3 - 1.69 = 3.61$.

</details>

<details markdown="1">
<summary>Solution 3</summary>

Of 11 messages without "free", 2 are spam: $2/11$. Of 8 spam messages, 2 lack the word: $1/4$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

At 10%: $0.09 / (0.09 + 0.045) = 2/3$. For an unflagged part at 1%: $P(\text{no flag and } F) = 0.01 \times 0.1 = 0.001$ and $P(\text{no flag and not } F) = 0.99 \times 0.95 = 0.9405$. So the probability is $0.001 / 0.9415$, about 0.11%.

</details>

<details markdown="1">
<summary>Solution 5</summary>

$P(\text{first is 3 and sum is 7}) = 1/36 = 1/6 \times 1/6$, so these are independent. $P(\text{sum is 8}) = 5/36$ and $P(\text{first is 3 and sum is 8}) = 1/36$, which is not $1/6 \times 5/36 = 5/216$, so these are not.

</details>

<details markdown="1">
<summary>Solution 6</summary>

Add these lines to the end of `probability.py`:

<!-- ci: continues -->
```python
once = posterior(Fraction(1, 100), hit, false_alarm)
twice = posterior(once, hit, false_alarm)
print(once, twice, round(float(twice), 4))
```

**Expected output**

```text
2/13 36/47 0.766
```

Two agreeing flags raise the probability from about 15% to about 77%. The assumption fails if both detectors are fooled by the same thing, such as a stain that looks like a fault to each of them. Then the second flag adds less, and this calculation is too confident.

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: sample space, events and random variables (Sec. 6.1.2); discrete and continuous distributions (Sec. 6.2); sum rule, product rule, Bayes' theorem and the names of its parts (Sec. 6.3); expected value, variance, sums of random variables and independence (Sec. 6.4). Free PDF, draft of 2024-01-15.
- Python Software Foundation. (2026). *random — Generate pseudo-random numbers* (Python 3.14 documentation). https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: the range of `random.random()` and the reproducibility of its sequence for a fixed seed (sections "Real-valued distributions" and "Notes on Reproducibility").

## Related chapters

- [03-01 Notation and functions](01-notation-and-functions.md)
- [03-08 Statistics](08-statistics.md)
- 03-09 Information theory

[← 03-06 Multivariable calculus](06-multivariable-calculus.md) · [Part 03](README.md) · [03-08 Statistics →](08-statistics.md)
