# Python basics

[한국어](../../ko/02-programming/01-python-basics.md) · **English**

[← 00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md) · [Part 02](README.md) · [02-02 Python data structures →](02-python-data-structures.md)

## Learning objectives

After this chapter you will be able to:

- run a script and predict the order in which its lines are carried out
- tell the basic types of values apart and predict the result of simple arithmetic and comparisons
- name values with variables and build readable output with f-strings
- choose between actions with `if`, `elif` and `else`
- repeat actions with `for` and `while` loops
- write a function with parameters and a return value, and explain how `return` differs from `print`

## Prerequisites

- [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md)

You have already run programs in Part 00. This chapter slows down and explains the pieces they were made of.

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.12 to 3.14; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

If you do not have Python yet, install Python 3.14.11 by following the on-ramp in [00-02](../00-orientation/02-how-machines-learn.md#set-up-open-a-terminal-and-check-python). Make a folder for this chapter with `mkdir frilai-02-01` and then `cd frilai-02-01`. Save each program below as a file in that folder and run it with `python3 <file name>` (on Windows, `py <file name>`).

## Motivation and intuition

A program is a list of instructions written for a computer. Python reads your file from top to bottom and carries the instructions out one at a time.

That would make for very short programs. Three tools change the order:

- **choosing**: carry out some lines only when something is true
- **repeating**: carry out the same lines many times
- **calling**: jump to a named group of lines, then come back

With these three tools and a few kinds of values you can write every program in Part 00, and most of the programs in this book.

## Key terms

- value
- type
- variable
- expression
- statement
- condition
- argument
- return value

The words interpreter, script, loop and function were introduced in [00-02](../00-orientation/02-how-machines-learn.md).

## Concepts and definitions

> **Definition: value and type**
> A value is a piece of data, such as `3`, `0.5` or `"cat"`. Its type says what kind of data it is and which operations it supports (Python Software Foundation, n.d.-a).

> **Definition: expression and statement**
> An expression is a piece of code that produces a value, such as `2 + 3`. A statement is an instruction that Python carries out, such as an assignment, an `if` or a `for`.

### Running a script

A script runs when you give its file name to the interpreter (Python Software Foundation, n.d.-b). Save this as `order.py`.

```python
# Lines run from top to bottom, one at a time
print("first")
print("second")
print(2 + 3)  # the expression is worked out, then printed
```

**Expected output**

```text
first
second
5
```

A `#` starts a comment. Python ignores the rest of that line. If Python cannot carry out a line, it stops and prints an error report. Read the last line of the report first: it names the kind of error (Python Software Foundation, n.d.-c). Chapter 02-06 covers error reports in detail.

### Values and types

Save this as `values.py`.

```python
# type() reports the type of a value
print(type(7))  # int: a whole number
print(type(7.0))  # float: a number with a decimal point
print(type("7"))  # str: text (a "string")
print(type(True))  # bool: True or False
print(type(None))  # None: "no value"

print(7 / 2)  # division always gives a float
print(7 // 2)  # floor division: rounds down to a whole number
print(7 % 2)  # remainder
print(2 ** 10)  # power
print(2 + 3 * 4)  # * is done before +
print((2 + 3) * 4)
print(0.1 + 0.2)
```

**Expected output**

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
3.5
3
1
1024
14
20
0.30000000000000004
```

The last line is not a bug in your program. A computer stores a `float` in binary, and most decimal fractions such as 0.1 can only be stored approximately (Python Software Foundation, n.d.-d). So do not test two floats with `==` after arithmetic. Test that they are close, as 00-03 did with a tolerance. Chapter 01-02 explains how numbers are stored.

### Variables and assignment

> **Definition: variable**
> A variable is a name that refers to a value. An assignment statement, written with `=`, makes a name refer to a value.

Read `=` as "now refers to", not as "equals". Python works out the right side first and then gives the result the name on the left. Save this as `variables.py`.

```python
count = 3
price = 2.5
total = count * price  # the right side is worked out first
print(total)

count = count + 1  # the old value of count is used on the right
print(count)
print(total)  # total does not change by itself

a, b = 1, 2
a, b = b, a  # swap: both right-hand values are read first
print(a, b)
```

**Expected output**

```text
7.5
4
7.5
2 1
```

`total` stayed 7.5 after `count` changed. An assignment stores the result of the calculation, not the formula.

Names may contain letters, digits and `_`, and may not start with a digit. Upper and lower case differ: `Total` and `total` are two names (Python Software Foundation, n.d.-e). Choose names that say what the value means.

### Text

Text values are called strings and are written in quotes (Python Software Foundation, n.d.-f). Save this as `text.py`.

```python
name = "Mina"
score = 87.456
print("Hello, " + name)  # + joins two strings
print("-" * 10)  # * repeats a string
print(len(name))  # number of characters
print(f"{name} scored {score:.1f}")  # f-string: {} holds an expression

typed = "42"  # text that looks like a number
print(typed + "1")
print(int(typed) + 1)  # int() converts text to a whole number
print(float("2.5") * 2)
```

**Expected output**

```text
Hello, Mina
----------
4
Mina scored 87.5
421
43
5.0
```

An f-string is a string with an `f` before the quote. Each `{...}` is replaced by the value of the expression inside it, and `:.1f` asks for one digit after the decimal point (Python Software Foundation, n.d.-g).

The line `typed + "1"` shows why types matter: `+` joins strings but adds numbers.

### Conditions

> **Definition: condition**
> A condition is an expression whose truth decides what the program does next.

The comparisons are `==` (equal), `!=` (not equal), `<`, `<=`, `>` and `>=`. Combine conditions with `and`, `or` and `not` (Python Software Foundation, n.d.-h). Save this as `branch.py`.

```python
temperature = 23

if temperature >= 30:
    print("hot")
elif temperature >= 15:  # checked only if the test above was False
    print("mild")
else:
    print("cold")

print(temperature == 23)
print(10 <= temperature < 20)  # comparisons can be chained
print(temperature > 0 and temperature % 2 == 1)

name = ""
if not name:  # an empty string counts as False
    print("no name given")
```

**Expected output**

```text
mild
True
False
True
no name given
```

Three rules to remember:

1. The colon `:` ends the `if` line, and the indented lines below belong to it. Use four spaces.
2. Python checks the tests from the top and runs only the first branch whose test is true (Python Software Foundation, n.d.-i).
3. `=` assigns a value. `==` compares two values.

Some values count as false in a condition even though they are not `False`: `0`, `0.0`, `""`, `None` and empty collections such as `[]` (Python Software Foundation, n.d.-a).

### Loops

A `for` loop takes the items of a sequence one by one. `range(n)` produces the whole numbers from 0 to `n - 1`; the end value is left out (Python Software Foundation, n.d.-i). A `while` loop repeats as long as its condition is true (Python Software Foundation, n.d.-f). Save this as `loops.py`.

```python
for i in range(3):  # 0, 1, 2
    print("i is", i)

print(list(range(2, 11, 3)))  # start, end (left out), step

value = 100
steps = 0
while value > 1:  # repeat while the condition is True
    value = value // 2
    steps = steps + 1
print("halved", steps, "times")

for number in [4, 7, -1, 9]:
    if number < 0:
        break  # leave the loop at once
    if number % 2 == 0:
        continue  # skip to the next item
    print("odd", number)
```

**Expected output**

```text
i is 0
i is 1
i is 2
[2, 5, 8]
halved 6 times
odd 7
```

Use `for` when you know what you are going through. Use `while` when you only know the condition for stopping. In a `while` loop, something inside the loop must eventually make the condition false. If a program never ends, press Ctrl+C in the terminal to stop it.

### Functions

> **Definition: parameter, argument and return value**
> A parameter is a name listed in a function's definition. An argument is the value you pass when you call the function. The return value is what the call hands back.

In [00-03](../00-orientation/03-first-learning-algorithm.md), "parameter" also meant a number that training adjusts, such as $w$. The two uses are different; the context tells you which is meant.

Save this as `functions.py`.

```python
def rectangle_area(width, height):  # width and height are parameters
    area = width * height  # area exists only inside the function
    return area


def greet(name, greeting="Hello"):  # greeting has a default value
    print(f"{greeting}, {name}")


result = rectangle_area(3, 4)  # 3 and 4 are arguments
print(result + 1)

greet("Mina")
greet("Jun", greeting="Welcome")  # a keyword argument

nothing = greet("Sora")  # greet has no return statement
print(nothing)
```

**Expected output**

```text
13
Hello, Mina
Welcome, Jun
Hello, Sora
None
```

`print` shows something to a person. `return` gives a value back to the program, so that other code can use it. A function without a `return` statement returns `None` (Python Software Foundation, n.d.-i).

A name assigned inside a function is **local**: it exists only while the function runs (Python Software Foundation, n.d.-i). Here `area` cannot be used outside `rectangle_area`.

## Step by step

Following a program by hand, one line at a time, is the surest way to understand it. This program finds the largest number in a list. Save it as `largest.py`.

```python
numbers = [3, 8, 2, 11, 5]
largest = numbers[0]  # [0] is the first item
for number in numbers[1:]:  # [1:] is everything after the first
    if number > largest:
        largest = number
    print("saw", number, "largest so far", largest)
print("answer", largest)
```

**Expected output**

```text
saw 8 largest so far 8
saw 2 largest so far 8
saw 11 largest so far 11
saw 5 largest so far 11
answer 11
```

By hand, keep one row for each pass through the loop:

| Pass | `number` | Is `number > largest`? | `largest` after the pass |
|---|---|---|---|
| start | — | — | 3 |
| 1 | 8 | yes | 8 |
| 2 | 2 | no | 8 |
| 3 | 11 | yes | 11 |
| 4 | 5 | no | 11 |

The table and the output agree. When they do not, the first row where they differ shows where your understanding and the program part ways. Lists are explained fully in [02-02](02-python-data-structures.md).

## Implementation from first principles

Now combine everything. Suppose a program gives each message a score from 0 to 1, and a person has marked which messages are spam. We call a message spam when its score reaches a **threshold**, and we want the threshold that agrees most often with the person. The scores and labels are made up for teaching.

This is the idea of 00-02 again: try several candidates and keep the one that does best on the training data. Save this as `threshold.py`.

```python
# Each pair is (score, label). Label True means "spam"
train = [(0.1, False), (0.3, False), (0.4, True), (0.7, True), (0.9, True), (0.2, False)]


def predict(score, threshold):
    return score >= threshold  # the comparison is already True or False


def count_correct(data, threshold):
    correct = 0
    for score, label in data:
        if predict(score, threshold) == label:
            correct = correct + 1
    return correct


best_threshold = None
best_correct = -1
for threshold in [0.2, 0.35, 0.5, 0.8]:
    correct = count_correct(train, threshold)
    print(f"threshold {threshold:.2f}: {correct} of {len(train)} correct")
    if correct > best_correct:  # keep the first of the best
        best_threshold = threshold
        best_correct = correct

print("chosen threshold", best_threshold)
```

**Expected output**

```text
threshold 0.20: 4 of 6 correct
threshold 0.35: 6 of 6 correct
threshold 0.50: 5 of 6 correct
threshold 0.80: 4 of 6 correct
chosen threshold 0.35
```

Read it from the bottom up. The loop tries each threshold. `count_correct` counts agreements for one threshold. `predict` makes one decision. Each function does one job and has a name that says which.

Six of six on the training data says nothing certain about new messages. As in 00-02, you would need held-out examples to check that.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `SyntaxError` on an `if`, `for` or `def` line | The colon `:` is missing | End the line with `:` |
| `IndentationError` | The lines of a block are indented unevenly, or not at all | Indent every line of the block by four spaces |
| `SyntaxError` at `if x = 3:` | `=` assigns; it does not compare | Write `==` |
| `NameError` | The name is misspelled, used before assignment, or local to a function | Check spelling, order and where the name was assigned |
| `TypeError` from `"3" + 1` | A string and a number cannot be added | Convert with `int("3")` or `str(1)` |
| A function's result is `None` | The function prints the value but does not return it | Use `return` |
| The program never ends | The condition of a `while` loop never becomes false | Press Ctrl+C, then change a value inside the loop |

## Summary

- Python carries out a script from top to bottom; choosing, repeating and calling change the order.
- Every value has a type. `int`, `float`, `str`, `bool` and `None` are the basic ones here.
- `=` gives a value a name. `==` compares.
- `if`, `elif` and `else` run the first branch whose test is true. Indentation marks what belongs to it.
- `for` goes through a sequence. `while` repeats while a condition is true.
- A function takes arguments and returns a value. `print` only displays.

## Exercises

1. ★ Give the type of each value: `5`, `5.0`, `"5"`, `5 > 3`, `10 / 5`.
2. ★ Without running it, say what this prints: `x = 4`, then `y = x * 2`, then `x = 10`, then `print(x, y)`.
3. ★★ Write a function `grade(score)` that returns `"A"` for 90 or more, `"B"` for 80 or more, and `"C"` otherwise. Test it on 95, 90, 89 and 10.
4. ★★ Write a loop that adds up the whole numbers from 1 to 100 and prints the total. Then check it with the formula $n(n+1)/2$.
5. ★★★ Write a function `is_prime(n)` that returns `True` if the whole number `n` is at least 2 and has no divisor other than 1 and itself. Use it to print the primes below 30.

## Solutions

<details>
<summary>Solution 1</summary>

`int`, `float`, `str`, `bool`, `float`. Division with `/` gives a `float` even when the result is a whole number.

</details>

<details>
<summary>Solution 2</summary>

It prints `10 8`. `y` was worked out when `x` was 4, and changing `x` later does not change `y`.

</details>

<details>
<summary>Solution 3</summary>

```python
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "C"


for score in [95, 90, 89, 10]:
    print(score, grade(score))
```

**Expected output**

```text
95 A
90 A
89 B
10 C
```

The order of the tests matters. If `score >= 80` came first, 95 would get a `"B"`.

</details>

<details>
<summary>Solution 4</summary>

```python
total = 0
for number in range(1, 101):  # 101 is left out
    total = total + number

print(total)
print(100 * 101 // 2)
```

**Expected output**

```text
5050
5050
```

</details>

<details>
<summary>Solution 5</summary>

```python
def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False  # return also ends the loop
    return True


primes = []
for number in range(30):
    if is_prime(number):
        primes.append(number)
print(primes)
```

**Expected output**

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

The loop tries every possible divisor, which is simple but slow for large numbers. Chapter 02-04 discusses how to compare the cost of methods.

</details>

## References

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: types and their operations; values that count as false (section "Truth Value Testing").
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Using the Python interpreter*. https://docs.python.org/3.14/tutorial/interpreter.html
  - Supports: giving the interpreter a file name runs that script (Sec. 2.1).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Errors and exceptions*. https://docs.python.org/3.14/tutorial/errors.html
  - Supports: syntax errors and exceptions; the last line of an error message indicates what happened (Secs. 8.1 and 8.2).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Floating-point arithmetic: issues and limitations*. https://docs.python.org/3.14/tutorial/floatingpoint.html
  - Supports: floating-point numbers are stored as binary fractions, so most decimal fractions are only approximated (chapter 15, introduction).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Lexical analysis*. https://docs.python.org/3.14/reference/lexical_analysis.html
  - Supports: which characters names may contain and that names are case-sensitive (section "Names (identifiers and keywords)").
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: An informal introduction to Python*. https://docs.python.org/3.14/tutorial/introduction.html
  - Supports: strings in quotes, joining and repeating them (Sec. 3.1.2); the `while` loop (Sec. 3.2).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: formatted string literals and format specifiers (Sec. 7.1.1).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: Data structures*. https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: comparisons, chaining, and the operators `and`, `or` and `not` (Sec. 5.7).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-i). *Python 3.14 documentation: More control flow tools*. https://docs.python.org/3.14/tutorial/controlflow.html
  - Supports: `if` (Sec. 4.1), `for` (Sec. 4.2), `range` (Sec. 4.3), `break` and `continue` (Sec. 4.4), functions, local names and returning `None` (Sec. 4.8), default and keyword arguments (Secs. 4.9.1 and 4.9.2).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.

## Related chapters

- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md)
- [00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md)
- [02-02 Python data structures](02-python-data-structures.md)
- 02-03 Modules and environments
- 02-06 Debugging and testing

[← 00-03 A first learning algorithm](../00-orientation/03-first-learning-algorithm.md) · [Part 02](README.md) · [02-02 Python data structures →](02-python-data-structures.md)
