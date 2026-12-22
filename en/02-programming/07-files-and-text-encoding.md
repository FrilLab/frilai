# Files and text encoding

[한국어](../../ko/02-programming/07-files-and-text-encoding.md) · **English**

[← 02-06 Debugging and testing](06-debugging-and-testing.md) · [Part 02](README.md) · [02-08 Performance basics →](08-performance-basics.md)

## Learning objectives

After this chapter you will be able to:

- write and read a text file with an explicit encoding and line ending
- tell characters, code points and bytes apart, and encode and decode UTF-8
- save and load records as comma-separated values (CSV) and JavaScript Object Notation (JSON)
- write and read a binary file
- explain why two Hangul strings that look the same can differ, and normalize them

## Prerequisites

- [02-02 Python data structures](02-python-data-structures.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-02-07` and then `cd frilai-02-07`, and run each file with `python3 <file name>` (on Windows, `py <file name>`). The programs create small files in that folder and overwrite files of the same names.

## Motivation and intuition

When a program ends, its variables are gone. A **file** keeps data on disk so that a later run, or another program, can use it. Training data, model settings and results all live in files.

A disk stores only numbers from 0 to 255, called bytes. It does not store letters. So to save text, something must decide which numbers stand for which letters. If the writer and the reader decide differently, the text turns into nonsense or the program stops. Korean text meets this problem often, and it has a second one: the same syllable can be stored in two different ways.

## Key terms

- byte
- text file
- binary file
- code point
- character encoding
- UTF-8
- CSV
- JSON
- Unicode normalization (NFC, NFD)

## Concepts and definitions

> **Definition: byte, text file and binary file**
> A byte is a group of 8 bits, so it can hold a whole number from 0 to 255. Python opens a file in text mode, reading and writing strings, or in binary mode, reading and writing bytes (Python Software Foundation, n.d.-a). Here a text file is one meant to be read as characters, and a binary file is any other.

### Writing and reading a text file

Use `open` inside a `with` statement. The file is closed automatically at the end of the block (Python Software Foundation, n.d.-a). Save this as `write_read.py`.

```python
with open("fruits.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("apple\n")
    f.write("banana\n")

with open("fruits.txt", "a", encoding="utf-8", newline="\n") as f:
    f.write("cherry\n")  # "a" adds to the end

with open("fruits.txt", "r", encoding="utf-8") as f:
    for line in f:  # one line at a time, so large files are fine
        print(line.rstrip("\n"))
```

**Expected output**

```text
apple
banana
cherry
```

`rstrip("\n")` removes the newline at the end of a line. The mode `"w"` creates the file, or **erases** it if it exists. `"a"` appends and `"r"` reads.

The function `enumerate`, from [02-02](02-python-data-structures.md), can also start counting at another number: `enumerate(items, start=1)`.

Two arguments deserve a habit:

- `encoding="utf-8"`. Without it, the default depends on the computer's settings (Python Software Foundation, n.d.-b), so a file written on one computer may not read correctly on another.
- `newline="\n"` when writing. By default, Windows turns each `\n` into the two characters `\r\n` (Python Software Foundation, n.d.-b). Naming the line ending gives the same bytes everywhere.

```python
with open("unix.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("a\nb\n")
with open("windows.txt", "w", encoding="utf-8", newline="\r\n") as f:
    f.write("a\nb\n")

for name in ["unix.txt", "windows.txt"]:
    with open(name, "rb") as f:  # "rb": read the raw bytes
        print(name, f.read())
```

**Expected output**

```text
unix.txt b'a\nb\n'
windows.txt b'a\r\nb\r\n'
```

### Characters and code points

> **Definition: code point**
> A code point is a number that the Unicode standard uses for a character or other unit of text. Code points run from 0 to 10FFFF in base 16, and are written like `U+D55C` (Unicode Consortium, 2024).

A Python string is a sequence of code points (Python Software Foundation, n.d.-c). `ord` gives the code point of a character and `chr` does the reverse. Save this as `code_points.py`. The `import` and `reconfigure` lines at the top make printing Korean work the same way on every system (Python Software Foundation, n.d.-d).

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")

for character in ["A", "é", "한", "🙂"]:
    number = ord(character)
    print(character, number, f"U+{number:04X}")

print(chr(0xD55C), chr(65))  # 0x marks a base-16 number
```

**Expected output**

```text
A 65 U+0041
é 233 U+00E9
한 54620 U+D55C
🙂 128578 U+1F642
한 A
```

Inside a string, `\u` followed by four base-16 digits, or `\U` followed by eight, stands for the character with that code point: `"\uac00"` is `가`.

`f"{number:04X}"` writes a number in base 16 with at least four digits.

### UTF-8

> **Definition: character encoding and UTF-8**
> A character encoding is a rule for turning code points into bytes and back. UTF-8 (UTF stands for Unicode Transformation Format) is an encoding that uses 1 to 4 bytes for each code point, and encodes the code points 0 to 127 as the same single bytes as ASCII (American Standard Code for Information Interchange) (Yergeau, 2003).

| Code points | Bytes | Examples |
|---|---|---|
| U+0000 to U+007F | 1 | English letters, digits |
| U+0080 to U+07FF | 2 | é, Greek letters |
| U+0800 to U+FFFF | 3 | Hangul syllables |
| U+10000 to U+10FFFF | 4 | most emoji |

`encode` turns a string into bytes and `decode` turns bytes back into a string. Save this as `utf8.py`.

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")

for text in ["A", "é", "한", "🙂"]:
    data = text.encode("utf-8")
    print(text, len(text), len(data), data.hex(" "))

data = "한글".encode("utf-8")
print(data)
print(data.decode("utf-8"))
```

**Expected output**

```text
A 1 1 41
é 1 2 c3 a9
한 1 3 ed 95 9c
🙂 1 4 f0 9f 99 82
b'\xed\x95\x9c\xea\xb8\x80'
한글
```

`len` of a string counts code points. `len` of bytes counts bytes. For Hangul syllables the second number is three times the first, which matters when a size limit is given in bytes.

Decoding with the wrong encoding fails or produces nonsense. `cp949` is an older Korean encoding. This program writes with it and then reads the file as UTF-8. Save it as `wrong_encoding.py`.

<!-- ci: expect-error=UnicodeDecodeError -->
```python
with open("old.txt", "w", encoding="cp949", newline="\n") as f:
    f.write("\ud55c\uae00\n")  # the two syllables of the word "Hangul"

with open("old.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

The last line of the report is:

```text
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xc7 in position 0: invalid continuation byte
```

The fix is to read with the encoding the file was written in, `encoding="cp949"`, and to save it again as UTF-8. Passing `errors="replace"` silences the error by putting `�` in place of what could not be read, so the original text is lost in your program (Python Software Foundation, n.d.-e).

Some programs put three extra bytes, a **byte order mark** (BOM), at the start of a UTF-8 file. The encoding `"utf-8-sig"` removes it when reading (Python Software Foundation, n.d.-e). Save this as `bom.py`.

```python
with open("bom.csv", "w", encoding="utf-8-sig", newline="\n") as f:
    f.write("name,count\n")

with open("bom.csv", "rb") as f:
    print(f.read())

with open("bom.csv", "r", encoding="utf-8") as f:
    print(ascii(f.readline()))  # ascii() shows invisible characters

with open("bom.csv", "r", encoding="utf-8-sig") as f:
    print(ascii(f.readline()))
```

**Expected output**

```text
b'\xef\xbb\xbfname,count\n'
'\ufeffname,count\n'
'name,count\n'
```

If the first column of a table has a name that does not match although it looks right, check for a BOM.

### CSV

> **Definition: CSV**
> Comma-separated values (CSV) is a text format for tables: one record per line, fields separated by commas. A field that contains a comma, a double quote or a line break is put in double quotes (Shafranovich, 2005).

Use the `csv` module; splitting at commas breaks on quoted fields. Open the file with `newline=""` so that the module controls the line endings itself (Python Software Foundation, n.d.-f). Save this as `table.py`.

```python
import csv
import sys

sys.stdout.reconfigure(encoding="utf-8")

rows = [
    {"word": "사과", "count": 3, "note": "red, sweet"},
    {"word": "배", "count": 5, "note": 'also means "boat"'},
]

with open("words.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["word", "count", "note"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

with open("words.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read(), end="")

with open("words.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["word"], repr(row["count"]), row["note"])
```

**Expected output**

```text
word,count,note
사과,3,"red, sweet"
배,5,"also means ""boat"""
사과 '3' red, sweet
배 '5' also means "boat"
```

In `print(..., end="")`, the `end=""` stops `print` from adding its own newline, and `repr` shows a value with its quotes. Everything read from CSV is a **string**: the count comes back as `'3'`, not `3`. Convert it with `int` yourself. We set `lineterminator="\n"`; the module's default is `\r\n` (Python Software Foundation, n.d.-f), which is also what the CSV description uses (Shafranovich, 2005).

### JSON

> **Definition: JSON**
> JavaScript Object Notation (JSON) is a text format for nested data made of objects, arrays, strings, numbers, `true`, `false` and `null` (Bray, 2017).

It fits settings and records that nest. Save this as `settings.py`.

```python
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

settings = {"name": "모델", "sizes": (8, 16), "shuffle": True, "seed": None, 1: "one"}

with open("settings.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(settings, f, ensure_ascii=False, indent=2)
    f.write("\n")

with open("settings.json", "r", encoding="utf-8") as f:
    print(f.read(), end="")

with open("settings.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded)
print(json.dumps("모델"))  # default: non-ASCII becomes \u escapes
```

**Expected output**

```text
{
  "name": "모델",
  "sizes": [
    8,
    16
  ],
  "shuffle": true,
  "seed": null,
  "1": "one"
}
{'name': '모델', 'sizes': [8, 16], 'shuffle': True, 'seed': None, '1': 'one'}
"\ubaa8\ub378"
```

Compare `settings` with `loaded`: the tuple came back as a list and the key `1` came back as the string `"1"` (Python Software Foundation, n.d.-g). `True` and `None` are written as `true` and `null`. JSON exchanged between systems must be UTF-8 (Bray, 2017).

### Binary files

A binary file holds bytes whose meaning is defined by the program. It is compact and exact, but you cannot read it in a text editor. The `struct` module turns numbers into a fixed number of bytes (Python Software Foundation, n.d.-h).

This program invents a tiny format: four bytes that identify the file, then how many numbers follow, then the numbers. Save it as `binary.py`.

```python
import struct

values = [3, 500, 65535]
with open("values.bin", "wb") as f:  # no encoding and no newline in binary mode
    f.write(b"NUM1")
    f.write(struct.pack("<I", len(values)))  # <: little-endian, I: 4 bytes
    f.write(struct.pack(f"<{len(values)}H", *values))  # H: 2 bytes each

with open("values.bin", "rb") as f:
    data = f.read()
print(len(data), data.hex(" "))

if data[:4] != b"NUM1":
    raise ValueError("not a NUM1 file")
count = struct.unpack("<I", data[4:8])[0]
numbers = struct.unpack(f"<{count}H", data[8:])
print(count, list(numbers))
```

**Expected output**

```text
14 4e 55 4d 31 03 00 00 00 03 00 f4 01 ff ff
3 [3, 500, 65535]
```

The size is 4 + 4 + 3 × 2 = 14 bytes. **Little-endian** means the lowest byte comes first, so 500, which is `01 f4` in base 16, appears as `f4 01`. Naming the byte order with `<` gives the same file on every computer (Python Software Foundation, n.d.-h). A literal with `b` in front, such as `b"NUM1"`, is a bytes value, and `*values` passes the list items as separate arguments.

> **Warning:** Python's `pickle` module saves almost any object to a binary file, but loading a pickle file can run any code that its author put in it (Python Software Foundation, n.d.-a). Never load one from a source you do not trust.

### Hangul normalization

Unicode can write a Hangul syllable in two ways: as one precomposed syllable, or as a sequence of **jamo**, the consonant and vowel letters it is made of. Both display the same, but they are different sequences of code points.

> **Definition: canonical equivalence and normalization forms**
> Two sequences are canonically equivalent when they stand for the same text and should always look and behave the same. Normalization rewrites text into one chosen form. **NFD** (Normalization Form D) decomposes characters. **NFC** (Normalization Form C) decomposes and then composes them (Unicode Consortium, 2026).

Save this as `normalize.py`.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

composed = unicodedata.normalize("NFC", "한글")
decomposed = unicodedata.normalize("NFD", composed)

print(composed, decomposed)
print(len(composed), len(decomposed))
print(composed == decomposed)
print([f"U+{ord(c):04X}" for c in composed])
print([f"U+{ord(c):04X}" for c in decomposed])
print(len(composed.encode("utf-8")), len(decomposed.encode("utf-8")))
print(unicodedata.normalize("NFC", decomposed) == composed)
```

**Expected output**

```text
한글 한글
2 6
False
['U+D55C', 'U+AE00']
['U+1112', 'U+1161', 'U+11AB', 'U+1100', 'U+1173', 'U+11AF']
6 18
True
```

The two look alike on screen, yet `==` says they differ, their lengths differ and their sizes differ. A search, a dictionary key or a set will treat them as two words. So **normalize text once, when it enters your program**, to a form you choose. NFC is a common choice for stored text.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

word = "사과"
words = [word, unicodedata.normalize("NFD", word)]
print(len(set(words)))
print(len({unicodedata.normalize("NFC", w) for w in words}))
```

**Expected output**

```text
2
1
```

A letter written on its own, such as `ㄱ` (U+3131), is a third kind, called a compatibility jamo. NFC and NFD leave it as it is. The forms NFKC and NFKD (Normalization Forms KC and KD, where K marks compatibility) also replace compatibility characters (Unicode Consortium, 2026), which changes more than you may want, so use them only on purpose.

## Mathematical foundations

Precomposed Hangul syllables are laid out by a formula (Unicode Consortium, 2024). There are 19 leading consonants, 21 vowels and 28 trailing choices (27 consonants, or none). Number them $l$ from 0 to 18, $v$ from 0 to 20 and $t$ from 0 to 27, where $t = 0$ means no trailing consonant. The code point $s$ of the syllable is

$$
s = 44032 + (21 l + v) \times 28 + t
$$

The number 44032 is U+AC00, the code point of the first syllable, `가`. In words: each leading consonant owns a block of 21 × 28 = 588 syllables, and inside it each vowel owns 28. That gives 19 × 588 = 11172 syllables.

For `한`: the leading consonant ㅎ is number 18, the vowel ㅏ is number 0 and the trailing consonant ㄴ is number 4. So $s = 44032 + (21 \times 18 + 0) \times 28 + 4 = 54620$, which is U+D55C.

Run the formula backwards with division and remainder. Save this as `syllables.py`.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")


def split_syllable(syllable):
    index = ord(syllable) - 0xAC00
    lead, rest = divmod(index, 588)  # quotient and remainder
    vowel, tail = divmod(rest, 28)
    return lead, vowel, tail


for syllable in ["가", "한", "글"]:
    lead, vowel, tail = split_syllable(syllable)
    jamo = chr(0x1100 + lead) + chr(0x1161 + vowel)
    if tail:  # 0 means there is no trailing consonant
        jamo = jamo + chr(0x11A7 + tail)
    print(syllable, lead, vowel, tail, jamo == unicodedata.normalize("NFD", syllable))
```

**Expected output**

```text
가 0 0 0 True
한 18 0 4 True
글 0 18 8 True
```

## Step by step

Encode `가`, U+AC00, into UTF-8 by hand. It lies in the three-byte range, whose pattern is `1110xxxx 10xxxxxx 10xxxxxx` (Yergeau, 2003).

1. Write AC00 in base 2 with 16 digits: `1010110000000000`.
2. Cut it into groups of 4, 6 and 6: `1010`, `110000`, `000000`.
3. Put the groups into the pattern: `11101010 10110000 10000000`.
4. In base 16 this is `ea b0 80`.

```python
print(format(0xAC00, "016b"))
print("가".encode("utf-8").hex(" "))
```

**Expected output**

```text
1010110000000000
ea b0 80
```

## Implementation from first principles

The same steps, as a function for any code point. `>> 6` drops the lowest 6 binary digits, `& 0x3F` keeps only the lowest 6, and `|` joins the fixed prefix with them. Save this as `my_utf8.py`.

```python
def utf8_encode(number):
    if number < 0x80:
        return bytes([number])
    if number < 0x800:
        return bytes([0xC0 | (number >> 6), 0x80 | (number & 0x3F)])
    if number < 0x10000:
        return bytes([0xE0 | (number >> 12),
                      0x80 | ((number >> 6) & 0x3F),
                      0x80 | (number & 0x3F)])
    return bytes([0xF0 | (number >> 18),
                  0x80 | ((number >> 12) & 0x3F),
                  0x80 | ((number >> 6) & 0x3F),
                  0x80 | (number & 0x3F)])


for character in ["A", "\u00e9", "\uac00", "\U0001F642"]:
    mine = utf8_encode(ord(character))
    print(mine.hex(" "), mine == character.encode("utf-8"))
```

**Expected output**

```text
41 True
c3 a9 True
ea b0 80 True
f0 9f 99 82 True
```

> **Simplification:** This function does not reject the code points U+D800 to U+DFFF, which UTF-8 forbids (Yergeau, 2003). Use `str.encode` in real programs.

## Practical implementation

Here the pieces work together: read a CSV file whose words mix both forms, normalize, count, and save the result as JSON. The data is made up. Save this as `count_words.py`.

```python
import csv
import json
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

# Make the input file: the same words in two Unicode forms
raw = ["사과", "바나나", unicodedata.normalize("NFD", "사과"), "바나나 ", "사과"]
with open("input.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["word"])
    for word in raw:
        writer.writerow([word])

counts = {}
with open("input.csv", "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        word = unicodedata.normalize("NFC", row["word"].strip())
        counts[word] = counts.get(word, 0) + 1

with open("counts.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(counts, f, ensure_ascii=False)
    f.write("\n")

with open("counts.json", "r", encoding="utf-8") as f:
    print(f.read(), end="")
```

**Expected output**

```text
{"사과": 3, "바나나": 2}
```

`strip` removes the spaces around a word. Without `strip` and `normalize`, the five rows would have counted as four different words.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `UnicodeDecodeError` when reading | The file is in another encoding | Find the encoding it was written in and pass it |
| Korean text works on one computer and not another | No `encoding` argument | Always pass `encoding="utf-8"` |
| A file's old content is gone | It was opened with `"w"` | Use `"a"` to add to the end |
| `FileNotFoundError` | The name or the folder is wrong | Run the program from the folder that holds the file |
| Blank lines between CSV rows on Windows | The file was opened without `newline=""` | Pass `newline=""` |
| A number from CSV does not add up | It is still a string | Convert with `int` or `float` |
| Two identical-looking words do not match | One is composed, one decomposed | Normalize both to NFC |

## Summary

- A file holds bytes; an encoding says how text maps to them. Name `encoding` and `newline` every time.
- A string is a sequence of code points. UTF-8 uses 1 to 4 bytes for each, and 3 for a Hangul syllable.
- CSV is for tables and gives back strings. JSON is for nested data and changes some Python types.
- Binary files need a format that the reader and writer agree on. Do not load untrusted pickle files.
- Hangul can be composed (NFC) or decomposed (NFD). Normalize when text enters the program.

## Exercises

1. ★ How many code points and how many UTF-8 bytes does the string `"AI 시대"` have?
2. ★★ Write three lines of text to a file, then print each line with its line number, starting at 1.
3. ★★ Save the dictionary `{"사과": 3, "배": 5}` as JSON with readable Korean, load it, and print the total of the two counts.
4. ★★★ Using the formula, write `join_syllable(lead, vowel, tail)` that returns a syllable. Check that `join_syllable(0, 0, 0)` is `가` and `join_syllable(18, 0, 4)` is `한`.
5. ★★★ Write `same_text(a, b)` that returns `True` when two strings are equal after NFC normalization. Test it on a composed and a decomposed word.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

5 code points and 9 bytes: `A`, `I` and the space take 1 byte each, and the two Hangul syllables take 3 each.

```python
text = "AI \uc2dc\ub300"
print(len(text), len(text.encode("utf-8")))
```

**Expected output**

```text
5 9
```

</details>

<details markdown="1">
<summary>Solution 2</summary>

```python
with open("lines.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("one\ntwo\nthree\n")

with open("lines.txt", "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip("\n"))
```

**Expected output**

```text
1 one
2 two
3 three
```

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
import json

counts = {"사과": 3, "배": 5}
with open("fruit.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(counts, f, ensure_ascii=False)

with open("fruit.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
total = 0
for name, count in loaded.items():
    total = total + count
print(total)
```

**Expected output**

```text
8
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")


def join_syllable(lead, vowel, tail):
    return chr(0xAC00 + (21 * lead + vowel) * 28 + tail)


print(join_syllable(0, 0, 0), join_syllable(18, 0, 4))
```

**Expected output**

```text
가 한
```

The function does not check its arguments. A value outside its range gives a different syllable or a character that is not Hangul.

</details>

<details markdown="1">
<summary>Solution 5</summary>

```python
import unicodedata


def same_text(a, b):
    return unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)


word = "\ud55c\uae00"
other = unicodedata.normalize("NFD", word)
print(word == other)
print(same_text(word, other))
```

**Expected output**

```text
False
True
```

</details>

## References

- Bray, T. (Ed.). (2017). *The JavaScript Object Notation (JSON) data interchange format* (RFC 8259). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc8259
  - Supports: the JSON value types (Secs. 1 and 3) and the UTF-8 requirement between systems (Sec. 8.1).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: text and binary mode and the `with` statement (Sec. 7.2); the warning about `pickle` (Sec. 7.2.2).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: the platform-dependent default encoding and the `newline` argument (entry "open").
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: strings are sequences of Unicode code points (section "Text Sequence Type — str").
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: io — Core tools for working with streams*. https://docs.python.org/3.14/library/io.html
  - Supports: `TextIOWrapper.reconfigure` changes the encoding of a text stream.
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: codecs — Codec registry and base classes*. https://docs.python.org/3.14/library/codecs.html
  - Supports: error handlers (section "Error Handlers"); `utf-8-sig` and the byte order mark (section "Encodings and Unicode").
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: csv — CSV file reading and writing*. https://docs.python.org/3.14/library/csv.html
  - Supports: opening files with `newline=''`; the default line terminator `\r\n`; rows read as strings.
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: json — JSON encoder and decoder*. https://docs.python.org/3.14/library/json.html
  - Supports: `ensure_ascii`; keys are converted to strings; the conversion table between Python and JSON types.
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: struct — Interpret bytes as packed binary data*. https://docs.python.org/3.14/library/struct.html
  - Supports: `pack` and `unpack`, format characters and byte order (section "Byte Order, Size, and Alignment").
- Shafranovich, Y. (2005). *Common format and MIME type for comma-separated values (CSV) files* (RFC 4180). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc4180
  - Supports: records, fields, quoting and CRLF line breaks (Sec. 2). The RFC is informational.
- Unicode Consortium. (2024). *The Unicode Standard, Version 16.0: Chapter 3, Conformance*. https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/
  - Supports: code points (definitions D9 and D10); Hangul syllable decomposition and composition (Sec. 3.12).
- Unicode Consortium. (2026). *Unicode normalization forms* (Unicode Standard Annex 15, Revision 58). https://www.unicode.org/reports/tr15/tr15-58.html
  - Supports: canonical and compatibility equivalence and the four normalization forms (Secs. 1.1 and 1.2).
- Yergeau, F. (2003). *UTF-8, a transformation format of ISO 10646* (RFC 3629). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc3629
  - Supports: 1 to 4 bytes per character, ASCII compatibility, the byte patterns and the excluded range U+D800 to U+DFFF (Sec. 3).

## Related chapters

- [02-02 Python data structures](02-python-data-structures.md)
- [02-06 Debugging and testing](06-debugging-and-testing.md)
- 01-02 Number representation
- 08-02 Tokenization

[← 02-06 Debugging and testing](06-debugging-and-testing.md) · [Part 02](README.md) · [02-08 Performance basics →](08-performance-basics.md)
