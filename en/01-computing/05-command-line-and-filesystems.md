# Command line and file systems

[한국어](../../ko/01-computing/05-command-line-and-filesystems.md) · **English**

[← 01-04 Memory and bandwidth](04-memory-and-bandwidth.md) · [Part 01](README.md) · [01-06 Version control →](06-version-control.md)

## Learning objectives

After this chapter you will be able to:

- say what a shell is and where your commands run
- move around directories and tell absolute paths from relative ones
- create, copy, move and delete files, and say which commands overwrite or delete
- join two commands with a pipe
- read, set and remove an environment variable, and explain what `PATH` is for

## Prerequisites

- [00-01 What is artificial intelligence?](../00-orientation/01-what-is-ai.md)
- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md), which shows [how to open a terminal and check Python](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python; a central processing unit (CPU) only | About 40 minutes of reading and typing | Python only. No packages and no data |

Use Python 3.10 or later. If you need to install it, follow [the 00-02 installation steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed), which use Python 3.14.11 and include a checksum step.

The commands are shown for two environments:

- **macOS and Linux:** the Terminal application, with the shell it starts (usually `zsh` on macOS and `bash` on Linux).
- **Windows:** PowerShell.

Type one line, press Enter and read the reply before you type the next. Do not paste a whole block at once while you are learning.

## Motivation and intuition

With a mouse you point at things one at a time. With a command line you write down what you want. A written command can be read again, sent to a colleague, saved in a file and repeated exactly. Many tools for AI work are run this way, and many computers you rent or share offer only a command line.

Think of the computer's files as a tree of folders. At any moment you are standing in one folder. A command acts from where you stand, so it helps to always know where that is.

## Key terms

- shell
- command
- file system
- directory (folder)
- path, absolute path, relative path
- working directory
- redirection
- pipe
- environment variable

## Concepts and definitions

### Terminal and shell

> **Definition: shell**
> A shell is a program that reads the commands you type, runs them and shows the results.

The [terminal](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python) is the window; the shell is the program running inside it.

> **Definition: command**
> A command is one instruction to the shell. It usually has a name followed by **arguments**, the things it works on. Some arguments, called **options**, start with a dash and change how it behaves.

In `cp -i fruit.txt copy.txt`, the name is `cp`, the option is `-i` and the other two arguments are file names.

### Files, directories and paths

> **Definition: file system**
> A file system organizes the data kept in [storage](01-how-computers-work.md) into named files and directories.

> **Definition: directory**
> A directory, also called a folder, holds files and other directories.

The directories form a tree. A **path** is a text that says where something is in the tree, with `/` between the names.

> **Definition: absolute path and relative path**
> An absolute path starts from the top of the tree, so it means the same wherever you are. A relative path starts from the working directory (The Open Group, 2024).

> **Definition: working directory**
> The working directory is the directory your shell (or a program) is in now. Relative paths are read from it (The Open Group, 2024).

| Written form | Meaning |
|---|---|
| `/home/you/notes.txt` | absolute path on Linux |
| `/Users/you/notes.txt` | absolute path on macOS |
| `C:\Users\you\notes.txt` | absolute path on Windows, starting with a drive letter |
| `data/notes.txt` | relative path |
| `.` | the working directory itself |
| `..` | the directory one level up |
| `~` | your home directory |

PowerShell accepts `/` as well as `\` between names. If a name contains a space, put the path in quotes: `"my notes.txt"`. Some systems treat `Notes.txt` and `notes.txt` as the same file and others do not, so do not rely on capital letters to tell names apart.

### Environment variables

> **Definition: environment variable**
> An environment variable is a named piece of text that a process has, and that it passes on to the programs it starts (The Open Group, 2024; Microsoft, n.d.-a).

A [process](01-how-computers-work.md) gets a copy of these variables when it starts. Changing the copy does not change the variables of the process that started it.

One important variable is `PATH`. It is a list of directories. When you type a command name without a path, the shell looks for a program with that name in those directories, in order (The Open Group, 2024). The directories are separated by `:` on macOS and Linux and by `;` on Windows (Microsoft, n.d.-a).

## Step by step

### The same tasks in both environments

| Task | macOS and Linux | Windows (PowerShell) |
|---|---|---|
| Show the working directory | `pwd` | `Get-Location` |
| List a directory | `ls` | `Get-ChildItem` |
| Change directory | `cd data` | `cd data` |
| Make a directory | `mkdir data` | `mkdir data` |
| Show a file | `cat fruit.txt` | `Get-Content fruit.txt` |
| Copy a file | `cp -i a.txt b.txt` | `Copy-Item -Confirm a.txt b.txt` |
| Move or rename a file | `mv -i a.txt b.txt` | `Move-Item a.txt b.txt` |
| Delete a file | `rm -i a.txt` | `Remove-Item -Confirm a.txt` |
| Delete an empty directory | `rmdir data` | `rmdir data` |

### Make a practice directory

**macOS and Linux**

```text
pwd
mkdir frilai-01-05
cd frilai-01-05
pwd
```

**Windows (PowerShell)**

```text
Get-Location
mkdir frilai-01-05
cd frilai-01-05
Get-Location
```

The second `pwd` or `Get-Location` shows a path that ends in `frilai-01-05`. Everything below happens inside this directory. If `mkdir` says the name already exists, choose another name.

### Write and read a file

`>` and `>>` are **redirection**: they send a command's output to a file instead of the screen. `>` creates the file, or **replaces everything in an existing file without asking**. `>>` adds to the end (Free Software Foundation, n.d.; Microsoft, n.d.-b).

**macOS and Linux**

```text
echo "banana" > fruit.txt
echo "apple" >> fruit.txt
cat fruit.txt
ls
```

**Windows (PowerShell)**

```text
echo "banana" > fruit.txt
echo "apple" >> fruit.txt
Get-Content fruit.txt
Get-ChildItem
```

`cat` or `Get-Content` prints the two lines `banana` and `apple`.

> **Note:** Windows PowerShell 5.1, the version that comes with Windows, writes files made with `>` in an encoding called UTF-16. PowerShell 7 writes UTF-8 (Microsoft, n.d.-b; n.d.-c). Create files that programs will read with a text editor and save them as UTF-8.

### Copy and move

> **Warning:** `cp` and `mv` can replace an existing file with the same name, and the old content is then lost (The Open Group, 2024). The option `-i` makes them ask first. `Copy-Item` also replaces files (Microsoft, n.d.-d); `-Confirm` makes it ask before copying. `Move-Item` stops with an error if the target file exists (Microsoft, n.d.-e).

**macOS and Linux**

```text
cp -i fruit.txt copy.txt
mkdir data
mv -i copy.txt data/copy.txt
ls data
cd data
pwd
cd ..
```

**Windows (PowerShell)**

```text
Copy-Item -Confirm fruit.txt copy.txt
mkdir data
Move-Item copy.txt data/copy.txt
Get-ChildItem data
cd data
Get-Location
cd ..
```

`ls data` or `Get-ChildItem data` shows `copy.txt`. The `pwd` inside `data` ends in `frilai-01-05/data` (or `frilai-01-05\data`). `cd ..` takes you back up. When PowerShell asks you to confirm, type `Y` and press Enter.

### Pipes

A **pipe**, written `|`, passes the output of one command to the next (Free Software Foundation, n.d.).

**macOS and Linux**

```text
cat fruit.txt | sort
```

**Windows (PowerShell)**

```text
Get-Content fruit.txt | Sort-Object
```

Both print `apple` and then `banana`. The file itself does not change.

### Environment variables

The `python3 -c` (or `py -c`) command runs the short program given in quotes.

**macOS and Linux**

```text
export GREETING="hello"
echo "$GREETING"
python3 -c "import os; print(os.environ.get('GREETING'))"
unset GREETING
python3 -c "import os; print(os.environ.get('GREETING'))"
```

**Windows (PowerShell)**

```text
$env:GREETING = "hello"
$env:GREETING
py -c "import os; print(os.environ.get('GREETING'))"
Remove-Item Env:GREETING
py -c "import os; print(os.environ.get('GREETING'))"
```

The first Python line prints `hello`, because the Python process received a copy of the variable. After the variable is removed, the second prints `None`. A variable set this way lasts only for this terminal window (Microsoft, n.d.-a). Do not type passwords or keys on the command line, because shells can keep a history of what you typed.

To see `PATH` and to find where a command comes from:

**macOS and Linux**

```text
echo "$PATH"
command -v python3
```

**Windows (PowerShell)**

```text
$env:PATH
Get-Command py
```

The output differs from one computer to another. If a shell says a command is not found, the program is either not installed or in a directory that is not listed in `PATH`.

### Delete what you made

> **Warning:** `rm` and `Remove-Item` delete the file you name. Do not expect to find it in the Trash or Recycle Bin: treat it as gone for good. The commands below delete only `data/copy.txt`, the copy you made above, and then the empty directory `data`. Check the name before you press Enter.

**macOS and Linux**

```text
rm -i data/copy.txt
rmdir data
ls
```

**Windows (PowerShell)**

```text
Remove-Item -Confirm data/copy.txt
rmdir data
Get-ChildItem
```

Answer `y` when you are asked. `ls` or `Get-ChildItem` now shows only `fruit.txt`. `rmdir` is a safe choice for directories: on macOS and Linux it refuses to remove a directory that is not empty, and PowerShell asks before it deletes the contents (Microsoft, n.d.-f).

The options `rm -r` and `Remove-Item -Recurse` delete a directory **and everything inside it**. This chapter does not need them.

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `import`, `with`, `pathlib` or `subprocess` yet.

Python can do the same work on paths, files and variables, in the same way on every system. Save each program in your practice directory and run it with `python3 file.py` (on Windows, `py file.py`).

### Taking paths apart

`PurePosixPath` and `PureWindowsPath` work on the text of a path only. They do not look at your disk (Python Software Foundation, n.d.-a). Save this as `paths.py`.

```python
from pathlib import PurePosixPath, PureWindowsPath

posix = PurePosixPath("/home/you/project/data/fruit.txt")
windows = PureWindowsPath("C:/Users/you/project/data/fruit.txt")

for path in [posix, windows]:
    print("path     ", path)
    print("name     ", path.name)
    print("suffix   ", path.suffix)
    print("parent   ", path.parent)
    print("absolute ", path.is_absolute())

relative = PurePosixPath("data/fruit.txt")
print("relative is absolute?", relative.is_absolute())
print("joined:", PurePosixPath("/home/you/project") / relative)
```

**Expected output**

```text
path      /home/you/project/data/fruit.txt
name      fruit.txt
suffix    .txt
parent    /home/you/project/data
absolute  True
path      C:\Users\you\project\data\fruit.txt
name      fruit.txt
suffix    .txt
parent    C:\Users\you\project\data
absolute  True
relative is absolute? False
joined: /home/you/project/data/fruit.txt
```

Here `/` between two paths is not division: it joins them.

### Creating and listing files

This program makes a temporary directory, so it does not touch your files. Save it as `list_files.py`.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    project = Path(folder)  # an empty directory that is removed at the end
    (project / "data").mkdir()
    (project / "notes.txt").write_text("hello\n", encoding="utf-8")
    (project / "data" / "fruit.txt").write_text("banana\napple\n", encoding="utf-8")

    found = []
    for path in project.rglob("*"):  # everything below the directory
        found.append(path.relative_to(project).as_posix())

    for name in sorted(found):
        print(name)

    text = (project / "data" / "fruit.txt").read_text(encoding="utf-8")
    print(sorted(text.split()))
```

**Expected output**

```text
data
data/fruit.txt
notes.txt
['apple', 'banana']
```

`with` removes the temporary directory and everything in it when the indented block ends. `rglob("*")` visits everything below a directory. `\n` inside a string starts a new line. The names are sorted because the order in which a system lists files is not guaranteed.

### A child process and its variables

Save this as `environment.py`.

```python
import os
import subprocess
import sys

os.environ.pop("GREETING", None)  # start without the variable
print("before:", os.environ.get("GREETING", "(not set)"))

child = "import os; print('child sees:', os.environ.get('GREETING', '(not set)'))"

environment = dict(os.environ)  # a copy of this process's variables
environment["GREETING"] = "hello"  # change only the copy

result = subprocess.run(
    [sys.executable, "-c", child],
    env=environment,
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout.strip())
print("after:", os.environ.get("GREETING", "(not set)"))
```

**Expected output**

```text
before: (not set)
child sees: hello
after: (not set)
```

`os.environ` holds this process's environment variables (Python Software Foundation, n.d.-b). `subprocess.run` starts another Python process and gives it the changed copy (Python Software Foundation, n.d.-c). The original stays as it was.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "No such file or directory" | You are in a different directory than you think | Run `pwd` or `Get-Location`, then `ls` or `Get-ChildItem` |
| A file's old content is gone | `>` replaced it | Use `>>` to add; check the name first |
| A path with a space is read as two names | No quotes | Write `"my notes.txt"` |
| "command not found" | Not installed, or not on `PATH` | Check the spelling, then `command -v` or `Get-Command` |
| A variable is missing in a new window | It was set for one session only | Set it again |
| Commands from a web page do not work | They were written for the other shell | Check which shell you are using |

## Summary

- The shell runs commands from a working directory.
- Absolute paths start at the top of the tree; relative paths start where you are.
- `>`, `cp` and `mv` can destroy old content, and `rm` or `Remove-Item` delete files.
- A pipe feeds one command's output to another.
- Environment variables are copied to the programs a process starts; `PATH` says where to look for programs.

## Exercises

1. ★ What is the difference between an absolute path and a relative path? Is `data/notes.txt` absolute or relative?
2. ★★ Your working directory is `/home/you/project/data`. Which directory does `..` mean? Which file does `../notes.txt` mean?
3. ★★ A file `log.txt` contains the line `old`. What does it contain after `echo "new" > log.txt`? What would it contain if you had used `>>`?
4. ★★★ In a new directory `frilai-ex`, write the commands for your system that: create `animals.txt` with the lines `zebra` and `ant`, show the lines in sorted order, and then delete only `animals.txt`, asking first. Which file is lost?
5. ★★★ In `environment.py`, a child changes `GREETING` with `os.environ`. Does the parent see the change? Why?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

An absolute path starts at the top of the tree and means the same everywhere. A relative path starts at the working directory. `data/notes.txt` is relative.

</details>

<details markdown="1">
<summary>Solution 2</summary>

`..` is `/home/you/project`, so `../notes.txt` is `/home/you/project/notes.txt`.

</details>

<details markdown="1">
<summary>Solution 3</summary>

With `>` it contains only `new`. With `>>` it would contain `old` and then `new`.

</details>

<details markdown="1">
<summary>Solution 4</summary>

macOS and Linux:

```text
mkdir frilai-ex
cd frilai-ex
echo "zebra" > animals.txt
echo "ant" >> animals.txt
cat animals.txt | sort
rm -i animals.txt
```

Windows (PowerShell):

```text
mkdir frilai-ex
cd frilai-ex
echo "zebra" > animals.txt
echo "ant" >> animals.txt
Get-Content animals.txt | Sort-Object
Remove-Item -Confirm animals.txt
```

The sorted output is `ant`, then `zebra`. Only `animals.txt` is deleted, and you should not expect to get it back.

</details>

<details markdown="1">
<summary>Solution 5</summary>

No. The child works on its own copy of the variables, which disappears when the child ends.

</details>

## References

- Free Software Foundation. (n.d.). *Bash reference manual*. https://www.gnu.org/software/bash/manual/bash.html (accessed 2026-12-22)
  - Supports: pipelines (Sec. 3.2.3); redirecting and appending output (Secs. 3.6.2 and 3.6.3).
- Microsoft. (n.d.-a). *about_Environment_Variables* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: inheritance by child processes; changes affect only the current session; the separator in `PATH`.
- Microsoft. (n.d.-b). *about_Redirection* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: `>` overwrites without warning, `>>` appends, and PowerShell 7 writes UTF-8.
- Microsoft. (n.d.-c). *about_Character_Encoding* (PowerShell 5.1 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1 (accessed 2026-12-22)
  - Supports: in Windows PowerShell 5.1, `>` and `>>` create UTF-16LE files.
- Microsoft. (n.d.-d). *Copy-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/copy-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: files with the same name are overwritten when copying (examples).
- Microsoft. (n.d.-e). *Move-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/move-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: an error when the target already exists, unless `-Force` is used.
- Microsoft. (n.d.-f). *Remove-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: asks for confirmation before deleting a directory that has contents and `-Recurse` is not given.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: pathlib*. https://docs.python.org/3.14/library/pathlib.html
  - Supports: pure paths handle path text without accessing the file system.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: os*. https://docs.python.org/3.14/library/os.html
  - Supports: `os.environ` as a mapping of the process environment.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: subprocess*. https://docs.python.org/3.14/library/subprocess.html
  - Supports: the `env` argument sets the environment of the new process.
- The Open Group. (2024). *The Open Group base specifications, issue 8* (IEEE Std 1003.1-2024). https://pubs.opengroup.org/onlinepubs/9799919799/
  - Supports: absolute and relative pathnames and the working directory (XBD Ch. 3, Secs. 3.2, 3.311 and 3.421); environment variables and `PATH` (XBD Ch. 8); `cp` and `mv` acting on existing files and their `-i` option (XCU `cp`, `mv`).

## Related chapters

- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md)
- [01-01 How computers work](01-how-computers-work.md)
- [01-06 Version control](06-version-control.md)

[← 01-04 Memory and bandwidth](04-memory-and-bandwidth.md) · [Part 01](README.md) · [01-06 Version control →](06-version-control.md)
