# Version control

[한국어](../../ko/01-computing/06-version-control.md) · **English**

[← 01-05 Command line and file systems](05-command-line-and-filesystems.md) · [Part 01](README.md) · 02-01 Python basics →

## Learning objectives

After this chapter you will be able to:

- install Git and check what you downloaded
- record changes to a project as commits, and read its history
- undo a change, knowing which command discards work
- keep secrets and large files out of a repository with `.gitignore`
- lay out a project so that someone else can run it again

## Prerequisites

- [01-05 Command line and file systems](05-command-line-and-filesystems.md)
- [00-02 How does a machine learn?](../00-orientation/02-how-machines-learn.md) (running a Python script, loops and functions)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library and Git) | Any computer that runs Python and Git; a central processing unit (CPU) only | About 40 minutes, plus installation | Git, if you do not have it (see below). No Python packages and no data |

Use Python 3.10 or later, installed as in [the 00-02 steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed). You need Git 2.28 or later, because `git init -b` was added in that version (Git project, n.d.-a).

## Before you start

### Check whether Git is installed

```text
git --version
```

If this prints a version of 2.28 or later, go on to the next section.

> **Warning:** The steps below download and install software. Git is free software under the GNU General Public License, version 2 (Git project, n.d.-b). Sizes use 1 MB = 1,048,576 bytes.

### macOS

The Git project lists several ways; this one uses Apple's Command Line Tools, which include Git (Chacon and Straub, 2014; Git project, n.d.-c).

```text
xcode-select --install
```

A window opens. Read the license, check that you have enough free disk space for the size it shows, and start the installation. When it finishes, check that the `git` program is signed by Apple:

```text
codesign --verify --verbose=2 -R="anchor apple" "$(xcrun -f git)"
```

A good signature ends with these three lines. The first part of each line can differ if you have the Xcode application installed.

```text
/Library/Developer/CommandLineTools/usr/bin/git: valid on disk
/Library/Developer/CommandLineTools/usr/bin/git: satisfies its Designated Requirement
/Library/Developer/CommandLineTools/usr/bin/git: explicit requirement satisfied
```

`anchor apple` means "signed by Apple as Apple's own code" (Apple, n.d.). If the command reports an error, do not use that copy of Git.

### Windows

