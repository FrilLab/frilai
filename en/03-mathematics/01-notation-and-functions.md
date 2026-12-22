# Notation and functions

[한국어](../../ko/03-mathematics/01-notation-and-functions.md) · **English**

[← 00-01 What is artificial intelligence?](../00-orientation/01-what-is-ai.md) · [Part 03](README.md) · [03-02 Vectors and matrices →](02-vectors-and-matrices.md)

## Learning objectives

After this chapter you will be able to:

- read set notation and say whether a value belongs to a set
- say what the input set, output set and rule of a function are, and evaluate a composition of two functions
- expand a sum written with $\sum$ and write it as a loop
- move between indices that start at 1 in formulas and at 0 in Python
- compute simple logarithms and use the rules for the logarithm of a product and of a power
- look up a symbol of this book in its notation table

## Prerequisites

- [00-01 What is artificial intelligence?](../00-orientation/01-what-is-ai.md)
- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md)

You need addition, subtraction, multiplication, division and powers such as $2^3 = 8$. 00-02 sets up Python and teaches the lists, loops and functions that the code here uses.

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer, central processing unit (CPU) only | About 30 minutes of reading, plus exercises; the program finishes almost at once | None after Python is installed |

The program needs Python 3.10 or later. If you still need Python, follow the [setup in 00-02](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A formula is a short program that you run in your head. Instead of writing "take every example, subtract the label from the prediction, square the result, add everything up and divide by the number of examples", we write one line. The line is shorter and leaves no doubt about the order of the steps.

The difficulty for beginners is seldom the arithmetic. It is not knowing how to read the symbols. This chapter teaches the symbols that the rest of the book uses, one at a time, and collects them in a table that you can return to.

Read each formula aloud. If you can say it as a sentence, you understand it.

## Key terms

- set
- element
- function
- domain
- codomain
- logarithm

## Concepts and definitions

### Sets

A **set** is a collection of things, and the things in it are its **elements** (Hammack, 2018). Order does not matter and repeats do not count: $\lbrace 1, 2, 3 \rbrace$ and $\lbrace 3, 1, 2, 2 \rbrace$ are the same set.

| You write | You say |
|---|---|
| $3 \in A$ | 3 is an element of $A$ |
| $5 \notin A$ | 5 is not an element of $A$ |
| $A \subseteq B$ | every element of $A$ is also in $B$ |
| $\emptyset$ | the empty set, which has no elements |
| $\lvert A \rvert$ | the number of elements of a finite set $A$ |

Some sets of numbers appear so often that they have their own letters.

- $\mathbb{N}$: the natural numbers 1, 2, 3, and so on. This book starts them at 1, as Hammack (2018) does. Some other books include 0.
- $\mathbb{Z}$: the integers, which are the natural numbers, their negatives and 0.
- $\mathbb{R}$: the real numbers, which are all points on the number line, such as $-2$, $0.5$ and $\sqrt{2}$.

You can also describe a set by a condition. Read the colon as "such that":

$$
B = \lbrace x^2 : x \in \lbrace -2, -1, 0, 1, 2 \rbrace \rbrace = \lbrace 0, 1, 4 \rbrace
$$

In words: $B$ collects the squares of the five numbers, and each square is listed once.

### Functions

Think of a function as a machine with one rule: the same input always gives the same output.

> **Definition: function**
> A function $f$ from a set $A$ to a set $B$, written $f : A \to B$, gives each element $a$ of $A$ exactly one element $f(a)$ of $B$. The set $A$ is the **domain**. The set $B$ is the **codomain**. The set of outputs that actually occur is the **range** (Hammack, 2018).

For example, let $f : \mathbb{R} \to \mathbb{R}$ with $f(x) = x^2 + 1$. Then $f(3) = 10$ and $f(-3) = 10$. Two inputs may share one output. One input may never have two outputs. The codomain is $\mathbb{R}$, but the range contains only the numbers that are at least 1.

A function can take more than one input. $g(w, x) = wx$ takes two numbers and returns their product.

**Composition** means using the output of one function as the input of another. It is written $g \circ f$, and $(g \circ f)(x) = g(f(x))$. The function written on the right runs first. Let $f(x) = x + 1$ and $g(x) = 2x$.

- $g(f(3)) = g(4) = 8$
- $f(g(3)) = f(6) = 7$

The order matters. Later parts of the book build large models by composing many small functions.

> **Note:** A function in Python (see 00-02) is a set of named steps. It can print things or give different results for the same input, for example when it uses random numbers. A mathematical function cannot.

## Mathematical foundations

### Indices

When there are many values, we number them: $a_1, a_2, a_3, a_4$. The small number below is the **index**. It is a name tag, not an operation.

A raised number in parentheses is also an index. In this book $x^{(3)}$ means "the input of example 3", while $x^3$ means $x$ multiplied by itself three times.

Python counts from 0, so the first item of a list `a` is `a[0]` (Python Software Foundation, n.d.-b). The formula's $a_i$ is the code's `a[i - 1]`.

### Summation and product

The Greek capital sigma $\sum$ means "add up" (Hammack, 2018).

$$
\sum_{i=1}^{n} a_i = a_1 + a_2 + \cdots + a_n
$$

In words: let $i$ run from 1 to $n$ and add all the $a_i$. The letter $i$ is only a counter. Writing $k$ in its place changes nothing.

Three rules follow from ordinary arithmetic. Here $c$ does not depend on $i$.

$$
\sum_{i=1}^{n} c a_i = c \sum_{i=1}^{n} a_i
$$

$$
\sum_{i=1}^{n} (a_i + b_i) = \sum_{i=1}^{n} a_i + \sum_{i=1}^{n} b_i
$$

$$
\sum_{i=1}^{n} c = n c
$$

In words: a constant factor can move in front of the sum; a sum of pairs can be split into two sums; adding the same $c$ $n$ times gives $n$ times $c$.

The capital pi $\prod$ is the same idea for multiplication:

$$
\prod_{i=1}^{n} a_i = a_1 \times a_2 \times \cdots \times a_n
$$

The average of $n$ numbers is a sum divided by $n$:

$$
\bar{a} = \frac{1}{n} \sum_{i=1}^{n} a_i
$$

The bar over a letter, as in $\bar{a}$, means "average".

### Exponentials and logarithms

A power answers "what do I get if I multiply 2 by itself 3 times?": $2^3 = 8$. A **logarithm** asks the question backwards: "to what power must I raise 2 to get 8?" The answer is 3.

> **Definition: logarithm**
> For a base $b > 0$ with $b \neq 1$, and a number $x > 0$, $\log_b x$ is the number $y$ with $b^y = x$.

The **natural logarithm** uses the base $e \approx 2.71828$. In this book, $\log$ without a base means the natural logarithm. Other books write it $\ln$ (NIST, 2026). Python's `math.log(x)` is also the natural logarithm (Python Software Foundation, n.d.-a). The function $e^x$ is also written $\exp(x)$.

> **Simplification:** We use real numbers only. Logarithms of negative or complex numbers need complex analysis (NIST, 2026, §4.2), which this book does not use.

For positive $x$ and $y$ and any real $r$:

$$
\log (x y) = \log x + \log y
$$

$$
\log \left( x^r \right) = r \log x
$$

In words: the logarithm turns a product into a sum, and a power into a multiplication (NIST, 2026, §4.8, gives the general identities). Two special values are $\log 1 = 0$ and $\log e = 1$. A base can be changed by division (NIST, 2026, §4.2):

$$
\log_b x = \frac{\log x}{\log b}
$$

Why does machine learning use logarithms so much? A product of many probabilities becomes a very small number. Its logarithm is a sum of moderate numbers, which is easier to work with. And since $\log$ grows whenever its input grows, the input that makes $\log p$ largest also makes $p$ largest.

### The notation table of this book

This table is the reference for every chapter. Many entries are explained in later chapters; you do not need to know them now.

| Object or operation | Notation | Read as, or example |
|---|---|---|
| Scalar (a single number) | italic lowercase | $x$, $\eta$ ("eta") |
| Vector, a column by default | bold lowercase | $\mathbf{x} \in \mathbb{R}^d$ ([03-02](02-vectors-and-matrices.md)) |
| Matrix | bold uppercase | $\mathbf{W}$ ([03-02](02-vectors-and-matrices.md)) |
| Higher-order tensor | bold uppercase with a stated shape | $\mathbf{X}$ with shape $(n, c, h, w)$ (03-04 Tensors) |
| Set | italic uppercase | $A$, $B$ |
| Set of natural, integer, real numbers | blackboard bold | $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{R}$ |
| Function from one set to another | arrow | $f : A \to B$ |
| Composition | circle | $g \circ f$ |
| Sum, product | sigma, pi | $\sum_{i=1}^{n} a_i$, $\prod_{i=1}^{n} a_i$ |
| Dataset | calligraphic | $\mathcal{D} = \lbrace (\mathbf{x}^{(i)}, y^{(i)}) \rbrace_{i=1}^{n}$ |
| Example index | superscript in parentheses | $\mathbf{x}^{(i)}$ |
| Component index | subscript | $x_j$, $A_{ij}$ |
| Sizes: examples, features, classes, sequence length | italic lowercase, except $T$ | $n$, $d$, $k$, $T$ |
| Parameters, loss, prediction | theta, calligraphic L, hat | $\theta$, $\mathcal{L}$, $\hat{y}$ |
| Transpose, elementwise product | top, circled dot | $\mathbf{A}^\top$, $\odot$ |
| Expectation, density, probability of an event | | $\mathbb{E}[\cdot]$, $p(\cdot)$, $P(\cdot)$ (03-07 Probability) |
| Logarithm, natural unless a base is written | | $\log$, $\log_2$ |

The dot in $\mathbb{E}[\cdot]$ marks the place where an argument goes.

Data tables in this book put **examples first**: a data table has shape $(n, d)$, which means $n$ rows of examples and $d$ columns of features. Other books may choose differently. For instance, Deisenroth et al. (2020) write $N$ for the number of data points and $D$ for the number of dimensions, so check the notation table of whatever you read.

In the dataset notation, $\mathcal{D}$ is a collection of $n$ pairs, one input and one label each. Set braces are used by convention, although the examples are numbered and two of them may be equal.

## Step by step

Take the four numbers $a_1 = 2$, $a_2 = 4$, $a_3 = 6$, $a_4 = 8$.

**1. Sum.**

$$
\sum_{i=1}^{4} a_i = 2 + 4 + 6 + 8 = 20
$$

**2. Mean.** $\bar{a} = 20 / 4 = 5$.

**3. A sum with a rule inside.** Do the operation inside the sum for each $i$ first, then add.

| $i$ | $a_i$ | $a_i - \bar{a}$ | $(a_i - \bar{a})^2$ |
|---|---|---|---|
| 1 | 2 | −3 | 9 |
| 2 | 4 | −1 | 1 |
| 3 | 6 | 1 | 1 |
| 4 | 8 | 3 | 9 |

So $\sum_{i=1}^{4} (a_i - \bar{a})^2 = 20$. The mean squared error of [00-02](../00-orientation/02-how-machines-learn.md) is a sum of this kind, divided by $n$.

**4. Logarithm of a product.** The product is $\prod_{i=1}^{4} a_i = 2 \times 4 \times 6 \times 8 = 384$. By the product rule,

$$
\log 384 = \log 2 + \log 4 + \log 6 + \log 8
$$

The program below checks that both sides agree.

## Implementation from first principles

Save this as `notation.py` and run it as you did in 00-02. It uses a few things that 00-02 did not explain.

| Code | Meaning |
|---|---|
| `import math` | Load Python's standard mathematics module; `math.log` is then available |
| `math.log(x)`, `math.log2(x)` | Natural logarithm, and logarithm to base 2 |
| `math.isclose(u, v)` | `True` if `u` and `v` are equal except for a tiny rounding difference |
| `round(x, 6)` | `x` rounded to 6 decimal places |
| `x ** 2` | `x` to the power 2 |
| `a[0]` | The first item of the list `a`; positions count from 0 |
| `squared = []`, `squared.append(v)` | Start an empty list, then add `v` to its end |

```python
import math

a = [2.0, 4.0, 6.0, 8.0]
n = len(a)


def summation(values):
    total = 0.0  # an empty sum is 0
    for value in values:
        total = total + value
    return total


def product(values):
    result = 1.0  # an empty product is 1
    for value in values:
        result = result * value
    return result


mean = summation(a) / n
squared = []
for value in a:
    squared.append((value - mean) ** 2)

print("sum", summation(a))
print("mean", mean)
print("sum of squared differences", summation(squared))
print("product", product(a))

# the formula's a_1 is a[0] in Python
print("a_1", a[0], "a_n", a[n - 1])


def f(x):
    return x + 1


def g(x):
    return 2 * x


print("g(f(3))", g(f(3)), "f(g(3))", f(g(3)))

# the logarithm of a product equals the sum of the logarithms
log_of_product = math.log(product(a))
logs = []
for value in a:
    logs.append(math.log(value))
print("log of product", round(log_of_product, 6))
print("sum of logs", round(summation(logs), 6))
print("close", math.isclose(log_of_product, summation(logs)))
print("log base 2 of 8", math.log2(8.0))
```

**Expected output**

```text
sum 20.0
mean 5.0
sum of squared differences 20.0
product 384.0
a_1 2.0 a_n 8.0
g(f(3)) 8 f(g(3)) 7
log of product 5.950643
sum of logs 5.950643
close True
log base 2 of 8 3.0
```

Computers store most real numbers approximately, so two ways of computing the same value can differ in the last digits. That is why the program rounds the printed logarithms and compares them with `math.isclose` instead of `==`.

Python already has `sum` and `math.prod`. We wrote the loops to show what $\sum$ and $\prod$ do.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Your sum has one term too few or too many | The limits were misread | $\sum_{i=1}^{n}$ includes both $i = 1$ and $i = n$: it has $n$ terms |
| `IndexError: list index out of range` | Using the formula's index $n$ directly in Python | Use `a[i - 1]` for $a_i$ |
| $x^{(2)}$ computed as $x$ squared | An example index was read as a power | Parentheses in the superscript mean "example number" |
| $\sum_{i} (a_i)^2$ and $\left( \sum_{i} a_i \right)^2$ give different answers | They are different formulas | Square inside first, or sum first, as the brackets say |
| Splitting $\log (x + y)$ into $\log x + \log y$ | The product rule was applied to a sum | The rule holds for $\log (x y)$ only |
| `ValueError` from `math.log` | The input is 0 or negative | The logarithm needs a positive input |

## Summary

- A set collects elements. $\in$ means "is an element of".
- A function gives each input in its domain exactly one output. In $g \circ f$, $f$ runs first.
- $\sum$ adds and $\prod$ multiplies over an index. Formulas here count from 1; Python counts from 0.
- A logarithm asks for the exponent. It turns products into sums. Here $\log$ is the natural logarithm.
- The notation table fixes the meaning of symbols for the whole book, and data tables are $(n, d)$: examples first.

## Exercises

1. ★ Let $A = \lbrace 1, 2, 3, 4, 5 \rbrace$. List the elements of $\lbrace x \in A : x^2 > 5 \rbrace$. What is its size?
2. ★ Consider this rule: give each positive number $x$ a number $y$ that satisfies $y^2 = x$. Is it a function from the positive numbers to $\mathbb{R}$? Why or why not?
3. ★★ Let $f(x) = x - 2$ and $g(x) = x^2$. Compute $g(f(5))$ and $f(g(5))$.
4. ★★ Compute $\sum_{i=1}^{4} (2i + 1)$ by writing out the terms. Then check it with the rules for sums.
5. ★★ Without a computer, find $\log_2 32$, $\log_{10} 0.01$ and $\log (e^5)$.
6. ★★★ Show with the rules for logarithms that $\log \prod_{i=1}^{n} p_i = \sum_{i=1}^{n} \log p_i$ for positive $p_i$. Then, in `notation.py`, compute both sides for one thousand copies of 0.1. What happens, and why is the sum form useful?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The squares are 1, 4, 9, 16 and 25. Those greater than 5 come from 3, 4 and 5, so the set is $\lbrace 3, 4, 5 \rbrace$ and its size is 3.

</details>

<details markdown="1">
<summary>Solution 2</summary>

No. For $x = 4$ both $y = 2$ and $y = -2$ satisfy the rule, so one input would have two outputs. Requiring $y > 0$ makes it a function, the square root.

</details>

<details markdown="1">
<summary>Solution 3</summary>

$g(f(5)) = g(3) = 9$ and $f(g(5)) = f(25) = 23$.

</details>

<details markdown="1">
<summary>Solution 4</summary>

The terms are 3, 5, 7 and 9, with sum 24. By the rules: $2 \sum_{i=1}^{4} i + \sum_{i=1}^{4} 1 = 2 \times 10 + 4 = 24$.

</details>

<details markdown="1">
<summary>Solution 5</summary>

$\log_2 32 = 5$ because $2^5 = 32$. $\log_{10} 0.01 = -2$ because $10^{-2} = 0.01$. $\log (e^5) = 5 \log e = 5$.

</details>

<details markdown="1">
<summary>Solution 6</summary>

For two factors the product rule gives $\log (p_1 p_2) = \log p_1 + \log p_2$. Apply it again to add one factor at a time, until all $n$ factors are separated.

Add these lines to the end of `notation.py`. The expression `[0.1] * 1000` makes a list that holds 0.1 one thousand times.

<!-- ci: continues -->
```python
p = [0.1] * 1000
print(product(p))
logs = []
for value in p:
    logs.append(math.log(value))
print(round(summation(logs), 3))
```

**Expected output**

```text
0.0
-2302.585
```

The true product is $10^{-1000}$, which is positive but too small for Python's ordinary floating-point numbers, so it becomes 0, and `math.log(0.0)` would raise an error. The sum of logarithms stays an ordinary number. The chapter 03-10 Numerical stability treats this problem.

</details>

## References

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: other books use other letters for sizes, such as $N$ data points and $D$ dimensions (Table of Symbols; free PDF, draft of 2024-01-15).
- Hammack, R. (2018). *Book of proof* (3rd ed., edition 3.4). Richard Hammack. ISBN 978-0-9894721-2-8. https://richardhammack.github.io/BookOfProof/Main.pdf
  - Supports: sets, elements, set-builder notation and the natural numbers starting at 1 (Sec. 1.1); sigma notation (Sec. 1.8); functions, domain, codomain and range (Sec. 12.1, Definitions 12.1 and 12.2).
- NIST. (2026). *Digital library of mathematical functions* (Release 1.2.9, Secs. 4.2 and 4.8). National Institute of Standards and Technology. https://dlmf.nist.gov/4.2 · https://dlmf.nist.gov/4.8
  - Supports: the natural logarithm and its notation, logarithms to a general base and change of base (Sec. 4.2); identities for products and powers (Sec. 4.8).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: math*. https://docs.python.org/3.14/library/math.html
  - Supports: `math.log` with one argument returns the natural logarithm.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: sequence items are counted from 0 (Common Sequence Operations).

## Related chapters

- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md)
- [03-02 Vectors and matrices](02-vectors-and-matrices.md)
- [03-07 Probability](07-probability.md)
- [03-10 Numerical stability](10-numerical-stability.md)

[← 00-01 What is artificial intelligence?](../00-orientation/01-what-is-ai.md) · [Part 03](README.md) · [03-02 Vectors and matrices →](02-vectors-and-matrices.md)
