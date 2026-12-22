# Data cleaning

[한국어](../../ko/04-data/02-data-cleaning.md) · **English**

[← 04-01 Data collection](01-data-collection.md) · [Part 04](README.md) · 04-03 Splits and leakage →

## Learning objectives

After this chapter you will be able to:

- check types, formats and ranges with rules written down in advance
- normalize Unicode text, including Hangul, before you compare it
- tell a missing value, an invalid value and a suspect value apart
- group duplicate records without silently deleting information
- keep the raw data unchanged and report every change

## Prerequisites

- [02-07 Files and text encoding](../02-programming/07-files-and-text-encoding.md)
- [04-01 Data collection](01-data-collection.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 35 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-04-02` and then `cd frilai-04-02`. The main program is one file, `clean.py`, that you extend block by block and run with `python3 clean.py` (on Windows, `py clean.py`). It creates small files in that folder and overwrites files of the same names. All records are made up.

## Motivation and intuition

Real records are untidy. One date is written `2026/03/05`, one age is blank, another says `230`, and the same review appears twice. A program that reads them without checking either stops or, worse, carries on with wrong numbers.

**Data cleaning** is the work of detecting faulty data, finding out what is wrong, and then changing or marking it. It can be planned as repeated cycles of screening, diagnosing and editing suspected problems, with rules for errors, missing values and extreme values decided in advance (Van den Broeck et al., 2005).

This chapter uses only rules that give the same answer for the same input, without learning any number from the data. Filling gaps with an average, or setting limits from the data itself, are **fitted** steps. They come after the data is split into training and test parts (04-03), in 04-04.

## Key terms

- data cleaning
- missing value
- outlier
- duplicate group

## Concepts and definitions

A table is easiest to check when each variable is a column, each observation is a row, and each kind of observational unit has its own table. This arrangement is called tidy data (Wickham, 2014).

> **Definition: missing value**
> A missing value is a cell for which no usable value was recorded.

> **Definition: outlier**
> An outlier is a value that does not fit what you expect of the variable. It may be a mistake, or a true but unusual value.

Three kinds of problem need different answers:

| Kind | Example | What to do |
|---|---|---|
| Missing | an empty age | Keep it empty; do not invent a value |
| Invalid | age `230`, date `2026-02-30` | It cannot be true: set it aside and record why |
| Suspect | age `92` | It may be true: keep it and flag it for a person to check |

The limits for "cannot be true" and "needs a look" come from knowledge of the subject, written down before cleaning. Screening with limits set in advance, with separate limits for clear errors and for suspect values, is a recognised practice (Van den Broeck et al., 2005).

Keep the raw file as it was. Write the cleaned data to a new file, and keep a list of every problem found.

> **Simplification:** We look for duplicates that become identical after simple normalization. Records that differ in wording but mean the same thing are left out. Finding those needs a way to compare meaning, which 15-01 (embeddings and similarity) covers.

## Step by step

One raw row is `r02,2026-03-02," 41 ",4,재미있어요`. Apply the rules by hand.

1. **Text:** remove spaces around values. The age becomes `41`.
2. **Type:** `41` consists of the digits 0 to 9, so it is a whole number. It is within 0 to 120, so it is valid. It is within 10 to 90, so it is not suspect.
3. **Date:** `2026-03-02` has the form year, month, day, and that day exists.
4. **Rating:** `4` is within 1 to 5.
5. **Review:** the text is in NFC form. Nothing changes.

## Implementation from first principles

### Make and read the raw file

Save this as `clean.py`. It writes a small raw file with deliberate problems and reads it back.

```python
import csv
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")  # print Hangul as UTF-8 on every system

rows = [
    ["id", "date", "age", "rating", "review"],
    ["r01", "2026-03-02", "34", "5", "Loved it"],
    ["r02", "2026-03-02", " 41 ", "4", "재미있어요"],
    ["r03", "2026/03/05", "29", "five", "Too long"],
    ["r04", "2026-03-07", "", "3", "Fine"],
    ["r05", "2026-02-30", "230", "2", "Boring"],
    ["r06", "2026-03-09", "N/A", "6", unicodedata.normalize("NFD", "재미있어요")],
    ["r07", "2026-03-09", "３４", "4", "LOVED  it!"],
    ["r08", "2026-03-11", "92", "1", "Not for me"],
    ["r01", "2026-03-02", "34", "5", "Loved it"],
]
with open("raw.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(rows)

with open("raw.csv", "r", encoding="utf-8", newline="") as f:
    records = list(csv.DictReader(f))

print(len(records))
print(records[1])
```

**Expected output**

```text
9
{'id': 'r02', 'date': '2026-03-02', 'age': ' 41 ', 'rating': '4', 'review': '재미있어요'}
```

Every value from a CSV file is a string, as you saw in [02-07](../02-programming/07-files-and-text-encoding.md#csv).

### Why `int()` alone is not a check

Add this to the end of `clean.py`.

<!-- ci: continues -->
```python
for text in ["34", " 41 ", "３４", "1_000", "-5"]:
    print(repr(text), int(text))
```

**Expected output**

```text
'34' 34
' 41 ' 41
'３４' 34
'1_000' 1000
'-5' -5
```

`int` accepts surrounding spaces, underscores between digits, a sign, and decimal digits from any writing system, such as the full-width `３４` (Python Software Foundation, n.d.-a). That is convenient, but a check should state exactly what is allowed. Here we allow only `0` to `9`, using a **regular expression**, a pattern for text. The pattern `[0-9]+` means "one or more of the characters 0 to 9", and `re.fullmatch` requires the whole string to match it (Python Software Foundation, n.d.-b).

### Write the rules

Each rule returns two things: the value, or `None`, and a short reason when something is wrong.

<!-- ci: continues -->
```python
import re
from datetime import date

MISSING = ["", "N/A"]
LIMITS = {"age": (0, 120), "rating": (1, 5)}  # outside: cannot be true
SOFT_AGE = (10, 90)  # outside: possible, but worth a look


def clean_text(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split())  # trims and collapses spaces


def parse_int(text, name):
    text = clean_text(text)
    if text in MISSING:
        return None, "missing"
    if not re.fullmatch("[0-9]+", text):
        return None, "bad format"
    low, high = LIMITS[name]
    value = int(text)
    if not low <= value <= high:
        return None, "out of range"
    return value, ""


def parse_date(text):
    text = clean_text(text)
    if text in MISSING:
        return None, "missing"
    if not re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return None, "bad format"
    try:
        date.fromisoformat(text)
    except ValueError:
        return None, "impossible date"
    return text, ""


print(parse_int(" 41 ", "age"))
print(parse_date("2026-02-30"))
```

**Expected output**

```text
(41, '')
(None, 'impossible date')
```

`date.fromisoformat` accepts more forms from Python 3.11 on than in 3.10 (Python Software Foundation, n.d.-c). Checking the pattern first keeps the rule the same on every supported version.

The pattern alone accepts `2026-02-30`, a day that does not exist. The lines after `try:` run first; if `date.fromisoformat` raises a `ValueError`, Python runs the lines after `except ValueError:` instead of stopping. Chapter [02-06](../02-programming/06-debugging-and-testing.md) covers errors in more detail.

### Apply the rules and report

<!-- ci: continues -->
```python
cleaned = []
problems = []
for number, record in enumerate(records, start=1):
    row = {"row": number, "id": clean_text(record["id"])}
    for name in ["date", "age", "rating"]:
        if name == "date":
            value, problem = parse_date(record[name])
        else:
            value, problem = parse_int(record[name], name)
        row[name] = value
        if problem:
            problems.append((number, row["id"], name, problem, record[name]))
    row["review"] = clean_text(record["review"])
    if row["age"] is not None:
        if not SOFT_AGE[0] <= row["age"] <= SOFT_AGE[1]:
            problems.append((number, row["id"], "age", "suspect", record["age"]))
    cleaned.append(row)

for problem in problems:
    print(problem)
```

**Expected output**

```text
(3, 'r03', 'date', 'bad format', '2026/03/05')
(3, 'r03', 'rating', 'bad format', 'five')
(4, 'r04', 'age', 'missing', '')
(5, 'r05', 'date', 'impossible date', '2026-02-30')
(5, 'r05', 'age', 'out of range', '230')
(6, 'r06', 'age', 'missing', 'N/A')
(6, 'r06', 'rating', 'out of range', '6')
(7, 'r07', 'age', 'bad format', '３４')
(8, 'r08', 'age', 'suspect', '92')
```

Each line gives the row number, the ID, the column, the reason and the original text. The list is what a person reads to decide whether the source can be corrected. An invalid value becomes `None`, and nothing is guessed in its place.

### Normalize Hangul

In [02-07](../02-programming/07-files-and-text-encoding.md#hangul-normalization) you saw that the same syllables can be stored composed (NFC) or decomposed (NFD). The reviews of `r02` and `r06` are such a pair.

<!-- ci: continues -->
```python
second = records[1]["review"]
sixth = records[5]["review"]
print(second == sixth, len(second), len(sixth))
print(cleaned[1]["review"] == cleaned[5]["review"], len(cleaned[5]["review"]))

for form in ["NFC", "NFKC"]:
    result = unicodedata.normalize(form, "ㅋㅋ")
    print(form, [f"U+{ord(c):04X}" for c in result])
print(unicodedata.normalize("NFKC", "３４"))
```

**Expected output**

```text
False 5 11
True 5
NFC ['U+314B', 'U+314B']
NFKC ['U+110F', 'U+110F']
34
```

Before cleaning, the two reviews differ although they look the same. After `clean_text` they are equal.

NFC does not change compatibility characters, such as the standalone letter `ㅋ` or full-width digits. NFKC does (Unicode Consortium, 2026). Because NFKC changes more than you may want, apply it only to a column where you have decided that such differences do not matter. Here the full-width age stays "bad format", so that a person can see what was entered.

### Group duplicates

Two kinds of repetition need different treatment:

- **Exact copies:** the same ID and the same values. Here the second `r01` row is one. We remove it and record that we did.
- **Similar texts:** they may be copies, or two people may have written the same short sentence. We give them the same **group number** and keep every row.

<!-- ci: continues -->
```python
unique = []
seen = set()
for row in cleaned:
    content = (row["id"], row["date"], row["age"], row["rating"], row["review"])
    if content in seen:
        problems.append((row["row"], row["id"], "row", "exact copy removed", ""))
    else:
        seen.add(content)
        unique.append(row)


def duplicate_key(review):
    return "".join(c for c in review.casefold() if c.isalnum())


group_of_key = {}
members = {}
for row in unique:
    key = duplicate_key(row["review"])
    if key not in group_of_key:
        group_of_key[key] = len(group_of_key) + 1
    row["group"] = group_of_key[key]
    members.setdefault(row["group"], []).append(row["id"])

print(len(records), len(unique))
for group, ids in members.items():
    if len(ids) > 1:
        print(group, ids)
```

**Expected output**

```text
9 8
1 ['r01', 'r07']
2 ['r02', 'r06']
```

`casefold` removes differences between capital and small letters, and `isalnum` keeps only letters and digits, so `LOVED  it!` and `Loved it` get the same key (Python Software Foundation, n.d.-d). `setdefault` returns the list for a group, creating an empty one first if needed.

Why keep similar rows? In 04-03, rows of one group must go to the same side of the train and test split. Otherwise the model may be tested on a text it was trained on.

### Write the result and check it

<!-- ci: continues -->
```python
columns = ["id", "date", "age", "rating", "review", "group"]
with open("cleaned.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore",
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(unique)

with open("problems.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["row", "id", "column", "problem", "original"])
    writer.writerows(problems)

for row in unique:
    assert clean_text(row["review"]) == row["review"]  # cleaning twice changes nothing

with open("cleaned.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read(), end="")
print(len(problems))
```

**Expected output**

```text
id,date,age,rating,review,group
r01,2026-03-02,34,5,Loved it,1
r02,2026-03-02,41,4,재미있어요,2
r03,,29,,Too long,3
r04,2026-03-07,,3,Fine,4
r05,,,2,Boring,5
r06,2026-03-09,,,재미있어요,2
r07,2026-03-09,,4,LOVED it!,1
r08,2026-03-11,92,1,Not for me,6
10
```

`assert` stops the program with an error if its condition is false. Here it checks that cleaning a text a second time changes nothing.

The `csv` module writes `None` as an empty field (Python Software Foundation, n.d.-e). An empty cell in `cleaned.csv` therefore means "no usable value", and `problems.csv` says why. `extrasaction="ignore"` leaves out the `row` key, which is not one of the columns.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Two identical-looking words are counted separately | One is composed, one decomposed | Normalize to NFC before comparing |
| A strange number such as `1_000` is accepted | `int()` was used as the check | Check the pattern first |
| Invalid values vanish and nobody knows why | They were deleted or overwritten | Keep the raw file and record each problem |
| A true but unusual value is removed | Suspect was treated as invalid | Flag it and let a person decide |
| Test scores are too good | Copies of a record ended up in both train and test | Group duplicates now and split by group |
| Gaps were filled with the average of all rows | A fitted step was done before the split | Leave gaps; fill them after the split (04-04) |

## Summary

- Write the rules before you clean, and make them give the same result every time.
- Check the pattern of a string before converting it.
- Treat missing, invalid and suspect values differently, and invent nothing.
- Normalize text to NFC before comparing; use NFKC only on purpose.
- Remove exact copies with a record, and group similar rows instead of deleting them.
- Keep the raw data, write new files, and report every problem.

## Exercises

1. ★ `int("３４")` succeeds. Why does `parse_int` still reject it?
2. ★★ Write a rule `parse_member_code(text)` that accepts exactly one capital letter `A` to `Z` followed by three digits, and returns the same two values as the other rules. Test `A123`, `a123`, `A12` and the empty string.
3. ★★ Show that `"가나다"` in NFD form and `" 가나다!"` get the same duplicate key after cleaning.
4. ★★★ A loan record has `borrowed` and `returned` dates in the form `YYYY-MM-DD`. Write a check that flags a return before the borrowing. Why can these strings be compared directly?
5. ★★★ A colleague fills the missing ages with the mean of all ages before splitting the data. What is wrong with that?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

`clean_text` applies NFC, which leaves full-width digits as they are, and the pattern `[0-9]+` contains only the ten ASCII digits. So the value is reported as "bad format". This is a choice: the rule could apply NFKC first if full-width input should be accepted.

</details>

<details markdown="1">
<summary>Solution 2</summary>

```python
import re


def parse_member_code(text):
    text = text.strip()
    if text == "":
        return None, "missing"
    if not re.fullmatch("[A-Z][0-9]{3}", text):
        return None, "bad format"
    return text, ""


for text in ["A123", "a123", "A12", ""]:
    print(parse_member_code(text))
```

**Expected output**

```text
('A123', '')
(None, 'bad format')
(None, 'bad format')
(None, 'missing')
```

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
import unicodedata


def clean_text(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split())


def duplicate_key(review):
    return "".join(c for c in review.casefold() if c.isalnum())


first = unicodedata.normalize("NFD", "가나다")
second = " 가나다!"
print(first == second)
print(duplicate_key(clean_text(first)) == duplicate_key(clean_text(second)))
```

**Expected output**

```text
False
True
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

```python
loans = [
    {"id": "n1", "borrowed": "2026-03-02", "returned": "2026-03-10"},
    {"id": "n2", "borrowed": "2026-03-05", "returned": "2026-03-01"},
]

for loan in loans:
    if loan["returned"] < loan["borrowed"]:
        print(loan["id"], "returned before borrowed")
```

**Expected output**

```text
n2 returned before borrowed
```

In the form `YYYY-MM-DD` with leading zeros, the larger unit comes first, so the order of the strings is the order of the dates. Check the format of both dates first. This is a **cross-field check**: each value may be valid alone while the pair is impossible.

</details>

<details markdown="1">
<summary>Solution 5</summary>

The mean is computed from all rows, including those that will later be used for testing. Information from the test rows therefore enters the training data, which is called leakage (04-03). Filling also hides which values were never observed. Leave them missing during cleaning, then fit the filling rule on the training rows only (04-04).

</details>

## References

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: what `int` accepts, including spaces, underscores and Unicode decimal digits ("int" entry).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: re — Regular expression operations*. https://docs.python.org/3.14/library/re.html
  - Supports: pattern syntax and `re.fullmatch`.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: datetime — Basic date and time types*. https://docs.python.org/3.14/library/datetime.html
  - Supports: the change to `date.fromisoformat` in Python 3.11.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: `str.casefold` and `str.isalnum` ("String Methods").
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: csv — CSV file reading and writing*. https://docs.python.org/3.14/library/csv.html
  - Supports: `None` written as an empty string (the `writer` entry), `extrasaction` of `DictWriter`.
- Unicode Consortium. (2026). *Unicode normalization forms* (Unicode Standard Annex 15, Revision 58). https://www.unicode.org/reports/tr15/tr15-58.html
  - Supports: canonical and compatibility equivalence and the four normalization forms (Sections 1.1 and 1.2).
- Van den Broeck, J., Argeseanu Cunningham, S., Eeckels, R., & Herbst, K. (2005). Data cleaning: Detecting, diagnosing, and editing data abnormalities. *PLoS Medicine, 2*(10), e267. https://doi.org/10.1371/journal.pmed.0020267
  - Supports: the screening, diagnosis and editing cycle, rules decided in advance, limits for suspect values and clear errors (Box 1; sections "Data Cleaning as a Process", "Screening Phase" and "Diagnostic Phase").
- Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10), 1–23. https://doi.org/10.18637/jss.v059.i10
  - Supports: the tidy arrangement of variables, observations and units (Section 2).

## Related chapters

- [02-07 Files and text encoding](../02-programming/07-files-and-text-encoding.md)
- [04-01 Data collection](01-data-collection.md)
- 04-03 Splits and leakage
- 04-04 Feature engineering

[← 04-01 Data collection](01-data-collection.md) · [Part 04](README.md) · 04-03 Splits and leakage →
