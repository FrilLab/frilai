# How does a machine learn?

[한국어](../../ko/00-orientation/02-how-machines-learn.md) · **English**

[← 00-01](01-what-is-ai.md) · [Part index](README.md) · [00-03 →](03-first-learning-algorithm.md)

## Learning objectives

After this chapter you will be able to:

- install the Python interpreter, open a terminal and run a script
- read and write a short loop and a short function
- explain an example, a label, a prediction and a loss, and compute the mean squared error (MSE) by hand
- choose a constant predictor by its training MSE
- compare it with a baseline, declared in advance, on the same held-out data, and explain why two examples are weak evidence

## Prerequisites

- 00-01 What is artificial intelligence?

You do not need any programming experience. The only mathematics is addition, subtraction, multiplication and division.

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 30 minutes of reading, plus setup. Each program ran in under 0.05 s with about 14 MB peak resident set size (RSS) on macOS arm64 (see the Verification Records); not yet measured on Linux or Windows | The Python interpreter only. No packages and no data |

### Set up: open a terminal and check Python

The **Python interpreter** is the program that reads Python code and carries it out. It may already be on your computer, so check before you install anything.

A **terminal** is a window in which you type a command, press Enter and read the reply.

- Windows: open the Start menu and search for **PowerShell**.
- macOS: open **Terminal** (in Applications, then Utilities).
- Linux: open the application called **Terminal** (the name differs between desktops).

Type the version check for your system and press Enter.

| Windows | macOS and Linux |
|---|---|
| `py --version` | `python3 --version` |

The reply is the word `Python` followed by a version number. If the number is 3.10 or later, skip the installation and go to "run your first script". If the terminal cannot find the command, or the number is lower than 3.10, install Python. Later parts of this book add libraries that it supports on Python 3.12 to 3.14, so the steps below install 3.14.

### Set up: install Python (only if needed)

