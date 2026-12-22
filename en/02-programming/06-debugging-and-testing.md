# Debugging and testing

[한국어](../../ko/02-programming/06-debugging-and-testing.md) · **English**

← 02-05 NumPy arrays · [Part 02](README.md) · [02-07 Files and text encoding →](07-files-and-text-encoding.md)

## Learning objectives

After this chapter you will be able to:

- read a traceback and find the line where a program failed
- handle an error you expect with `try` and `except`
- pause a program with `breakpoint()` and inspect it in the debugger
- state what must be true with `assert`
- write tests with `unittest` and read their results

## Prerequisites

- [02-02 Python data structures](02-python-data-structures.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-02-06` and then `cd frilai-02-06`, and run each file with `python3 <file name>` (on Windows, `py <file name>`).

## Motivation and intuition

Programs are wrong more often than they are right, at first. That is normal. What matters is how quickly you can find out **that** something is wrong and **where**.

There are two kinds of failure:

- The program **stops** with an error report. The report tells you where to look.
- The program **finishes** and prints a wrong answer. Nothing tells you. This kind is more dangerous, and in machine learning it is common: a wrong line can still produce numbers that look reasonable.

Debugging is finding the cause of a failure. Testing is checking, again and again and automatically, that the program still does what it should.

## Key terms

- bug
- exception
- traceback
- debugger
- breakpoint
- assertion
- unit test
- test case

## Concepts and definitions

> **Definition: bug and debugging**
> A bug is a mistake in a program that makes it behave differently from what was intended. Debugging is the work of finding and removing bugs.

> **Definition: exception and traceback**
> An exception is an error that Python detects while a program runs (Python Software Foundation, n.d.-a). A traceback is the report of which calls were in progress when the exception happened.

### Reading a traceback

Save this as `average.py`. It has a problem on purpose.

<!-- ci: expect-error=ZeroDivisionError -->
```python
def average(values):
    total = sum(values)
    return total / len(values)


scores = []  # an empty list
print(average(scores))
```

Running it with Python 3.14 printed the report below. The folder in the `File` lines is the folder that holds your file, and other Python versions may mark the lines a little differently.

```text
Traceback (most recent call last):
  File "/private/tmp/frilai-02-06/average.py", line 7, in <module>
    print(average(scores))
          ~~~~~~~^^^^^^^^
  File "/private/tmp/frilai-02-06/average.py", line 3, in average
    return total / len(values)
           ~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

The built-in `sum` adds up the items of a list. Read the report **from the bottom**:

1. The last line names the exception type and gives a message: `ZeroDivisionError: division by zero`.
2. The lines just above show the exact line that failed: line 3, inside `average`.
3. Further up is the line that called it: line 7. "Most recent call last" means the order runs from the outermost call to the innermost one.

The failing line is not always the line with the mistake. Here line 3 is where the division happens, but the cause is that the list given on line 6 is empty.

These are the exception types you will meet most often (Python Software Foundation, n.d.-b):

| Type | Typical cause |
|---|---|
| `SyntaxError` | The code is not valid Python, so none of it runs |
| `NameError` | A name that does not exist, often a spelling mistake |
| `TypeError` | A value of the wrong type, such as `"3" + 1` |
| `ValueError` | The right type but an unusable value, such as `int("abc")` |
| `IndexError` | A position outside a sequence |
| `KeyError` | A key that a dictionary (see [02-02](02-python-data-structures.md)) does not have |
| `ZeroDivisionError` | Division by zero |

### Handling an expected exception

Some failures are expected. A file may hold a word where a number should be. You can catch that exception and decide what to do (Python Software Foundation, n.d.-a). Save this as `catch.py`.

```python
texts = ["12", "7", "seven", "30"]
numbers = []
for text in texts:
    try:
        numbers.append(int(text))  # may raise ValueError
    except ValueError:
        print("skipped:", text)

print(numbers)
```

**Expected output**

```text
skipped: seven
[12, 7, 30]
```

Python runs the `try` block. If a `ValueError` happens there, it jumps to the `except` block and then carries on. Name the exception you expect. A bare `except:` also hides mistakes you did not expect.

Your own code can report a problem in the same way. The statement `raise ValueError("lengths differ")` raises a `ValueError` with that message.

### When there is no error message

This function should return the largest number. Save it as `largest.py`.

```python
def largest(values):
    best = 0
    for value in values:
        if value > best:
            best = value
    return best


print(largest([3, 9, 4]))
print(largest([-3, -1, -7]))
```

**Expected output**

```text
9
0
```

The second answer is wrong: 0 is not even in the list. A dependable way to proceed:

1. **Reproduce** the failure with an input that always shows it.
2. **Shrink** the input until you can follow it by hand.
3. **Look inside**: compare what the program does with what you expected.
4. **Fix** the cause, not the symptom.
5. **Keep a test**, so that the same bug cannot return unnoticed.

The simplest way to look inside is to print values. In an f-string, `{name=}` prints the name together with the value (Python Software Foundation, n.d.-c).

```python
def largest(values):
    best = 0
    for value in values:
        print(f"{value=} {best=}")  # temporary: remove it afterwards
        if value > best:
            best = value
    return best


print(largest([-3, -1]))
```

**Expected output**

```text
value=-3 best=0
value=-1 best=0
0
```

`best` starts at 0, which is larger than every negative number. The fix is to start from the first item, `best = values[0]`.

### The debugger

> **Definition: debugger and breakpoint**
> A debugger is a tool that pauses a running program so that you can inspect it and run it step by step. A breakpoint is a place where it pauses.

Python comes with a debugger called `pdb`. The built-in function `breakpoint()` pauses the program at that line and starts it (Python Software Foundation, n.d.-d). Save this as `pause.py`.

<!-- ci: skip: waits for the reader to type debugger commands -->
```python
def largest(values):
    best = 0
    for value in values:
        breakpoint()  # pause here on every pass
        if value > best:
            best = value
    return best


print(largest([-3, -1]))
```

At the `(Pdb)` prompt you type short commands (Python Software Foundation, n.d.-d):

| Command | Meaning |
|---|---|
| `p expression` | Print the value of an expression |
| `l` | List the code around the current line |
| `n` | Run the next line, without going into the function it calls |
| `s` | Step into the function that the line calls |
| `w` | Show where you are: the calls in progress |
| `c` | Continue until the next breakpoint |
| `q` | Quit the debugger and stop the program |

This is a session with `pause.py` under Python 3.14. The text after each `(Pdb)` is what was typed. Folder names and some details differ between computers and versions.

```text
> /private/tmp/frilai-02-06/pause.py(4)largest()
-> breakpoint()  # pause here on every pass
(Pdb) l
  1  	def largest(values):
  2  	    best = 0
  3  	    for value in values:
  4  ->	        breakpoint()  # pause here on every pass
  5  	        if value > best:
  6  	            best = value
  7  	    return best
  8  	
  9  	
 10  	print(largest([-3, -1]))
[EOF]
(Pdb) p value, best
(-3, 0)
(Pdb) n
> /private/tmp/frilai-02-06/pause.py(5)largest()
-> if value > best:
(Pdb) p value > best
False
(Pdb) c
> /private/tmp/frilai-02-06/pause.py(4)largest()
-> breakpoint()  # pause here on every pass
(Pdb) p value, best
(-1, 0)
(Pdb) q
Quitting pdb will kill the process. Quit anyway? [y/n] y
```

The arrow `->` marks the line that runs **next**, not one that has already run.

### Assertions

> **Definition: assertion**
> An assertion is a statement that a condition must be true at this point. In Python, `assert condition, message` raises `AssertionError` when the condition is false (Python Software Foundation, n.d.-e).

An assertion turns a silent wrong answer into a loud failure near its cause. In the next program, the line that starts with `return [` is a list comprehension ([02-02](02-python-data-structures.md)): it builds a new list by dividing each value by `total`. Save this as `check.py`.

<!-- ci: expect-error=AssertionError -->
```python
def normalize(values):
    total = sum(values)
    assert total > 0, "the values must add up to more than zero"
    return [value / total for value in values]


print(normalize([0, 0]))
```

The last line of the traceback is:

```text
AssertionError: the values must add up to more than zero
```

> **Warning:** Python skips `assert` statements when it is started with the `-O` option (Python Software Foundation, n.d.-f). Use assertions to catch programming mistakes. To reject bad input from a user or a file, use an `if` and `raise ValueError("...")`, which always runs.

## Step by step

The **median** is the middle value of a sorted list. The built-in `sorted` returns a new list with the items in ascending order. When the number of values is even, it is the average of the two middle ones. Here is an attempt. Save it as `median.py`.

```python
def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    return ordered[middle]


print(median([5, 1, 3]))
print(median([4, 1, 3, 2]))
```

**Expected output**

```text
3
3
```

**Reproduce and shrink.** `[5, 1, 3]` is right. `[4, 1, 3, 2]` should give 2.5. An even shorter failing input is `[1, 2]`, where 1.5 is expected.

**Look inside** by hand:

| Input | `ordered` | `len // 2` | Returned | Expected |
|---|---|---|---|---|
| `[5, 1, 3]` | [1, 3, 5] | 1 | 3 | 3 |
| `[1, 2]` | [1, 2] | 1 | 2 | 1.5 |
| `[4, 1, 3, 2]` | [1, 2, 3, 4] | 2 | 3 | 2.5 |

**Find the cause.** For an even length the function returns only the upper of the two middle values.

**Fix and check again.** Save this as `median_fixed.py`.

```python
def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:  # odd length
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


print(median([5, 1, 3]))
print(median([1, 2]))
print(median([4, 1, 3, 2]))
```

**Expected output**

```text
3
1.5
2.5
```

## Implementation from first principles

Checking printed numbers by eye does not scale. Let the computer compare. A test is a function that uses `assert` to compare a result with the expected answer. A small loop can run all tests and report on each one. Save this as `tiny_tests.py`.

```python
def mean_squared_error(predictions, labels):
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


def test_perfect_prediction():
    assert mean_squared_error([1, 2], [1, 2]) == 0


def test_known_value():
    assert mean_squared_error([1, 1], [0, 2]) == 1


def test_lengths_must_match():
    try:
        mean_squared_error([1], [1, 5])
    except ValueError:
        return  # this is what we wanted
    assert False, "no error for lists of different length"


tests = [test_perfect_prediction, test_known_value, test_lengths_must_match]
for test in tests:
    try:
        test()
        print("pass", test.__name__)
    except AssertionError as error:
        print("FAIL", test.__name__, "-", error)
```

**Expected output**

```text
pass test_perfect_prediction
pass test_known_value
FAIL test_lengths_must_match - no error for lists of different length
```

In `except AssertionError as error:`, the words `as error` give the exception the name `error`, so that the program can print its message. Here `zip` pairs the items of two lists, `test.__name__` is the name of a function, and `assert False` always fails. `zip` stops at the end of the shorter one without complaint (Python Software Foundation, n.d.-g). The third test found exactly that. The repair is one line:

```python
def mean_squared_error(predictions, labels):
    if len(predictions) != len(labels):
        raise ValueError("lengths differ")
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


try:
    mean_squared_error([1], [1, 5])
except ValueError as error:
    print("ValueError:", error)
```

**Expected output**

```text
ValueError: lengths differ
```

## Practical implementation

> **Definition: unit test and test case**
> A unit test checks one small part of a program, usually one function. In `unittest`, a test case is the unit of testing: it checks for a specific response to a particular set of inputs (Python Software Foundation, n.d.-h).

The standard library module `unittest` does the work of our loop and much more. An `import` line makes a module available; chapter 02-03 explains modules. Save this as `test_mse.py`.

<!-- ci: no-output -->
```python
import unittest


def mean_squared_error(predictions, labels):
    if len(predictions) != len(labels):
        raise ValueError("lengths differ")
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


class TestMeanSquaredError(unittest.TestCase):
    def test_perfect_prediction(self):
        self.assertEqual(mean_squared_error([1, 2], [1, 2]), 0)

    def test_fractions(self):
        result = mean_squared_error([0.1, 0.2], [0.0, 0.0])
        self.assertAlmostEqual(result, 0.025)  # floats: "close enough"

    def test_lengths_must_match(self):
        with self.assertRaises(ValueError):
            mean_squared_error([1], [1, 5])


if __name__ == "__main__":
    unittest.main()
```

The pieces:

- `class TestMeanSquaredError(unittest.TestCase):` groups related tests. The class derives from `unittest.TestCase`, which means that it gets everything a `TestCase` can do, such as `assertEqual`. For now, read `class` as "a named group of functions" and `self` as the first parameter every one of them needs.
- `with self.assertRaises(ValueError):` passes only if the indented lines below raise a `ValueError`.
- A method is a function defined inside a class. A method whose name starts with `test` is a test (Python Software Foundation, n.d.-h).
- `assertEqual`, `assertAlmostEqual` and `assertRaises` compare and report. `assertAlmostEqual` rounds the difference to 7 decimal places by default.
- `if __name__ == "__main__":` means "only when this file is run directly".

Running `python3 test_mse.py` printed this. The time on the `Ran` line changes from run to run.

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

Each dot is a test that passed. `F` marks a failed assertion and `E` marks an unexpected exception.

A test is only useful if it can fail. This program tests the old `median` that was wrong. It runs the tests itself and prints only what does not change between runs. Save it as `test_median.py`.

```python
import io
import unittest


def median(values):
    ordered = sorted(values)
    return ordered[len(ordered) // 2]  # the bug is still here


class TestMedian(unittest.TestCase):
    def test_odd_length(self):
        self.assertEqual(median([5, 1, 3]), 3)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            median([])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMedian)
report = io.StringIO()  # collect the text report instead of showing it
result = unittest.TextTestRunner(stream=report).run(suite)

print("ran:", result.testsRun)
for test, _ in result.failures:  # an assertion was false
    print("failure:", test.id().split(".")[-1])  # the part after the last dot
for test, _ in result.errors:  # another exception happened
    print("error:", test.id().split(".")[-1])
print("all passed:", result.wasSuccessful())
```

**Expected output**

```text
ran: 3
failure: test_even_length
error: test_empty_list
all passed: False
```

`test.id()` returns the full name of a test, with its parts joined by dots, and `split(".")[-1]` keeps the last part, the method name. `io.StringIO()` is a text file that lives in memory, and `_` is the usual name for a value that is not used.

A **failure** means the code ran and gave the wrong answer. An **error** means it raised an exception that the test did not expect: here `IndexError` instead of `ValueError`.

In larger projects, tests live in their own files whose names start with `test`, and `python3 -m unittest` finds and runs them (Python Software Foundation, n.d.-h).

> **Note:** Passing tests show that the program is right for the inputs you tried, not for all inputs. Choose inputs that are likely to break it: an empty list, one item, negative numbers, an even and an odd length.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| You read the top of a traceback and get lost | The most useful line is at the bottom | Read the last line first, then move up |
| A bug hides and the program carries on | A bare `except:` catches everything | Catch the exception type you expect |
| A check disappears in some runs | `assert` is skipped with `-O` | Use `if` and `raise` for input checks |
| `unittest` reports `Ran 0 tests` | Method names do not start with `test`, or the class does not derive from `unittest.TestCase` | Rename the method, or fix the class line |
| A float test fails on a tiny difference | `assertEqual` asks for exact equality | Use `assertAlmostEqual` |
| The program stops at a `(Pdb)` prompt | A `breakpoint()` was left in the code | Type `c` or `q`, then delete the line |

## Summary

- A traceback is read from the bottom: exception type and message first, then the line, then the callers.
- Catch only the exceptions you expect.
- When the answer is wrong without an error, reproduce, shrink, look inside, fix and keep a test.
- `breakpoint()` pauses a program in the debugger, where `p`, `n`, `s` and `c` do most of the work.
- `assert` states what must be true. It is not a way to validate input.
- `unittest` runs tests automatically and separates failures from errors.

## Exercises

1. ★ A traceback ends with `KeyError: 'age'`. What kind of object was probably being used, and what went wrong?
2. ★★ Write a function `safe_ratio(a, b)` that returns `a / b`, or `None` when `b` is zero. Use `try` and `except`.
3. ★★ This function should count the even numbers in a list, but it returns 1 for `[2, 4, 5]` instead of 2. Find the bug and fix it:

   ```text
   def count_even(values):
       count = 0
       for v in values:
           if v % 2 == 0:
               count = 1
       return count
   ```
4. ★★ Write three `assert` statements that test `count_even` from exercise 3 after the fix, including an empty list.
5. ★★★ Write a `unittest.TestCase` for the fixed `median` with a test for odd length, even length and a single value. Run it in a way that prints only the number of tests and whether they all passed.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

A dictionary. The program asked for the key `'age'` and the dictionary does not have it. Check the spelling of the key and what the dictionary really holds.

</details>

<details markdown="1">
<summary>Solution 2</summary>

```python
def safe_ratio(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(safe_ratio(6, 3))
print(safe_ratio(1, 0))
```

**Expected output**

```text
2.0
None
```

</details>

<details markdown="1">
<summary>Solution 3</summary>

`count = 1` sets the counter to 1 again on every even number. It must add to the counter: `count = count + 1`.

```python
def count_even(values):
    count = 0
    for v in values:
        if v % 2 == 0:
            count = count + 1
    return count


print(count_even([2, 4, 5]))
```

**Expected output**

```text
2
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

A passing `assert` prints nothing.

<!-- ci: no-output -->
```python
def count_even(values):
    count = 0
    for v in values:
        if v % 2 == 0:
            count = count + 1
    return count


assert count_even([2, 4, 5]) == 2
assert count_even([1, 3]) == 0
assert count_even([]) == 0
```

</details>

<details markdown="1">
<summary>Solution 5</summary>

```python
import io
import unittest


def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


class TestMedian(unittest.TestCase):
    def test_odd_length(self):
        self.assertEqual(median([5, 1, 3]), 3)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_single_value(self):
        self.assertEqual(median([7]), 7)


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMedian)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, result.wasSuccessful())
```

**Expected output**

```text
3 True
```

</details>

## References

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Errors and exceptions*. https://docs.python.org/3.14/tutorial/errors.html
  - Supports: exceptions are errors detected during execution; reading the error message; `try` and `except` (Secs. 8.2 and 8.3).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in exceptions*. https://docs.python.org/3.14/builtins/exceptions.html
  - Supports: the meaning of each exception type in the table (section "Concrete exceptions").
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: the `=` specifier in formatted string literals (Sec. 7.1.1).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: pdb — The Python debugger*. https://docs.python.org/3.14/library/pdb.html
  - Supports: entering the debugger with `breakpoint()`; the commands `p`, `l`, `n`, `s`, `w`, `c` and `q` (section "Debugger commands").
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Simple statements*. https://docs.python.org/3.14/reference/simple_stmts.html
  - Supports: the `assert` statement and when it is skipped (Sec. 7.3).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: Command line and environment*. https://docs.python.org/3.14/using/cmdline.html
  - Supports: the `-O` option removes `assert` statements (option "-O").
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: `zip` stops when the shortest input is exhausted (entry "zip").
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: unittest — Unit testing framework*. https://docs.python.org/3.14/library/unittest.html
  - Supports: test case, the `test` naming convention, assert methods (section "Basic example"), the default of 7 places for `assertAlmostEqual`, and test discovery (section "Test Discovery").

## Related chapters

- [02-01 Python basics](01-python-basics.md)
- [02-03 Modules and environments](03-modules-and-environments.md)
- [02-07 Files and text encoding](07-files-and-text-encoding.md)

← 02-05 NumPy arrays · [Part 02](README.md) · [02-07 Files and text encoding →](07-files-and-text-encoding.md)