Download the installer from [the Git for Windows release 2.56.1(2)](https://github.com/git-for-windows/git/releases/tag/v2.56.1.windows.2), which the [Git download page](https://git-scm.com/install/windows) linked as the latest on 2026-12-22.

| File | For | Size | SHA-256 |
|---|---|---|---|
| `Git-2.56.1.2-64-bit.exe` | most PCs (x64) | 71.8 MB | `4666c08263a3d9e2b2631cc27a4b4b4fac67ce9815470b8fe10219dc09bd8b1f` |
| `Git-2.56.1.2-arm64.exe` | ARM64 PCs | 69.5 MB | `5ff5bb442ad5cfead030b4a3e490dc7e7d74b83f3a6b1ed85c8e66529c36cbff` |

In PowerShell, in the folder that holds the file, run these two commands (use the other file name on ARM64):

```text
Get-FileHash .\Git-2.56.1.2-64-bit.exe -Algorithm SHA256
Get-AuthenticodeSignature .\Git-2.56.1.2-64-bit.exe | Format-List Status, SignerCertificate
```

Run the installer only if all three are true:

- the hash equals the SHA-256 in the table (capital letters do not matter)
- `Status` is `Valid` (Microsoft, n.d.)
- the certificate subject names `Johannes Schindelin`, who maintains Git for Windows and signs this release

The suggested answers to the installer's questions are suitable for this chapter. Then open a new PowerShell window.

### Linux

Use your distribution's package manager. APT, used by Debian and Ubuntu, checks a signed package index and the checksums of packages (Debian Project, n.d.). Package managers show what they will download; read it before you agree.

```text
# Debian or Ubuntu
sudo apt install git

# Fedora
sudo dnf install git
```

Afterwards run `git --version` again.

## Motivation and intuition

You change a program and it stops working. What did you change? Or you get a good result and, a week later, cannot make it again. Copying folders named `final`, `final2` and `final-really` does not answer either question.

A version control tool keeps a history. At points that you choose, it saves a snapshot of your files, with a message saying why. You can compare snapshots, go back, and try an idea without losing the working version. **Git** is a widely used tool of this kind, and it keeps the whole history on your own computer (Chacon and Straub, 2014). This chapter needs no account and no online service.

## Key terms

- version control
- repository
- commit
- working tree
- staging area
- branch

## Concepts and definitions

> **Definition: version control**
> Version control records changes to files over time so that you can recall earlier versions (Chacon and Straub, 2014).

> **Definition: repository**
> A repository is a project together with its recorded history. Git keeps the history in a folder named `.git` inside the project.

> **Definition: commit**
> A commit is one recorded snapshot of the project, with an author, a time, a message and a link to the commit before it. Git names each commit by a hash, a long string computed from its content (Chacon and Straub, 2014).

A change passes through three places (Chacon and Straub, 2014):

> **Definition: working tree and staging area**
> The working tree is the files as they are now, which you edit. The staging area holds the changes you have selected for the next commit.

```mermaid
flowchart LR
  W["Working tree"] -- "git add" --> S["Staging area"]
  S -- "git commit" --> R["Repository (history)"]
```

**Text description of the diagram:** You edit files in the working tree. `git add` copies the changes you choose to the staging area. `git commit` records the staging area as a new commit in the repository.

> **Definition: branch**
> A branch is a movable name that points to a line of commits. New commits move the current branch forward.

Deleting a file in a later commit does not remove it from earlier commits. This is why secrets need care **before** the first commit.

## Step by step

The commands in this section are the same in the macOS or Linux shell and in PowerShell. Type them one at a time.

### Create a repository

```text
mkdir frilai-01-06
cd frilai-01-06
git init -b main
git config user.name "Your Name"
git config user.email "you@example.com"
mkdir src
mkdir data
```

`git init -b main` starts a repository whose first branch is called `main`. The two `git config` lines record who makes the commits **in this repository only**. `Your Name` and `you@example.com` are placeholders: put in your own. The name and address are stored in every commit, so anyone who receives the repository can read them.

### Make the files

Create these files with a text editor and save them as UTF-8. Do not make them with `>`, which in Windows PowerShell 5.1 writes UTF-16 (see [01-05](05-command-line-and-filesystems.md)).

`README.md`:

```text
# My first project

Run: python3 src/hello.py
```

`.gitignore`:

```text
# Secrets
.env
*.key

# Data and results: large or re-creatable
data/*
!data/README.md
results/

# Python
__pycache__/
.venv/
```

`data/README.md`:

```text
# Data

Where the files came from, and their checksums.
```

`src/hello.py`:

```text
print("hello, project")
```

`.env` (a pretend secret, never a real one):

```text
API_KEY=not-a-real-key
```

### Ignoring files

A `.gitignore` file lists patterns for files that Git should not record (Git project, n.d.-d):

| Pattern | Meaning |
|---|---|
| `.env` | a file with this name |
| `*.key` | any name ending in `.key`; `*` stands for any characters |
| `results/` | a directory with this name, and all inside it |
| `data/*` | everything directly inside `data` |
| `!data/README.md` | an exception: do record this file |

An exception cannot bring back a file whose parent directory is ignored. That is why the file says `data/*` and not `data/` (Git project, n.d.-d).

```text
git status --short
```

```text
?? .gitignore
?? README.md
?? data/
?? src/
```

`??` marks files that Git does not record yet. A new directory is shown by its name only. `.env` is not listed. To ask why:

```text
git check-ignore -v .env
```

```text
.gitignore:2:.env	.env
```

The answer names the file, the line number and the pattern that matched.

> **Warning:** `.gitignore` affects only files that Git does not already record. If a password or key was ever committed, treat it as leaked: cancel it and create a new one. Deleting the file or adding it to `.gitignore` does not remove it from the history. `git rm --cached .env` stops recording a file from the next commit on and keeps it on your disk.

Large files, such as datasets and model weights, do not belong in the repository either: every copy of the repository would carry them. Keep them outside the history, and record where they come from and their checksums.

### Make commits

```text
git add .gitignore README.md data/README.md src/hello.py
git status --short
git commit -m "Add project skeleton"
git log --oneline
```

After `git add`, the status shows `A` for "added":

```text
A  .gitignore
A  README.md
A  data/README.md
A  src/hello.py
```

`git log --oneline` shows one line: the first characters of the commit's hash and your message. Your hash will differ from anyone else's.

Now change `src/hello.py` to `print("hello again")`, save it, and look:

```text
git status --short
git diff
```

```text
 M src/hello.py
diff --git a/src/hello.py b/src/hello.py
index c93bef2..84cde7e 100644
--- a/src/hello.py
+++ b/src/hello.py
@@ -1 +1 @@
-print("hello, project")
+print("hello again")
```

The line beginning with `-` was removed and the one beginning with `+` was added. The `index` line holds hashes of the file's content. In the short status, the first column is about the staging area and the second about the working tree: ` M` means changed but not staged, and `M ` means staged.

```text
git add src/hello.py
git commit -m "Change the greeting"
```

### Undo changes

If you staged something by mistake, this takes it out of the staging area and **keeps** your edit (Git project, n.d.-e):

```text
git restore --staged src/hello.py
```

> **Warning:** The next command discards your uncommitted, unstaged changes to the one file you name. Here it throws away everything you changed in `README.md` since it was last staged or committed, and Git cannot bring that back.

To try it, first replace the text of `README.md` with any other word and save. Then run:

```text
git restore README.md
```

The file has its committed text again (Git project, n.d.-e).

### Try an idea on a branch

```text
git switch -c experiment
```

Change `src/hello.py` to `print("hello from a branch")`, save it, then run:

```text
git add src/hello.py
git commit -m "Try another greeting"
git switch main
git merge experiment
git branch -d experiment
git log --format=%s
```

`git switch main` puts the files back as they are on `main`. `git merge experiment` brings the commit from the branch into `main`. `git branch -d` removes the branch name; it refuses if the branch has commits that were not merged. The last command prints the messages, newest first:

```text
Try another greeting
Change the greeting
Add project skeleton
```

If two branches change the same lines, Git stops and asks you to choose. That is called a merge conflict, and it cannot happen in the steps above.

### A layout that others can run

```text
my-project/
├── README.md       how to set up and run
├── .gitignore      what Git must not record
├── src/            your programs
├── data/
│   └── README.md   where the data came from, with checksums
└── results/        output that the programs can make again
```

This follows the advice to keep each project in its own directory, with source code, data and results apart, and a file that explains it (Wilson et al., 2017). The `README.md` should say which Python version to use and the exact commands to run. Commit the programs and the descriptions. Keep secrets, large data and results out.

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `with`, `lambda`, `hashlib` or `subprocess` yet.

### The layout and a checksum

A **checksum** such as SHA-256 is a short string computed from a file's bytes. If the bytes change, it changes. Writing it next to a description of the data lets a reader check that they have the same file (Python Software Foundation, n.d.-a). Save this as `layout.py`.

```python
import hashlib
import tempfile
from pathlib import Path

data = b"x,y\n1,2\n"  # the content of a small data file
checksum = hashlib.sha256(data).hexdigest()

files = {
    "README.md": "# My first project\n",
    ".gitignore": ".env\ndata/*\n!data/README.md\n",
    "src/hello.py": "print('hello, project')\n",
    "data/README.md": "points.csv SHA-256: " + checksum + "\n",
}

with tempfile.TemporaryDirectory() as folder:
    project = Path(folder)
    for name, text in files.items():
        path = project / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    for path in sorted(project.rglob("*"), key=lambda p: p.as_posix()):
        if path.is_file():
            print(path.relative_to(project).as_posix())

print("checksum starts with", checksum[:16])
print("same data?", hashlib.sha256(b"x,y\n1,2\n").hexdigest() == checksum)
print("changed data?", hashlib.sha256(b"x,y\n1,3\n").hexdigest() == checksum)
```

**Expected output**

```text
.gitignore
README.md
data/README.md
src/hello.py
checksum starts with 81bf9fa83c6f7f15
same data? True
changed data? False
```

`b"..."` is a string of bytes. `mkdir(parents=True, exist_ok=True)` also makes the directories above, and does not complain if they exist. `key=lambda p: p.as_posix()` sorts by the path written with `/`, so the order is the same on every system.

### Checking what would be recorded

This program makes a temporary project, starts a repository and asks Git what it sees. It needs `git` to be installed. Save it as `ignore_demo.py`.

```python
import os
import subprocess
import tempfile
from pathlib import Path


def git(*arguments, folder, environment):
    result = subprocess.run(
        ["git", *arguments],
        cwd=folder,
        env=environment,
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


with tempfile.TemporaryDirectory() as temporary:
    top = Path(temporary)
    project = top / "project"
    (project / "src").mkdir(parents=True)
    (project / "data").mkdir()

    # Use an empty settings file, so your own Git settings change nothing
    (top / "settings").write_text("", encoding="utf-8")
    environment = dict(os.environ)
    environment["GIT_CONFIG_GLOBAL"] = str(top / "settings")
    environment["GIT_CONFIG_NOSYSTEM"] = "1"
    environment["XDG_CONFIG_HOME"] = str(top)

    (project / ".gitignore").write_text(".env\ndata/*\n!data/README.md\n", encoding="utf-8")
    (project / ".env").write_text("API_KEY=not-a-real-key\n", encoding="utf-8")
    (project / "data" / "README.md").write_text("# Data\n", encoding="utf-8")
    (project / "data" / "points.csv").write_text("x,y\n1,2\n", encoding="utf-8")
    (project / "src" / "hello.py").write_text("print('hello')\n", encoding="utf-8")

    git("init", "--quiet", folder=project, environment=environment)
    listing = git(
        "status", "--short", "--untracked-files=all",
        folder=project, environment=environment,
    )
    print(listing, end="")
```

**Expected output**

```text
?? .gitignore
?? data/README.md
?? src/hello.py
```

`.env` and `data/points.csv` exist, but the patterns keep them out. In `git(*arguments, ...)`, the `*` collects the words into one list, which is then passed to Git.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "not a git repository" | You are outside the project | `cd` into it |
| A change is missing from a commit | It was not staged | `git add` the file again, then commit |
| Git asks who you are | No name or email set | Set them as shown above |
| A file in `.gitignore` is still recorded | It was committed earlier | `git rm --cached <file>`, and replace any secret |
| A warning about LF and CRLF on Windows | The systems end lines differently | It is a warning; the command still runs |
| `git add .` recorded too much | It adds every file that is not ignored | Read `git status` before you commit |

## Summary

- A commit is a snapshot with a message; the history stays on your computer.
- Changes go from the working tree to the staging area (`git add`) to the repository (`git commit`).
- `git restore --staged` keeps your edit; `git restore` discards it.
- `.gitignore` works only for files not yet recorded, so set it up first.
- A clear layout, a README and checksums let someone else run your project.

## Exercises

1. ★ Name the three places a change passes through, and the two commands that move it.
2. ★★ You edit a file, run `git add` on it, then edit it again. What does `git status --short` show, and what would `git commit` record?
3. ★★ Write `.gitignore` lines that ignore every file ending in `.ckpt` and the whole directory `logs`.
4. ★★★ You committed `.env` with a real key by mistake. Is adding `.env` to `.gitignore` enough? What should you do?
5. ★★★ In `ignore_demo.py`, change `data/*` to `data/`. Predict the output, then run it.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

Working tree, staging area and repository. `git add` moves changes to the staging area, and `git commit` records them in the repository.

</details>

<details markdown="1">
<summary>Solution 2</summary>

It shows `MM` before the file name: the first edit is staged and the second is not. A commit records only the first edit.

</details>

<details markdown="1">
<summary>Solution 3</summary>

```text
*.ckpt
logs/
```

</details>

<details markdown="1">
<summary>Solution 4</summary>

No. Cancel the key and make a new one, because the old one is in the history. Add `.env` to `.gitignore`, run `git rm --cached .env` and commit, so that later commits do not contain it. If you had already shared the repository, others have the old key.

</details>

<details markdown="1">
<summary>Solution 5</summary>

`data/README.md` disappears from the output, leaving `.gitignore` and `src/hello.py`. The whole directory is ignored, so the exception cannot bring the file back.

</details>

## References

- Apple. (n.d.). *Code signing requirement language* (Documentation Archive). https://developer.apple.com/library/archive/documentation/Security/Conceptual/CodeSigningGuide/RequirementLang/RequirementLang.html (accessed 2026-12-22)
  - Supports: the `anchor apple` requirement for code signed by Apple as its own.
- Chacon, S., and Straub, B. (2014). *Pro Git* (2nd ed.). Apress. https://git-scm.com/book/en/v2 (accessed 2026-12-22)
  - Supports: what version control is and that Git keeps the history locally (Ch. 1); snapshots, checksums and the three states ("What is Git?"); installing on macOS ("Installing Git").
- Debian Project. (n.d.). *apt-secure(8)* (Debian trixie manual pages). https://manpages.debian.org/trixie/apt/apt-secure.8.en.html (accessed 2026-12-22)
  - Supports: APT checks the signature of the repository's Release file.
- Git project. (n.d.-a). *git-init* documentation, version 2.28.0. https://github.com/git/git/blob/v2.28.0/Documentation/git-init.txt
  - Supports: the `--initial-branch` (`-b`) option, absent from the 2.27.0 text.
- Git project. (n.d.-b). *COPYING* (Git 2.50.0 license). https://github.com/git/git/blob/v2.50.0/COPYING
  - Supports: Git is licensed under GPL version 2.
- Git project. (n.d.-c). *Install for macOS*. https://git-scm.com/install/mac (accessed 2026-12-22)
  - Supports: Apple ships Git with the Xcode Command Line Tools, installed with `xcode-select --install`.
- Git project. (n.d.-d). *gitignore* documentation, version 2.42.0. https://git-scm.com/docs/gitignore/2.42.0
  - Supports: pattern format, negation and excluded parent directories; tracked files are not affected.
- Git project. (n.d.-e). *git-restore* documentation, version 2.50.0. https://git-scm.com/docs/git-restore/2.50.0
  - Supports: restoring the working tree and, with `--staged`, the staging area.
- Microsoft. (n.d.). *Get-AuthenticodeSignature* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-authenticodesignature?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: reading the signature of a file and its status on Windows.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: hashlib*. https://docs.python.org/3.14/library/hashlib.html
  - Supports: SHA-256 in the standard library.
- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L., and Teal, T. K. (2017). Good enough practices in scientific computing. *PLOS Computational Biology*, 13(6), e1005510. https://doi.org/10.1371/journal.pcbi.1005510
  - Supports: one directory per project with separate data, results and source directories and a README (section "Project organization").

## Related chapters

- [01-05 Command line and file systems](05-command-line-and-filesystems.md)
- 02-09 Reproducibility

[← 01-05 Command line and file systems](05-command-line-and-filesystems.md) · [Part 01](README.md) · 02-01 Python basics →