> [!WARNING]
> Installing Python downloads software. Sizes here count 1 MB (megabyte) as 1,048,576 bytes, as the python.org release page does. As checked on 2026-12-22 for Python 3.14.11, the macOS installer is 71.7 MB and the Windows 64-bit installer is 31.8 MB. The other Windows route downloads the Python install manager (74.2 MB) and then a 64-bit runtime (31.8 MB). On Linux the size depends on the distribution. The installed size is larger and was not measured. Python is distributed under the [Python Software Foundation (PSF) License Version 2](https://docs.python.org/3.14/license.html) (Python Software Foundation, n.d.-c). Download only from [python.org](https://www.python.org/downloads/), the Microsoft Store entry that the Python documentation describes, or your Linux distribution.

| Operating system | What to do |
|---|---|
| Windows, install manager | Install the **Python install manager** from [python.org/downloads](https://www.python.org/downloads/) or the Microsoft Store. Then, before any other `py` command, type `py install 3.14`. If no runtime is installed, another `py` command can download the newest Python instead (Python Software Foundation, n.d.-a). Windows requires this kind of package (MSIX) to be signed, and the Store signs what it distributes (Microsoft, n.d.). `py install 3.14` installs the newest 3.14 release at that time |
| Windows, fixed version | Instead of the manager, download the **Windows installer (64-bit)** from the [Python 3.14.11 release page](https://www.python.org/downloads/release/python-31411/). Before you open it, run `Get-FileHash <downloaded file> -Algorithm SHA256` and compare the result with the SHA-256 (Secure Hash Algorithm, 256-bit) checksum on that page. In the installer, choose **Install Now**, which also installs the `py` launcher. The documentation calls this installer deprecated (Python Software Foundation, n.d.-a) |
| macOS | Download the **macOS installer** (`.pkg` file) from the [Python 3.14.11 release page](https://www.python.org/downloads/release/python-31411/). Run `shasum -a 256 <downloaded file>`, compare the result with the checksum on that page, then double-click the file and follow the steps (Python Software Foundation, n.d.-a; n.d.-c) |
| Linux | Most distributions already include Python. If yours does not, or it is older than 3.10, install a newer package with your distribution's package manager (Python Software Foundation, n.d.-a). Package managers normally verify signatures; APT (Advanced Package Tool), used by Debian and Ubuntu, checks a signed package index and the checksums of packages (Debian Project, n.d.) |

After installing, close the terminal, open it again and repeat the version check. If several versions are installed, `py -V:3.14 --version` on Windows, or `python3.14 --version` elsewhere, asks for 3.14 by name (Python Software Foundation, n.d.-a).

### Set up: run your first script

First, make a folder for this chapter and move into it. Type these two commands one at a time. They are the same on all three systems.

1. `mkdir frilai-00-02` makes the folder.
2. `cd frilai-00-02` moves the terminal into it ("change directory").

A **script** is a text file that contains code. Use a plain text editor, not a word processor. You can also use IDLE (Integrated Development and Learning Environment), the editor that comes bundled with Python (Python Software Foundation, n.d.-d). Create a file called `hello.py`, type the two lines below into it, and save it in the `frilai-00-02` folder as plain text in UTF-8 (Unicode Transformation Format, 8-bit, a standard way to store characters; it is Python's default for source files (Python Software Foundation, n.d.-b)). Check that the name does not end in `.py.txt`.

```python
# Lines that start with "#" are comments. Python ignores them.
print("hello from a script")
```

**Expected output**

```text
hello from a script
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 hello.py` (or `python3 hello.py` where `python3` is 3.10+; Windows: `py hello.py`)
> - **Observed**: `hello from a script` · wall time `0.03s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.6 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

To run it, type the command for your system in the terminal.

| Windows | macOS and Linux |
|---|---|
| `py hello.py` | `python3 hello.py` |

`print` writes what is inside the parentheses to the terminal. Run the other files in this chapter the same way, with their own names. If you change a file, save it before you run it again.

### Set up: a loop

A **loop** repeats the same steps for each item. Save this as `loop.py`.

```python
numbers = [3.0, 5.0, 10.0]  # a list: several values in order
total = 0.0  # a variable: a name for a value

for number in numbers:
    total = total + number  # indented lines belong to the loop
    print("added", number, "total is now", total)

print("sum", total)  # not indented: runs once, after the loop
```

**Expected output**

```text
added 3.0 total is now 3.0
added 5.0 total is now 8.0
added 10.0 total is now 18.0
sum 18.0
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 loop.py` (or `python3 loop.py` where `python3` is 3.10+; Windows: `py loop.py`)
> - **Observed**: 4 lines matching Expected output above · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.7 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

A `for` statement goes through the items in order (Python Software Foundation, n.d.-b). Read `for number in numbers:` as "for each value in the list, call it `number` and do the indented lines". The indentation (four spaces) is part of the code. Python uses it to decide which lines are repeated.

### Set up: a function

A **function** is a named set of steps. You give it inputs, and it gives back a result. Save this as `function.py`.

```python
def average(numbers):  # "def" defines a function named average
    total = 0.0
    for number in numbers:
        total = total + number
    return total / len(numbers)  # len gives the number of items


print(average([3.0, 5.0, 10.0]))  # calling the function
print(average([2.0, 4.0]))
```

**Expected output**

```text
6.0
3.0
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 function.py` (or `python3 function.py` where `python3` is 3.10+; Windows: `py function.py`)
> - **Observed**: `6.0` / `3.0` · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.7 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

Defining a function does not run it. It runs each time you **call** it by writing its name with inputs in parentheses (Python Software Foundation, n.d.-b).

## Motivation and intuition

Imagine a box. You put a number in, and another number comes out. You do not know the rule inside, but you have written down a few pairs of what went in and what came out. You want to guess the output for later inputs.

In machine learning (ML), we do not write the rule by hand. We choose a set of possible rules, measure how wrong each one is on the pairs we have, and keep the least wrong one. That choice from data is the "learning" in this chapter.

We use the simplest possible set of rules: ignore the input and always answer with the same number. It is too simple to be useful for most problems, but it shows every step of learning and evaluation with nothing hidden.

## Key terms

- example
- label
- prediction
- model
- constant predictor
- training data
- held-out data
- loss function
- mean squared error (MSE)
- baseline
- generalization
- interpreter, terminal, script, loop, function

## Concepts and definitions

> **Definition: example and label**
> An example is one observation: an input $x$ and the output $y$ that was seen for it. The output $y$ is the label. Statistics books often call it the response.

> **Definition: model and prediction**
> A model is a rule that takes an input and produces an output. That output is the prediction, written $\hat{y}$ ("y hat"). It can differ from the label.

> **Definition: constant predictor**
> A constant predictor makes the same prediction $c$ for every input: $\hat{y} = c$.

> **Definition: training data and held-out data**
> Training data are the examples used to choose the model. Held-out data are examples kept aside: they are not used to choose the model, only to evaluate it (James et al., 2023).

> **Definition: loss function**
> A loss function turns the difference between predictions and labels into one number. A smaller number means a better fit to those examples under that loss.

> **Definition: baseline**
> A baseline is a simple method that other results are compared with; a predictor that always answers with a constant is a common one (scikit-learn developers, n.d.). In this book it is declared before the held-out results are looked at.

> **Definition: generalization**
> Generalization is how well a model does on new examples from the same source that were not used to choose it (James et al., 2023).

> **Simplification:** Here "learning" means picking one of three numbers by trying each. Real models usually have many adjustable numbers, too many to try one by one. Chapter 00-03 adjusts two numbers step by step with another method.

### The data for this chapter

The data are made up for teaching. They describe nothing real. Chapter 00-03 uses exactly the same examples, the same held-out inputs and the same baseline.

| Set | Example | Input $x$ | Label $y$ |
|---|---|---|---|
| Training | 1 | 1.0 | 0.0 |
| Training | 2 | 3.0 | 2.0 |
| Held-out | 1 | 1.5 | 0.0 |
| Held-out | 2 | 2.5 | 0.0 |

The rules, fixed before any result is computed:

- **Candidates:** $c$ is one of 0.0, 1.0 or 2.0.
- **Selection:** choose the candidate with the lowest training MSE.
- **Baseline:** always predict 0.0, the "predict nothing" guess.
- **Evaluation:** score the chosen constant and the baseline on the same two held-out examples.

A constant predictor does not use $x$. The inputs are listed so that a later model, which does use them, can be scored on the same examples.

## Mathematical foundations

Number the examples $1$ to $n$. The label of example $i$ is $`y^{(i)}`$ and the prediction for it is $`\hat{y}^{(i)}`$. The number in parentheses is an index, not a power.

The **error** of one prediction is $`\hat{y}^{(i)} - y^{(i)}`$. The mean squared error squares each error and then takes the average (James et al., 2023):

```math
\mathrm{MSE} = \frac{1}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right)^2
```

In words: for every example, subtract the label from the prediction and multiply the result by itself; add these up; divide by the number of examples. The symbol $\sum$ means "add up".

Squaring does two things. An error of $-1$ and an error of $+1$ both count as $1$, so they cannot cancel. A large error counts much more than a small one: an error of $2$ counts as $4$.

For a constant predictor, $`\hat{y}^{(i)} = c`$ for every example.

## Step by step

**1. Training MSE of each candidate.** The training labels are 0 and 2.

| $c$ | Errors | Squared errors | Training MSE |
|---|---|---|---|
| 0 | 0, −2 | 0, 4 | (0 + 4) / 2 = 2 |
| 1 | 1, −1 | 1, 1 | (1 + 1) / 2 = 1 |
| 2 | 2, 0 | 4, 0 | (4 + 0) / 2 = 2 |

**2. Selection.** The lowest training MSE is 1, so the selected constant is $c = 1$. Only training data were used.

**3. Held-out comparison.** The held-out labels are 0 and 0.

| Predictor | Errors | Held-out MSE |
|---|---|---|
| Selected constant, 1 | 1, 1 | (1 + 1) / 2 = 1 |
| Baseline, 0 | 0, 0 | (0 + 0) / 2 = 0 |

**4. Conclusion.** The baseline does better on the held-out examples than the constant that we learned. A low training MSE does not guarantee a low MSE on unseen examples (James et al., 2023). We report that result as it is. We do not switch to 0 and call it our learned model: that would use the held-out data to choose, and then they would no longer be held out.

The number 0 was also a candidate, and training rejected it. The two sets of labels simply differ: the training labels average 1, and the held-out labels average 0.

**Why two held-out examples are weak evidence.** Suppose the second held-out label had been 2 instead of 0. Then the selected constant would have errors 1 and −1 (MSE 1), and the baseline would have errors 0 and −2 (MSE 2). Changing one label reverses which predictor looks better. With so few examples, we cannot say which one would do better on new examples. A real evaluation uses many more held-out examples, collected in a way that matches where the model will be used.

A second caution: chapter 00-03 will look at these two held-out examples again. Comparing methods on them is fine for teaching. If we started adjusting a method until its held-out number improved, the examples would have become part of choosing the model.

## Implementation from first principles

Save this as `constant_predictor.py`. It does the calculation above and then checks two things separately: the selection, which uses training data only, and the held-out comparison.

```python
# Data: a list of (input x, label y) pairs
train_examples = [(1.0, 0.0), (3.0, 2.0)]
heldout_examples = [(1.5, 0.0), (2.5, 0.0)]  # never used to choose

# Fixed before looking at any result
candidates = [0.0, 1.0, 2.0]
baseline = 0.0


def mean_squared_error(constant, examples):
    total = 0.0
    for x, y in examples:
        error = constant - y  # a constant predictor ignores x
        total = total + error * error
    return total / len(examples)


# Selection: training data only
training_losses = []
best = None  # None means "nothing chosen yet"
best_loss = None
for candidate in candidates:
    loss = mean_squared_error(candidate, train_examples)
    training_losses.append(loss)  # add to the end of the list
    print("candidate", candidate, "training MSE", loss)
    if best is None or loss < best_loss:
        best = candidate
        best_loss = loss
print("selected constant", best)

# Check 1: selection by training MSE
assert training_losses == [2.0, 1.0, 2.0]
assert best == 1.0
print("check 1 passed: selection by training MSE")

# Held-out comparison, with the same examples for both
selected_loss = mean_squared_error(best, heldout_examples)
baseline_loss = mean_squared_error(baseline, heldout_examples)
print("held-out MSE of selected constant", selected_loss)
print("held-out MSE of baseline", baseline_loss)

# Check 2: held-out comparison with the baseline
assert selected_loss == 1.0
assert baseline_loss == 0.0
print("check 2 passed: held-out comparison with the baseline")
```

**Expected output**

```text
candidate 0.0 training MSE 2.0
candidate 1.0 training MSE 1.0
candidate 2.0 training MSE 2.0
selected constant 1.0
check 1 passed: selection by training MSE
held-out MSE of selected constant 1.0
held-out MSE of baseline 0.0
check 2 passed: held-out comparison with the baseline
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 constant_predictor.py` (or `python3 constant_predictor.py` where `python3` is 3.10+; Windows: `py constant_predictor.py`)
> - **Observed**: 8 lines matching Expected output above; both `assert` checks passed · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.9 MB`)
> - **Acceptable variation**: exact output (all values are exact in IEEE 754 binary64); wall time and memory vary by platform

| Code | Meaning |
|---|---|
| `(1.0, 0.0)` | One example: input 1.0, label 0.0 |
| `for x, y in examples:` | Take one example at a time and name its two parts `x` and `y` |
| `constant - y` | Error, $\hat{y} - y$ |
| `total / len(examples)` | Divide by $n$, giving the MSE |
| `if best is None or loss < best_loss:` | Run the indented lines for the first candidate, or when this loss is lower than the best so far. After a tie, the earlier candidate stays |
| `assert ...` | Stop with an error if the statement is false. It says nothing when the statement is true |

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| The terminal says it cannot find `python3` or `py` | Python is not installed, or the terminal was open during installation | Install Python, then close and reopen the terminal. On Windows use `py` |
| The message says that the file does not exist | The terminal is in another folder, or the file was saved as `.py.txt` | Run `cd` to the folder that holds the file, and check the file name |
| `IndentationError` | A line inside a loop or function is not indented consistently | Use four spaces for each level |
| The held-out MSE is used to pick the constant | Selection and evaluation are mixed up | Choose with `train_examples` only |
| "The model learned, so it must beat the baseline" | A lower training loss does not guarantee a lower held-out loss | Report both numbers, whichever is better |
| `AssertionError` after you changed the data | The checks expect the original data | While you experiment, remove the `assert` lines and the two `print` lines that say "passed" |

## Summary

- An example pairs an input with a label. A model turns an input into a prediction.
- MSE is the average of the squared errors.
- Here, learning means choosing the candidate with the lowest training MSE. It selects 1.
- The baseline (always 0) was declared before the results, and both were scored on the same held-out examples.
- The baseline won on the held-out examples (MSE 0 against 1). A lower training loss does not promise a lower held-out loss.
- Two held-out examples are very weak evidence: one changed label can reverse the result.

## Exercises

1. ★ In your own words, what are an example, a label and a loss? Which data choose the constant?
2. ★★ In `function.py`, what does `average([1.0, 2.0, 6.0])` return? Work it out by hand, then add a line that prints it and run the file.
3. ★★ Compute the training MSE for $c = 0.5$ and $c = 1.5$ by hand. If they were added to the candidates, would the selection change?
4. ★★ Suppose the held-out labels are 0 and 2. Compute both held-out MSE values. What can you conclude?
5. ★★★ Replace the squared error with the absolute error (the error with its minus sign removed; in Python, `abs(error)`). Compute the three training losses by hand. Which candidate would the program select, and why?

## Solutions

<details>
<summary>Solution 1</summary>

An example is one observed input together with its output. The label is that output. A loss is a single number that says how far predictions are from labels. The training data choose the constant; the held-out data do not.

</details>

<details>
<summary>Solution 2</summary>

(1 + 2 + 6) / 3 = 3, so it returns 3.0. The line to add is `print(average([1.0, 2.0, 6.0]))`, with no indentation.

</details>

<details>
<summary>Solution 3</summary>

For 0.5 the errors are 0.5 and −1.5, so the MSE is (0.25 + 2.25) / 2 = 1.25. For 1.5 the errors are 1.5 and −0.5, so the MSE is also 1.25. Both are higher than 1, so the selected constant stays 1.

</details>

<details>
<summary>Solution 4</summary>

The selected constant, 1, has errors 1 and −1, so its MSE is 1. The baseline, 0, has errors 0 and −2, so its MSE is 2. On these two examples the selected constant does better. Compared with the chapter's labels, only one label changed and the order reversed, so neither result is strong evidence.

</details>

<details>
<summary>Solution 5</summary>

The absolute errors are 0 and 2 for candidate 0, 1 and 1 for candidate 1, and 2 and 0 for candidate 2. All three averages are 1. The program keeps the first candidate when losses tie, because `loss < best_loss` is false for an equal loss, so it selects 0.0. The loss function is part of the definition of "best": changing it can change what is learned.

To try it, replace `total = total + error * error` with `total = total + abs(error)`, and remove the `assert` lines and the two `print` lines that say "passed".

</details>

## References

- Debian Project. (n.d.). *apt-secure(8)*, Debian trixie manual pages. https://manpages.debian.org/trixie/apt/apt-secure.8.en.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261209023116/https://manpages.debian.org/trixie/apt/apt-secure.8.en.html)
  - Supports: APT checks a signed archive index and package checksums (it does not review signatures at package level).
  - Verified: 2026-12-22, drafting AI agent, against the trixie page. Independent check pending.
- James, G., Witten, D., Hastie, T., Tibshirani, R., and Taylor, J. (2023). *An introduction to statistical learning with applications in Python*. Springer. https://doi.org/10.1007/978-3-031-38747-0 · https://www.statlearning.com/
  - Supports: mean squared error, training MSE and test MSE on previously unseen data, and that the lowest training MSE does not guarantee the lowest test MSE (Sec. 2.2.1, Eqs. 2.5 and 2.6; authors' free PDF, first printing, July 5, 2023).
  - Verified: 2026-12-22, drafting AI agent, against the authors' PDF; Crossref showed no update notice for the DOI. A separate agent review (Sentinel) the same day retrieved it and checked the locators.
- Microsoft. (n.d.). *Sign an MSIX package*, Microsoft Learn. https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview · [archived copy](https://web.archive.org/web/20261219074939/https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview)
  - Supports: Windows requires MSIX packages to be signed, and Microsoft Store distribution is signed by the Store on submission (introduction and Signing options).
  - Verified: 2026-12-22, drafting AI agent, against the live page, accessed that day. Independent check pending.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Python setup and usage*. https://docs.python.org/3.14/using/unix.html · https://docs.python.org/3.14/using/windows.html · https://docs.python.org/3.14/using/mac.html
  - Supports: Python on Linux distributions (Unix, Sec. 2.1.1); the Python install manager and the `py` command (Windows, Secs. 4.1.1, 4.1.2, 4.1.5 and 4.11); the macOS installer and running a script (macOS, Secs. 5.1.1 and 5.1.2).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) the same day checked the sections cited in the first draft; Secs. 4.1.5 and 4.11 were added afterwards and await that check.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python tutorial*. https://docs.python.org/3.14/tutorial/controlflow.html · https://docs.python.org/3.14/tutorial/interpreter.html
  - Supports: `for` statements (Sec. 4.2), defining functions (Sec. 4.8) and UTF-8 as the default source encoding (Sec. 2.2.1).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) the same day retrieved it and checked the locators.
- Python Software Foundation. (n.d.-c). *Python 3.14.11 release page*. https://www.python.org/downloads/release/python-31411/ · [archived copy](https://web.archive.org/web/20261220005027/https://www.python.org/downloads/release/python-31411/) · https://docs.python.org/3.14/license.html
  - Supports: sizes and published SHA-256 checksums of the macOS installer and the Windows 64-bit installer (Files table), and the PSF License Version 2 (license page). The install manager and runtime sizes come from the server's reported length of [`python-manager-26.5.msix`](https://www.python.org/ftp/python/pymanager/python-manager-26.5.msix) and [`python-3.14.11-amd64.zip`](https://www.python.org/ftp/python/3.14.11/python-3.14.11-amd64.zip).
  - Verified: 2026-12-22, drafting AI agent, against the live page and the servers' response headers; the archived copy was not compared. A separate agent review (Sentinel) the same day reported the release page's installer sizes and checksums.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: IDLE, Python editor and shell*. https://docs.python.org/3.14/library/idle.html
  - Supports: IDLE is Python's Integrated Development and Learning Environment (introduction).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14 page. Independent check pending.
- scikit-learn developers. (n.d.). *`sklearn.dummy.DummyRegressor`, scikit-learn 1.8 documentation*. https://scikit-learn.org/1.8/modules/generated/sklearn.dummy.DummyRegressor.html
  - Supports: a predictor that follows a simple rule, including a constant, is used as a baseline to compare other regressors with (class description and `strategy` parameter).
  - Verified: 2026-12-22, drafting AI agent, against the 1.8 page. A separate agent review (Sentinel) the same day retrieved it and checked the locators.

## Related chapters

- 00-01 What is artificial intelligence?
- 00-03 A first learning algorithm
- 05-02 Linear regression (the full derivation of the update rule that 00-03 introduces)

[← 00-01](01-what-is-ai.md) · [Part index](README.md) · [00-03 →](03-first-learning-algorithm.md)
