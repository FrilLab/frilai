# Python data structures

[한국어](../../ko/02-programming/02-python-data-structures.md) · **English**

[← 02-01 Python basics](01-python-basics.md) · [Part 02](README.md) · [02-03 Modules and environments →](03-modules-and-environments.md)

## Learning objectives

After this chapter you will be able to:

- read, change and slice a list
- group values in a tuple and unpack them into names
- look up, add and count with a dictionary
- remove duplicates and compare groups with a set
- write a list, dictionary or set comprehension
- predict when a change made through one name is visible through another

## Prerequisites

- [02-01 Python basics](01-python-basics.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-02-02` and then `cd frilai-02-02`, and run each file with `python3 <file name>` (on Windows, `py <file name>`).

## Motivation and intuition

One variable holds one value. Real work has many: thousands of scores, a vocabulary of words, a count for each label. A **data structure** is a way to keep many values together so that you can get at them again.

Different questions call for different structures:

| Question | Structure | Picture |
|---|---|---|
| What is the third item? | list | a numbered row of boxes |
| Which values belong together as one record? | tuple | a sealed envelope |
| What is the value for this name? | dictionary | a phone book |
| Have I seen this before? | set | a bag with no copies |

## Key terms

- list
- index
- slice
- tuple
- dictionary
- key
- set
- comprehension
- mutability
- shallow copy

## Concepts and definitions

> **Definition: mutable and immutable**
> A mutable object can be changed after it is created. An immutable object cannot (Python Software Foundation, n.d.-a). Lists, dictionaries and sets are mutable. Numbers, strings and tuples are immutable.

Mutability is the idea that explains most surprises in this chapter, so keep it in mind.

### Lists

> **Definition: list and index**
> A list is a mutable sequence of values in order. An index is the position of an item, counted from 0 (Python Software Foundation, n.d.-b).

Save this as `lists.py`.

```python
colors = ["red", "green", "blue"]
print(colors[0])  # the first item has index 0
print(colors[-1])  # -1 counts from the end
print(len(colors))

colors[1] = "yellow"  # replace an item
colors.append("black")  # add at the end
print(colors)

print(colors[1:3])  # a slice: from index 1 up to, not including, 3
print(colors[:2])  # from the start
print(colors[2:])  # to the end
print(colors[::2])  # every second item
print(colors[::-1])  # a step of -1 walks backwards

last = colors.pop()  # remove the last item and return it
print(last, colors)
print("red" in colors)

numbers = [3, 1, 2]
print(sorted(numbers))  # a new sorted list
print(numbers)  # the original is unchanged
numbers.sort()  # sorts this list itself and returns None
print(numbers)
```

**Expected output**

```text
red
blue
3
['red', 'yellow', 'blue', 'black']
['yellow', 'blue']
['red', 'yellow']
['blue', 'black']
['red', 'blue']
['black', 'blue', 'yellow', 'red']
black ['red', 'yellow', 'blue']
True
[1, 2, 3]
[3, 1, 2]
[1, 2, 3]
```

A slice is written `[start:stop:step]`. `start` is included, `stop` is not, and `step` says how far to move each time (Python Software Foundation, n.d.-d). Any of the three may be left out. So `colors[::2]` takes every second item, and `colors[::-1]` walks from the end to the start, which gives a reversed copy.

A slice makes a new list. An index that does not exist, such as `colors[10]`, stops the program with an `IndexError`.

### Tuples

> **Definition: tuple**
> A tuple is an immutable sequence of values (Python Software Foundation, n.d.-c).

Use a tuple for values that belong together and should not change, such as one (input, label) pair. Save this as `tuples.py`.

```python
point = (3, 5)
print(point[0])

x, y = point  # unpacking: one name for each item
print(x + y)

single = (7,)  # the comma makes a tuple of one item
not_a_tuple = (7)  # this is just the number 7
print(type(single))
print(type(not_a_tuple))

examples = [("cat", 1), ("dog", 0)]
for word, label in examples:  # unpack in a loop
    print(word, label)


def smallest_and_largest(values):
    # min and max find the smallest and largest
    return min(values), max(values)  # returns a tuple


low, high = smallest_and_largest([4, 9, 1])
print(low, high)
```

**Expected output**

```text
3
8
<class 'tuple'>
<class 'int'>
cat 1
dog 0
1 9
```

### Dictionaries

> **Definition: dictionary and key**
> A dictionary maps each key to a value. Keys are unique within one dictionary (Python Software Foundation, n.d.-c).

You look a value up by its key, not by a position. Save this as `dicts.py`.

```python
ages = {"Mina": 31, "Jun": 25}
print(ages["Mina"])  # look up by key

ages["Sora"] = 40  # add a new key
ages["Jun"] = 26  # replace the value of an existing key
print(ages)
print("Jun" in ages)  # "in" tests the keys
print(ages.get("Tae"))  # no such key: None instead of an error
print(ages.get("Tae", 0))  # or a value you choose

for name, age in ages.items():  # key and value together
    print(name, age)

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

**Expected output**

```text
31
{'Mina': 31, 'Jun': 26, 'Sora': 40}
True
None
0
Mina 31
Jun 26
Sora 40
{'b': 1, 'a': 3, 'n': 2}
```

`ages["Tae"]` would stop the program with a `KeyError`. A dictionary keeps its keys in the order they were first added (Python Software Foundation, n.d.-d).

A key must be hashable, which for now means: use numbers, strings, or tuples of these. A list cannot be a key, because it can change (Python Software Foundation, n.d.-c).

The last loop is the counting pattern: "take the current count, or 0 if there is none, and add 1".

### Sets

> **Definition: set**
> A set is an unordered collection with no duplicate items (Python Software Foundation, n.d.-c).

Save this as `sets.py`.

```python
words = ["to", "be", "or", "not", "to", "be"]
unique = set(words)  # duplicates disappear
print(len(words), len(unique))
print(sorted(unique))  # sort before printing: a set has no fixed order

train_words = {"cat", "dog", "bird"}
new_words = {"dog", "fish"}
print(sorted(train_words & new_words))  # in both
print(sorted(train_words | new_words))  # in either
print(sorted(new_words - train_words))  # new, not seen in training

empty_set = set()  # {} would make an empty dictionary
print(type(empty_set), type({}))
```

**Expected output**

```text
6 4
['be', 'not', 'or', 'to']
['dog']
['bird', 'cat', 'dog', 'fish']
['fish']
<class 'set'> <class 'dict'>
```

Because a set has no order, you cannot write `unique[0]`. Use a set to ask "is this in there?" and to remove duplicates.

### Comprehensions

> **Definition: comprehension**
> A comprehension builds a new list, set or dictionary from the items of another collection in a single expression (Python Software Foundation, n.d.-e).

Start with a loop you already know:

```python
squares = []
for n in range(5):
    squares.append(n * n)
print(squares)
```

**Expected output**

```text
[0, 1, 4, 9, 16]
```

The comprehension says the same thing in one line: `[what to keep for each item]`. Save this as `comprehensions.py`.

```python
squares = [n * n for n in range(5)]
print(squares)

even_squares = [n * n for n in range(10) if n % 2 == 0]  # with a filter
print(even_squares)

words = ["Apple", "Banana", "Cherry"]
lengths = {word: len(word) for word in words}  # a dictionary
print(lengths)

initials = {word[0] for word in ["ant", "bee", "ape"]}  # a set
print(sorted(initials))
```

**Expected output**

```text
[0, 1, 4, 9, 16]
[0, 4, 16, 36, 64]
{'Apple': 5, 'Banana': 6, 'Cherry': 6}
['a', 'b']
```

If a comprehension becomes hard to read, write the loop instead.

### Mutability: two names, one object

Assignment does not copy an object. It only gives the object another name (Python Software Foundation, n.d.-f). Save this as `aliasing.py`.

```python
a = [1, 2, 3]
b = a  # b is another name for the same list
c = a.copy()  # c is a new list with the same items

a.append(4)
print(a)
print(b)  # changed too
print(c)  # unchanged
print(a is b, a is c)  # "is" asks: the same object?
print(a == c)  # "==" asks: equal contents?
```

**Expected output**

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
[1, 2, 3]
True False
False
```

After `b = a` there is one list with two names.

```mermaid
flowchart LR
  a["name a"] --> L1["list: 1, 2, 3, 4"]
  b["name b"] --> L1
  c["name c"] --> L2["list: 1, 2, 3"]
```

**Text description:** the names `a` and `b` both point to one list holding 1, 2, 3 and 4. The name `c` points to a separate list holding 1, 2 and 3.

The same happens when you pass a list to a function: the function receives the same object, not a copy (Python Software Foundation, n.d.-g). Save this as `function_change.py`.

```python
def add_end(items):
    items.append("end")  # changes the caller's list


def with_end(items):
    return items + ["end"]  # builds a new list


first = ["start"]
add_end(first)
print(first)

second = ["start"]
result = with_end(second)
print(second, result)
```

**Expected output**

```text
['start', 'end']
['start'] ['start', 'end']
```

Prefer the second style unless changing the argument is the purpose of the function.

### Copies of nested lists

> **Definition: shallow copy and deep copy**
> A shallow copy is a new container that holds the same inner objects. A deep copy also copies the inner objects, all the way down (Python Software Foundation, n.d.-f).

A list of lists is often used as a table of rows. Save this as `nested.py`.

```python
import copy  # a standard-library module

grid = [[0, 0], [0, 0]]
shallow = grid.copy()  # new outer list, same inner lists
deep = copy.deepcopy(grid)  # inner lists are copied too

grid[0][0] = 9
print(shallow)
print(deep)

wrong = [[0] * 2] * 3  # one inner list, repeated three times
wrong[0][0] = 9
print(wrong)

right = [[0] * 2 for row in range(3)]  # three separate inner lists
right[0][0] = 9
print(right)
```

**Expected output**

```text
[[9, 0], [0, 0]]
[[0, 0], [0, 0]]
[[9, 0], [9, 0], [9, 0]]
[[9, 0], [0, 0], [0, 0]]
```

The third result surprises many people: `* 3` repeats a reference to one inner list, so a change shows in every row (Python Software Foundation, n.d.-h). The `import` statement is explained in 02-03.

## Step by step

Trace this program by hand before you read the answer.

```python
x = [10, 20]
y = x
x = x + [30]
y.append(40)
print(x)
print(y)
```

**Expected output**

```text
[10, 20, 30]
[10, 20, 40]
```

| Line | What happens | `x` | `y` |
|---|---|---|---|
| `x = [10, 20]` | A list is created | [10, 20] | — |
| `y = x` | A second name for the same list | [10, 20] | same list |
| `x = x + [30]` | `+` builds a **new** list, and `x` now names it | [10, 20, 30] (new) | [10, 20] |
| `y.append(40)` | The old list is changed | [10, 20, 30] | [10, 20, 40] |

There are two different actions here. **Assigning** to a name makes it refer to something else and leaves other names alone. **Mutating** an object, for example with `append`, is visible through every name that refers to it.

## Implementation from first principles

Text-processing programs often start by building a **vocabulary**: a numbered list of the different words in some text. This program uses all four structures. The sentences are made up.

```python
sentences = [
    "the cat sat",
    "the dog sat",
    "the cat ran",
]

counts = {}  # word -> how many times it appears
for sentence in sentences:
    for word in sentence.split():  # split() cuts at spaces
        counts[word] = counts.get(word, 0) + 1

vocabulary = sorted(counts)  # sorting a dictionary sorts its keys
word_to_id = {word: i for i, word in enumerate(vocabulary)}

print(counts)
print(vocabulary)
print(word_to_id)

encoded = [[word_to_id[word] for word in s.split()] for s in sentences]
print(encoded)

first_words = set(sentences[0].split())
second_words = set(sentences[1].split())
print(sorted(first_words & second_words))

pairs = sorted((-n, word) for word, n in counts.items())  # tuples
for negative_count, word in pairs[:3]:  # three most frequent
    print(word, -negative_count)
```

**Expected output**

```text
{'the': 3, 'cat': 2, 'sat': 2, 'dog': 1, 'ran': 1}
['cat', 'dog', 'ran', 'sat', 'the']
{'cat': 0, 'dog': 1, 'ran': 2, 'sat': 3, 'the': 4}
[[4, 0, 3], [4, 1, 3], [4, 0, 2]]
['sat', 'the']
the 3
cat 2
sat 2
```

Three new tools appear. `enumerate` gives each item together with its position. Tuples are compared item by item, so sorting `(-n, word)` puts the largest count first and breaks ties alphabetically (Python Software Foundation, n.d.-c). The expression inside `sorted(...)` is like a comprehension without the brackets.

> **Simplification:** We split text at spaces. Real text has punctuation, and in Korean a word often carries particles attached to it. Chapter 08-02 covers tokenization.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `IndexError` | The index is past the end; the last index is `len(x) - 1` | Check the length, or use `x[-1]` for the last item |
| `KeyError` | The key is not in the dictionary | Test with `in`, or use `get` |
| A list "changes by itself" | Two names refer to one list | Make a copy with `.copy()` when you need a separate one |
| Changing one row changes all rows | The table was built with `[[0] * n] * m` | Build it with a comprehension |
| A variable becomes `None` after sorting | `x = x.sort()` keeps the return value of `sort` | Write `x.sort()` alone, or `x = sorted(x)` |
| `TypeError` when using a list as a key or set item | Lists are mutable and not hashable | Use a tuple |
| A function's default list keeps growing between calls | A default value is created once, when the function is defined | Use `None` as the default and create the list inside (exercise 5) |

## Summary

- A list is an ordered, mutable sequence; indexes start at 0 and slices make new lists.
- A tuple is an immutable group of values that you can unpack into names.
- A dictionary maps unique keys to values and keeps insertion order.
- A set holds unique items with no order.
- A comprehension builds a collection from another in one expression.
- Assignment and function calls share objects. Copy when you need independence, and use a deep copy for nested data.

## Exercises

1. ★ Which of list, tuple, dictionary and set would you use for: the daily temperatures of a week; the price of each product by name; the different visitors of a site; a fixed (latitude, longitude) pair?
2. ★★ Given `letters = ["a", "b", "c", "d", "e"]`, write expressions for the first two items, the last two items, and the list in reverse order.
3. ★★ Given `marks = {"Mina": 92, "Jun": 67, "Sora": 80}`, use a comprehension to make the list of names with a mark of 80 or more, sorted by name.
4. ★★ Without running it, say what this prints: `p = [1, 2]`, `q = [p, p]`, `p.append(3)`, `print(q)`.
5. ★★★ The function below is meant to start with an empty basket each time. Predict the output, explain it, and fix it: `def add(item, basket=[]): basket.append(item); return basket`, called as `print(add("apple"))` then `print(add("pear"))`.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

A list (order matters, and there can be repeats); a dictionary (name to price); a set (no duplicates); a tuple (two values that belong together and do not change).

</details>

<details markdown="1">
<summary>Solution 2</summary>

```python
letters = ["a", "b", "c", "d", "e"]
print(letters[:2])
print(letters[-2:])
print(letters[::-1])  # a step of -1 walks backwards
```

**Expected output**

```text
['a', 'b']
['d', 'e']
['e', 'd', 'c', 'b', 'a']
```

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
marks = {"Mina": 92, "Jun": 67, "Sora": 80}
passed = sorted([name for name, mark in marks.items() if mark >= 80])
print(passed)
```

**Expected output**

```text
['Mina', 'Sora']
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

It prints `[[1, 2, 3], [1, 2, 3]]`. Both items of `q` are the same list as `p`, so the appended 3 is visible in both places.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The default list is created once, when the function is defined, and every call without a `basket` argument uses that same list (Python Software Foundation, n.d.-g).

```python
def add(item, basket=[]):
    basket.append(item)
    return basket


print(add("apple"))
print(add("pear"))


def add_fixed(item, basket=None):
    if basket is None:
        basket = []  # a new list on every call
    basket.append(item)
    return basket


print(add_fixed("apple"))
print(add_fixed("pear"))
```

**Expected output**

```text
['apple']
['apple', 'pear']
['apple']
['pear']
```

</details>

## References

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Data model*. https://docs.python.org/3.14/reference/datamodel.html
  - Supports: mutable and immutable objects (Sec. 3.1).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: An informal introduction to Python*. https://docs.python.org/3.14/tutorial/introduction.html
  - Supports: lists, indexing from 0 and slicing (Secs. 3.1.2 and 3.1.3).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Data structures*. https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: list methods (Sec. 5.1), tuples and unpacking (Sec. 5.3), sets (Sec. 5.4), dictionaries and allowed keys (Sec. 5.5), `items` and `enumerate` (Sec. 5.6), comparing sequences item by item (Sec. 5.8).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: slices with a step (section "Common Sequence Operations"); dictionaries preserve insertion order (section "Mapping Types — dict").
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Expressions*. https://docs.python.org/3.14/reference/expressions.html
  - Supports: comprehensions for lists, sets and dictionaries (section "Displays for lists, sets and dictionaries").
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: copy — shallow and deep copy operations*. https://docs.python.org/3.14/library/copy.html
  - Supports: assignment does not copy objects; shallow and deep copies (module introduction).
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: More control flow tools*. https://docs.python.org/3.14/tutorial/controlflow.html
  - Supports: arguments are passed as object references (Sec. 4.8); a default value is evaluated only once (Sec. 4.9.1).
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: Programming FAQ*. https://docs.python.org/3.14/faq/programming.html
  - Supports: repeating a list with `*` copies references, not the inner lists (question "How do I create a multidimensional list?").

## Related chapters

- [02-01 Python basics](01-python-basics.md)
- [02-03 Modules and environments](03-modules-and-environments.md)
- [02-04 Algorithms and complexity](04-algorithms-and-complexity.md)
- [02-05 NumPy arrays](05-numpy-arrays.md)
- [02-07 Files and text encoding](07-files-and-text-encoding.md)

[← 02-01 Python basics](01-python-basics.md) · [Part 02](README.md) · [02-03 Modules and environments →](03-modules-and-environments.md)
