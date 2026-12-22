# Modules and environments

[한국어](../../ko/02-programming/03-modules-and-environments.md) · **English**

[← 02-02 Python data structures](02-python-data-structures.md) · [Part 02](README.md) · [02-04 Algorithms and complexity →](04-algorithms-and-complexity.md)

## Learning objectives

After this chapter you will be able to:

- use code from the standard library with `import`
- put your own functions in a module and import it from another file
- explain what `if __name__ == "__main__":` does
- create, activate, leave and delete a virtual environment on your operating system
- read a version pin in a requirements file and say why pins and hashes are used

## Prerequisites

- [02-02 Python data structures](02-python-data-structures.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 40 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-02-03` and then `cd frilai-02-03`, and save each file there.

## Motivation and intuition

So far each program was one file that did everything itself. Real projects use code that somebody else wrote, and split their own code across many files. They also have to keep working next month, on another computer.

Three ideas solve this, from small to large:

| Idea | Question it answers | Picture |
|---|---|---|
| module | Where is the code I want to reuse? | a labeled toolbox |
| virtual environment | Which installed packages does *this* project see? | a separate workbench for each project |
| version pin | Which exact edition of a package did we use? | a part number |

## Key terms

- module
- package
- virtual environment (venv)
- version pinning
- checksum (hash)

## Concepts and definitions

### Modules

> **Definition: module**
> A module is a file containing Python definitions and statements. Its name is the file name without `.py` (Python Software Foundation, n.d.-a).

The **standard library** is the set of modules that comes with Python. An `import` statement makes a module's names usable in your file. Save this as `imports.py`.

```python
import math  # the whole module
import statistics as st  # the same, under a shorter name
from random import Random  # one name from a module

print(math.sqrt(16))
print(math.floor(2.7), math.ceil(2.2))
print(st.mean([2, 4, 9]))

first = Random(7)  # 7 is the seed
second = Random(7)
print(first.randint(1, 100) == second.randint(1, 100))
```

**Expected output**

```text
4.0
2 3
5
True
```

The last line shows a habit you will need in machine learning: two random number generators given the same **seed** produce the same numbers in the same Python version.

Prefer `import math` and then `math.sqrt`. The reader can see where `sqrt` comes from. Avoid `from math import *`, which brings in names you cannot see (Python Software Foundation, n.d.-a).

### Your own module

Any `.py` file of yours is a module. Save this as `geometry.py`.

```python
def rectangle_area(width, height):
    return width * height


def square_area(side):
    return rectangle_area(side, side)


if __name__ == "__main__":
    print(square_area(3))  # a quick check, only when run directly
```

**Expected output**

```text
9
```

Now save this as `use_geometry.py` **in the same folder**.

<!-- ci: skip: imports geometry.py, which the reader saves from the previous block, and each block runs alone without saved files -->
```python
import geometry

print(geometry.rectangle_area(2, 5))
print(geometry.__name__)
print(__name__)
```

**Expected output**

```text
10
geometry
__main__
```

Running `python3 geometry.py` prints a number, but importing it prints nothing. Python sets the variable `__name__` to `"__main__"` in the file you run, and to the module's own name in a file that is imported (Python Software Foundation, n.d.-a; n.d.-b). The `if` therefore keeps test or start-up code from running on import.

Importing also creates a folder named `__pycache__`. It holds a compiled copy that makes the next import faster, and you may delete it (Python Software Foundation, n.d.-a).

### Where Python looks

For `import spam`, Python first checks the modules built into the interpreter. Then it searches the folders listed in `sys.path`, in order. The first of them is the folder of the script you ran, ahead of the standard library (Python Software Foundation, n.d.-a; n.d.-c).

This explains a common surprise. If you name your own file `random.py`, then `import random` in that folder finds **your** file, not the standard one. Do not give your files the names of modules you use.

### Packages

The word **package** has two meanings, and both are in daily use.

> **Definition: package**
> 1. An *import package* is a module that groups other modules under dotted names, such as `email.message` (Python Software Foundation, n.d.-a).
> 2. A *distribution package* is an archive file of Python packages, modules and other files that you download and install (Python Packaging Authority, n.d.-b), usually from the Python Package Index (PyPI). **pip** is the tool that installs it (Python Software Foundation, n.d.-e).

### Virtual environments

Suppose project A needs an old version of a package and project B needs a new one. One Python installation can hold only one of them at a time.

> **Definition: virtual environment**
> A virtual environment is a folder with its own set of installed packages, built on top of an existing Python installation and isolated from that installation's packages by default (Python Software Foundation, n.d.-d).

It does not contain your code. It is disposable: delete it and create it again whenever you like. Do not move or copy it, and do not commit it to version control (Python Software Foundation, n.d.-d).

```mermaid
flowchart TD
  P["one Python installation"] --> A["project A: .venv with its own packages"]
  P --> B["project B: .venv with its own packages"]
```

**Text description:** one Python installation is the base of two separate virtual environments, one for project A and one for project B, each with its own packages.

### Version pins and hashes

A **requirements file** lists the packages a project needs, one per line. Writing an exact version is called **pinning**:

```text
numpy==2.5.5
```

With `==`, everyone who installs from the file gets that version. A line such as `numpy>=2.0,<3.0` accepts any version in a range, so two people can get different ones.

A version number names a release, but it does not prove that the file you received is the right one. A **checksum**, also called a **hash**, does: it is a short fingerprint computed from the file's bytes, here with the SHA-256 (Secure Hash Algorithm, 256-bit) method. pip can require that each download matches a hash you wrote down (The pip developers, n.d.). Chapter 02-05 does this for a real package.

## Step by step

Create an environment in your chapter folder. The name `.venv` is the usual choice (Python Software Foundation, n.d.-e). These commands need no download.

**1. Create it.**

| System | Command |
|---|---|
| macOS and Linux | `python3 -m venv .venv` |
| Windows (PowerShell) | `py -3 -m venv .venv` |

`-m venv` asks Python to run its `venv` module. On Debian and Ubuntu you may first need `sudo apt install python3-venv`, or the package for your version, such as `python3.14-venv`, if you use a Python other than the default.

**2. Activate it.**

| System and shell | Command |
|---|---|
| macOS and Linux, bash or zsh | `source .venv/bin/activate` |
| Windows, PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows, Command Prompt | `.venv\Scripts\activate.bat` |

The prompt usually starts with `(.venv)` afterwards. Inside an active environment, the command `python` means the environment's Python on every system, and `python -m pip` means its pip.

If PowerShell refuses to run the script, you can allow local scripts for your user with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (Python Software Foundation, n.d.-d). That changes a security setting; instead, you may skip activation and type `.venv\Scripts\python.exe` wherever this book says `python`.

**3. Check where you are.** Save this as `check_env.py` and run `python check_env.py` with the environment active.

<!-- ci: skip: the result depends on whether a virtual environment is active -->
```python
import sys

print(sys.prefix != sys.base_prefix)  # True inside a virtual environment
```

**Expected output**

```text
True
```

`sys.prefix` is the folder Python is using now, and `sys.base_prefix` is the installation it was built from. They differ only inside a virtual environment (Python Software Foundation, n.d.-f).

**4. Leave it** with `deactivate`. To remove it, delete the `.venv` folder.

To see what is installed, run `python -m pip list` while the environment is active. To write the current versions to a file, run `python -m pip freeze`; to install from such a file, run `python -m pip install -r requirements.txt` (Python Software Foundation, n.d.-e). The last command downloads from the internet. Read the file first and install only what you trust.

## Implementation from first principles

Tools compare versions for you, but doing it once by hand shows why text comparison is not enough. Save this as `versions.py`.

```python
def version_tuple(text):
    return tuple(int(part) for part in text.split("."))


def parse_pin(line):
    name, version = line.split("==")
    return name.strip(), version.strip()


print("3.9" > "3.14")  # text is compared character by character
print(version_tuple("3.9") > version_tuple("3.14"))  # numbers, part by part

pins = ["alpha==1.4.0", "beta==2.0.1"]  # made-up packages
installed = {"alpha": "1.4.0", "beta": "2.1.0"}

for line in pins:
    name, wanted = parse_pin(line)
    found = installed.get(name)
    status = "ok" if found == wanted else "different"
    print(name, wanted, found, status)
```

**Expected output**

```text
True
False
alpha 1.4.0 1.4.0 ok
beta 2.0.1 2.1.0 different
```

> **Simplification:** Real version numbers may contain letters, such as `2.0.0rc1`, and `3.0` and `3.0.0` mean the same release. This program handles neither. The full rules are in the version specifiers specification (Python Packaging Authority, n.d.-c), and pip applies them.

The same care applies to file paths, which are written differently on each system. The `pathlib` module writes the right separator for you (Python Software Foundation, n.d.-g). Save this as `paths.py`.

```python
from pathlib import PurePosixPath, PureWindowsPath

print(PurePosixPath("data") / "train" / "words.txt")  # macOS, Linux
print(PureWindowsPath("data") / "train" / "words.txt")  # Windows
```

**Expected output**

```text
data/train/words.txt
data\train\words.txt
```

In your own programs use `Path`, which picks the style of the computer it runs on. The two `Pure` classes are used here so that both styles can be shown anywhere.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `ModuleNotFoundError` for your own module | The file is in another folder, or the name is misspelled | Keep both files in one folder; import without `.py` |
| `ModuleNotFoundError` for an installed package | It was installed into a different Python | Activate the environment, then use `python -m pip` |
| A standard module "has no attribute" | Your file has the same name as the module | Rename your file |
| Code runs when you only meant to import | The code is not under the `__name__` check | Move it under `if __name__ == "__main__":` |
| `externally-managed-environment` error from pip | The system's Python is managed by the operating system | Use a virtual environment (Python Packaging Authority, n.d.-a) |
| An environment stops working after the folder moved | Environments are not movable | Delete it and create it again |

## Summary

- A module is a `.py` file; `import` makes its names usable.
- Code under `if __name__ == "__main__":` runs only when the file itself is run.
- Python searches the script's folder before the standard library, so choose file names with care.
- A virtual environment gives each project its own packages, and can be deleted and recreated.
- A requirements file with `==` records versions; a hash checks that a download is the expected file.

## Exercises

1. ★ What is the value of `__name__` in a file you run directly? And in a module that file imports?
2. ★ Which command leaves a virtual environment, and how do you remove the environment completely?
3. ★★ Write a module `temperature.py` with `to_fahrenheit(celsius)` (multiply by 9, divide by 5, add 32) that prints `212.0` for 100 only when run directly.
4. ★★ A project's file says `alpha>=1.0`. Two people install it a month apart. Can their results differ, and what would you write instead?
5. ★★★ Extend `version_tuple` so that `"3.0"` and `"3.0.0"` compare as equal.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

`"__main__"` in the file you run; the module's name, such as `"geometry"`, in the imported module.

</details>

<details markdown="1">
<summary>Solution 2</summary>

`deactivate` leaves it. Deleting the `.venv` folder removes it.

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print(to_fahrenheit(100))
```

**Expected output**

```text
212.0
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

Yes. A newer release may have appeared between the two installs. Pin an exact version, such as `alpha==1.4.0`, and add hashes to check the files.

</details>

<details markdown="1">
<summary>Solution 5</summary>

Remove zeros from the end before comparing.

```python
def version_tuple(text):
    parts = [int(part) for part in text.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


print(version_tuple("3.0") == version_tuple("3.0.0"))
print(version_tuple("3.10") > version_tuple("3.9"))
```

**Expected output**

```text
True
True
```

</details>

## References

- Python Packaging Authority. (n.d.-a). *Externally managed environments* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/specifications/externally-managed-environments/ (archived: https://web.archive.org/web/20261210073500/https://packaging.python.org/en/latest/specifications/externally-managed-environments/)
  - Supports: distributors may mark an installation as externally managed, installers such as pip then refuse to install into it, and virtual environments are the recommended way.
- Python Packaging Authority. (n.d.-b). *Glossary* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/glossary/ (archived: https://web.archive.org/web/20261215220823/https://packaging.python.org/en/latest/glossary/)
  - Supports: the terms distribution package, import package and Python Package Index (entries "Distribution Package", "Import Package", "Python Package Index (PyPI)").
- Python Packaging Authority. (n.d.-c). *Version specifiers* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/specifications/version-specifiers/ (archived: https://web.archive.org/web/20261221135540/https://packaging.python.org/en/latest/specifications/version-specifiers/)
  - Supports: the form of version numbers, including pre-releases, and zero padding when comparing them (sections "Public version identifiers" and "Final releases").
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Modules*. https://docs.python.org/3.14/tutorial/modules.html
  - Supports: definition of a module (Sec. 6); `from ... import *` (Sec. 6.1); `__name__` and running a module as a script (Sec. 6.1.1); search path and shadowing (Sec. 6.1.2); `__pycache__` (Sec. 6.1.3); packages (Sec. 6.4).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: `__main__` — top-level code environment*. https://docs.python.org/3.14/library/__main__.html
  - Supports: the meaning of `__name__ == "__main__"` (section "Idiomatic usage").
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: The initialization of the sys.path module search path*. https://docs.python.org/3.14/library/sys_path_init.html
  - Supports: the first entry of `sys.path` is the script's folder (page introduction).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: venv — creation of virtual environments*. https://docs.python.org/3.14/library/venv.html
  - Supports: isolation, disposability, not movable and not committed (page introduction); activation commands and the PowerShell execution policy (section "How venvs work").
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Virtual environments and packages*. https://docs.python.org/3.14/tutorial/venv.html
  - Supports: `.venv`, creation and activation (Sec. 12.2); pip, the Python Package Index, `pip list`, `pip freeze` and `pip install -r` (Sec. 12.3).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: sys — system-specific parameters and functions*. https://docs.python.org/3.14/library/sys.html
  - Supports: `sys.prefix` and `sys.base_prefix` in a virtual environment (entry "sys.base_prefix").
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: pathlib — object-oriented filesystem paths*. https://docs.python.org/3.14/library/pathlib.html
  - Supports: path classes for POSIX and Windows styles, and `Path` for the current system (page introduction and section "Pure paths").
- The pip developers. (n.d.). *Secure installs* (pip documentation, version 26.3.1 when retrieved on December 22, 2026). https://pip.pypa.io/en/stable/topics/secure-installs/ (archived: https://web.archive.org/web/20261220112356/https://pip.pypa.io/en/stable/topics/secure-installs/)
  - Supports: hash-checking mode (section "Hash-checking Mode").

## Related chapters

- [02-02 Python data structures](02-python-data-structures.md)
- [02-04 Algorithms and complexity](04-algorithms-and-complexity.md)
- [02-05 NumPy arrays](05-numpy-arrays.md)
- [02-06 Debugging and testing](06-debugging-and-testing.md)

[← 02-02 Python data structures](02-python-data-structures.md) · [Part 02](README.md) · [02-04 Algorithms and complexity →](04-algorithms-and-complexity.md)
