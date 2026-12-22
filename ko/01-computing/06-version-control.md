# 버전 관리

**한국어** · [English](../../en/01-computing/06-version-control.md)

[← 01-05 명령줄과 파일 시스템](05-command-line-and-filesystems.md) · [01부](README.md) · 02-01 Python 기초 →

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- Git을 설치하고 내려받은 파일 확인하기
- 프로젝트의 변경을 커밋으로 기록하고 이력 읽기
- 어떤 명령이 작업 내용을 버리는지 알고 변경 되돌리기
- `.gitignore`로 비밀 정보와 큰 파일을 저장소에서 제외하기
- 다른 사람이 다시 실행할 수 있도록 프로젝트 구성하기

## 선수 지식

- [01-05 명령줄과 파일 시스템](05-command-line-and-filesystems.md)
- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)(Python 스크립트 실행, 반복문, 함수)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리와 Git) | Python과 Git을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 약 40분과 설치 시간 | Git이 없다면 Git(아래 참고). Python 패키지와 데이터는 없음 |

[00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)로 설치한 Python 3.10 이상을 사용합니다. `git init -b`가 2.28 버전에서 추가되었으므로 Git 2.28 이상이 필요합니다(Git project, n.d.-a).

## 시작하기 전에

### Git이 설치되어 있는지 확인하기

```text
git --version
```

2.28 이상의 버전이 출력되면 다음 절로 넘어갑니다.

> **주의:** 아래 절차는 소프트웨어를 내려받아 설치합니다. Git은 GNU General Public License 버전 2를 따르는 자유 소프트웨어입니다(Git project, n.d.-b). 크기는 1 MB = 1,048,576바이트입니다.

### macOS

Git 프로젝트는 여러 방법을 안내합니다. 여기서는 Git이 포함된 Apple의 Command Line Tools를 사용합니다(Chacon and Straub, 2014; Git project, n.d.-c).

```text
xcode-select --install
```

창이 열립니다. 라이선스를 읽고, 표시되는 크기만큼 디스크에 여유가 있는지 확인한 뒤 설치를 시작하십시오. 설치가 끝나면 `git` 프로그램에 Apple의 서명이 있는지 확인합니다.

```text
codesign --verify --verbose=2 -R="anchor apple" "$(xcrun -f git)"
```

서명이 정상이면 다음 세 줄로 끝납니다. Xcode 애플리케이션이 설치되어 있으면 각 줄의 앞부분이 다를 수 있습니다.

```text
/Library/Developer/CommandLineTools/usr/bin/git: valid on disk
/Library/Developer/CommandLineTools/usr/bin/git: satisfies its Designated Requirement
/Library/Developer/CommandLineTools/usr/bin/git: explicit requirement satisfied
```

`anchor apple`은 "Apple이 자사 코드로 서명함"을 뜻합니다(Apple, n.d.). 명령이 오류를 보고하면 그 Git은 사용하지 마십시오.

### Windows

[Git for Windows 2.56.1(2) 릴리스](https://github.com/git-for-windows/git/releases/tag/v2.56.1.windows.2)에서 설치 파일을 내려받으십시오. [Git 내려받기 페이지](https://git-scm.com/install/windows)가 2026-12-22에 최신으로 연결한 릴리스입니다.

| 파일 | 대상 | 크기 | SHA-256 |
|---|---|---|---|
| `Git-2.56.1.2-64-bit.exe` | 대부분의 PC(x64) | 71.8 MB | `4666c08263a3d9e2b2631cc27a4b4b4fac67ce9815470b8fe10219dc09bd8b1f` |
| `Git-2.56.1.2-arm64.exe` | ARM64 PC | 69.5 MB | `5ff5bb442ad5cfead030b4a3e490dc7e7d74b83f3a6b1ed85c8e66529c36cbff` |

PowerShell에서 파일이 있는 폴더로 가서 다음 두 명령을 실행하십시오(ARM64에서는 다른 파일 이름을 씁니다).

```text
Get-FileHash .\Git-2.56.1.2-64-bit.exe -Algorithm SHA256
Get-AuthenticodeSignature .\Git-2.56.1.2-64-bit.exe | Format-List Status, SignerCertificate
```

다음 세 가지가 모두 맞을 때에만 설치 파일을 실행하십시오.

- 해시가 표의 SHA-256과 같음(대소문자는 상관없음)
- `Status`가 `Valid`임(Microsoft, n.d.)
- 인증서의 주체(Subject)에 `Johannes Schindelin`이 있음. Git for Windows의 관리자이며 이 릴리스에 서명한 사람입니다

설치 프로그램의 질문에는 제안된 답을 그대로 골라도 이 장에 알맞습니다. 그다음 PowerShell 창을 새로 여십시오.

### Linux

배포판의 패키지 관리자를 사용합니다. Debian과 Ubuntu가 쓰는 APT는 서명된 패키지 색인과 패키지의 체크섬을 확인합니다(Debian Project, n.d.). 패키지 관리자는 무엇을 내려받을지 보여 주므로 읽어 본 뒤 동의하십시오.

```text
# Debian or Ubuntu
sudo apt install git

# Fedora
sudo dnf install git
```

그다음 `git --version`을 다시 실행합니다.

## 동기와 직관

프로그램을 고쳤더니 동작하지 않습니다. 무엇을 바꿨을까요? 또는 좋은 결과를 얻었는데 일주일 뒤에 다시 만들 수 없습니다. `final`, `final2`, `final-really` 같은 이름의 폴더를 복사해 두는 방법은 두 질문 어느 쪽에도 답하지 못합니다.

버전 관리 도구는 이력을 남깁니다. 여러분이 정한 시점마다 파일의 스냅숏을 까닭을 적은 메시지와 함께 저장합니다. 스냅숏을 비교하고, 되돌아가고, 동작하는 판을 잃지 않고 새 생각을 시험할 수 있습니다. **Git**은 그런 도구 가운데 널리 쓰이는 것으로, 전체 이력을 내 컴퓨터에 보관합니다(Chacon and Straub, 2014). 이 장에는 계정도 온라인 서비스도 필요 없습니다.

## 핵심 용어

- 버전 관리(version control)
- 저장소(repository)
- 커밋(commit)
- 작업 트리(working tree)
- 스테이징 영역(staging area)
- 브랜치(branch)

## 개념과 정의

> **정의 (Definition): 버전 관리**
> 파일의 변경을 시간에 따라 기록해 이전 판을 다시 불러올 수 있게 하는 것입니다(Chacon and Straub, 2014).

> **정의 (Definition): 저장소**
> 프로젝트와 그 기록된 이력을 함께 이르는 말입니다. Git은 프로젝트 안의 `.git` 폴더에 이력을 보관합니다.

> **정의 (Definition): 커밋**
> 프로젝트의 스냅숏 하나를 기록한 것으로, 작성자, 시각, 메시지, 직전 커밋으로의 연결을 가집니다. Git은 내용으로 계산한 긴 글자열인 해시로 각 커밋에 이름을 붙입니다(Chacon and Straub, 2014).

변경은 세 곳을 거칩니다(Chacon and Straub, 2014).

> **정의 (Definition): 작업 트리와 스테이징 영역**
> 작업 트리는 지금 편집하는 상태의 파일들입니다. 스테이징 영역은 다음 커밋에 넣으려고 고른 변경을 담아 두는 곳입니다.

```mermaid
flowchart LR
  W["작업 트리"] -- "git add" --> S["스테이징 영역"]
  S -- "git commit" --> R["저장소 (이력)"]
```

**그림 설명:** 작업 트리에서 파일을 편집합니다. `git add`는 고른 변경을 스테이징 영역에 복사합니다. `git commit`은 스테이징 영역을 저장소의 새 커밋으로 기록합니다.

> **정의 (Definition): 브랜치**
> 이어진 커밋들의 끝을 가리키는, 움직이는 이름입니다. 새 커밋을 만들면 현재 브랜치가 앞으로 나아갑니다.

나중 커밋에서 파일을 삭제해도 이전 커밋에서는 지워지지 않습니다. 그래서 비밀 정보는 첫 커밋 **전에** 조심해야 합니다.

## 단계별 설명

이 절의 명령은 macOS나 Linux의 셸과 PowerShell에서 똑같습니다. 한 줄씩 입력하십시오.

### 저장소 만들기

```text
mkdir frilai-01-06
cd frilai-01-06
git init -b main
git config user.name "Your Name"
git config user.email "you@example.com"
mkdir src
mkdir data
```

`git init -b main`은 첫 브랜치 이름이 `main`인 저장소를 시작합니다. `git config` 두 줄은 **이 저장소에서만** 누가 커밋하는지 기록합니다. `Your Name`과 `you@example.com`은 자리 표시자이므로 자신의 것을 넣으십시오. 이름과 주소는 모든 커밋에 저장되므로 저장소를 받는 누구나 읽을 수 있습니다.

### 파일 만들기

다음 파일들을 텍스트 편집기로 만들어 UTF-8로 저장하십시오. `>`로 만들지 마십시오. Windows PowerShell 5.1에서는 UTF-16으로 씁니다([01-05](05-command-line-and-filesystems.md) 참고).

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

`.env` (연습용 가짜 비밀이며, 진짜 값을 넣지 마십시오):

```text
API_KEY=not-a-real-key
```

### 파일 제외하기

`.gitignore` 파일에는 Git이 기록하지 말아야 할 파일의 패턴을 적습니다(Git project, n.d.-d).

| 패턴 | 뜻 |
|---|---|
| `.env` | 이 이름의 파일 |
| `*.key` | `.key`로 끝나는 모든 이름. `*`는 아무 글자열이나 뜻함 |
| `results/` | 이 이름의 디렉터리와 그 안의 모든 것 |
| `data/*` | `data` 바로 안의 모든 것 |
| `!data/README.md` | 예외: 이 파일은 기록함 |

부모 디렉터리가 제외되면 예외로도 그 안의 파일을 되살릴 수 없습니다. 그래서 `data/`가 아니라 `data/*`라고 씁니다(Git project, n.d.-d).

```text
git status --short
```

```text
?? .gitignore
?? README.md
?? data/
?? src/
```

`??`는 Git이 아직 기록하지 않는 파일입니다. 새 디렉터리는 이름만 표시됩니다. `.env`는 목록에 없습니다. 까닭을 물으려면 다음과 같이 합니다.

```text
git check-ignore -v .env
```

```text
.gitignore:2:.env	.env
```

파일 이름, 줄 번호, 일치한 패턴을 알려 줍니다.

> **주의:** `.gitignore`는 Git이 아직 기록하지 않는 파일에만 적용됩니다. 비밀번호나 키를 한 번이라도 커밋했다면 유출된 것으로 보고 폐기한 뒤 새로 만드십시오. 파일을 삭제하거나 `.gitignore`에 추가해도 이력에서는 사라지지 않습니다. `git rm --cached .env`는 다음 커밋부터 파일을 기록하지 않으며 디스크의 파일은 남겨 둡니다.

데이터셋이나 모델 가중치 같은 큰 파일도 저장소에 두지 않습니다. 저장소의 모든 복사본이 그 파일을 끌고 다니게 되기 때문입니다. 이력 밖에 두고 출처와 체크섬을 기록하십시오.

### 커밋 만들기

```text
git add .gitignore README.md data/README.md src/hello.py
git status --short
git commit -m "Add project skeleton"
git log --oneline
```

`git add` 뒤의 상태에는 "added"를 뜻하는 `A`가 보입니다.

```text
A  .gitignore
A  README.md
A  data/README.md
A  src/hello.py
```

`git log --oneline`은 커밋 해시의 앞부분과 메시지를 한 줄로 보여 줍니다. 해시는 사람마다 다릅니다.

이제 `src/hello.py`를 `print("hello again")`으로 바꾸어 저장하고 확인합니다.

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

`-`로 시작하는 줄은 지워진 줄이고 `+`로 시작하는 줄은 추가된 줄입니다. `index` 줄에는 파일 내용의 해시가 있습니다. 짧은 상태 표시에서 첫째 칸은 스테이징 영역, 둘째 칸은 작업 트리에 관한 것입니다. ` M`은 바뀌었지만 스테이징하지 않음을, `M `은 스테이징했음을 뜻합니다.

```text
git add src/hello.py
git commit -m "Change the greeting"
```

### 변경 되돌리기

실수로 스테이징했다면 다음 명령으로 스테이징 영역에서 빼며, 편집 내용은 **남습니다**(Git project, n.d.-e).

```text
git restore --staged src/hello.py
```

> **주의:** 다음 명령은 지정한 파일 하나의 커밋하지 않고 스테이징하지 않은 변경을 버립니다. 여기서는 `README.md`를 마지막으로 스테이징하거나 커밋한 뒤에 바꾼 내용이 모두 사라지며, Git으로 되살릴 수 없습니다.

시험해 보려면 먼저 `README.md`의 글을 아무 단어로 바꾸어 저장한 다음 실행하십시오.

```text
git restore README.md
```

파일이 커밋했던 글로 돌아옵니다(Git project, n.d.-e).

### 브랜치에서 생각 시험하기

```text
git switch -c experiment
```

`src/hello.py`를 `print("hello from a branch")`로 바꾸어 저장한 다음 실행합니다.

```text
git add src/hello.py
git commit -m "Try another greeting"
git switch main
git merge experiment
git branch -d experiment
git log --format=%s
```

`git switch main`은 파일을 `main`의 상태로 되돌립니다. `git merge experiment`는 브랜치의 커밋을 `main`으로 가져옵니다. `git branch -d`는 브랜치 이름을 지우며, 병합하지 않은 커밋이 있으면 거부합니다. 마지막 명령은 메시지를 최신 것부터 출력합니다.

```text
Try another greeting
Change the greeting
Add project skeleton
```

두 브랜치가 같은 줄을 바꾸면 Git은 멈추고 어느 쪽을 택할지 묻습니다. 이를 병합 충돌(merge conflict)이라고 하며, 위의 절차에서는 일어나지 않습니다.

### 다른 사람이 실행할 수 있는 구성

```text
my-project/
├── README.md       준비와 실행 방법
├── .gitignore      Git이 기록하지 말아야 할 것
├── src/            프로그램
├── data/
│   └── README.md   데이터의 출처와 체크섬
└── results/        프로그램이 다시 만들 수 있는 출력
```

프로젝트마다 디렉터리를 따로 두고, 소스 코드와 데이터와 결과를 나누며, 설명 파일을 두라는 조언을 따른 것입니다(Wilson et al., 2017). `README.md`에는 사용할 Python 버전과 정확한 실행 명령을 적습니다. 프로그램과 설명은 커밋하고, 비밀 정보와 큰 데이터와 결과는 제외합니다.

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `with`, `lambda`, `hashlib`, `subprocess` 등을 지금 익힐 필요는 없습니다.

### 구성과 체크섬

SHA-256 같은 **체크섬**(checksum)은 파일의 바이트로 계산한 짧은 글자열입니다. 바이트가 바뀌면 체크섬도 바뀝니다. 데이터 설명 옆에 적어 두면 읽는 사람이 같은 파일인지 확인할 수 있습니다(Python Software Foundation, n.d.-a). `layout.py`로 저장합니다.

```python
import hashlib
import tempfile
from pathlib import Path

data = b"x,y\n1,2\n"  # 작은 데이터 파일의 내용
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

**예상 출력**

```text
.gitignore
README.md
data/README.md
src/hello.py
checksum starts with 81bf9fa83c6f7f15
same data? True
changed data? False
```

`b"..."`는 바이트 문자열입니다. `mkdir(parents=True, exist_ok=True)`는 위쪽 디렉터리도 만들고, 이미 있어도 오류를 내지 않습니다. `key=lambda p: p.as_posix()`는 `/`로 쓴 경로를 기준으로 정렬하므로 모든 시스템에서 순서가 같습니다.

### 무엇이 기록될지 확인하기

이 프로그램은 임시 프로젝트를 만들고 저장소를 시작한 뒤 Git이 무엇을 보는지 묻습니다. `git`이 설치되어 있어야 합니다. `ignore_demo.py`로 저장합니다.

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

    # 빈 설정 파일을 써서 여러분의 Git 설정이 영향을 주지 않게 합니다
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

**예상 출력**

```text
?? .gitignore
?? data/README.md
?? src/hello.py
```

`.env`와 `data/points.csv`는 있지만 패턴에 따라 제외됩니다. `git(*arguments, ...)`의 `*`는 단어들을 하나의 목록으로 모으며, 이 목록이 Git에 전달됩니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "not a git repository" | 프로젝트 밖에 있음 | `cd`로 프로젝트에 들어갑니다 |
| 커밋에 변경이 빠져 있음 | 스테이징하지 않음 | 파일을 다시 `git add`한 뒤 커밋합니다 |
| Git이 누구인지 물음 | 이름이나 이메일을 설정하지 않음 | 위와 같이 설정합니다 |
| `.gitignore`에 적은 파일이 계속 기록됨 | 이전에 커밋한 파일임 | `git rm --cached <파일>`을 실행하고, 비밀 정보라면 교체합니다 |
| Windows에서 LF와 CRLF 경고 | 시스템마다 줄 끝 표시가 다름 | 경고일 뿐이며 명령은 실행됩니다 |
| `git add .`로 너무 많이 기록됨 | 제외되지 않은 모든 파일을 추가함 | 커밋 전에 `git status`를 읽습니다 |

## 요약

- 커밋은 메시지가 붙은 스냅숏이며, 이력은 내 컴퓨터에 남습니다.
- 변경은 작업 트리에서 스테이징 영역(`git add`)을 거쳐 저장소(`git commit`)로 갑니다.
- `git restore --staged`는 편집을 남기고, `git restore`는 버립니다.
- `.gitignore`는 아직 기록하지 않은 파일에만 통하므로 먼저 만듭니다.
- 분명한 구성, README, 체크섬이 있으면 다른 사람이 프로젝트를 실행할 수 있습니다.

## 연습 문제

1. ★ 변경이 거치는 세 곳과, 변경을 옮기는 두 명령을 말하십시오.
2. ★★ 파일을 편집하고 `git add`한 뒤 다시 편집했습니다. `git status --short`는 무엇을 보여 주며, `git commit`은 무엇을 기록합니까?
3. ★★ `.ckpt`로 끝나는 모든 파일과 `logs` 디렉터리 전체를 제외하는 `.gitignore` 줄을 작성하십시오.
4. ★★★ 진짜 키가 든 `.env`를 실수로 커밋했습니다. `.gitignore`에 `.env`를 추가하면 충분합니까? 무엇을 해야 합니까?
5. ★★★ `ignore_demo.py`에서 `data/*`를 `data/`로 바꾸십시오. 출력을 예측한 뒤 실행하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

작업 트리, 스테이징 영역, 저장소입니다. `git add`는 변경을 스테이징 영역으로 옮기고, `git commit`은 저장소에 기록합니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

파일 이름 앞에 `MM`이 표시됩니다. 첫 번째 편집은 스테이징되었고 두 번째 편집은 아닙니다. 커밋은 첫 번째 편집만 기록합니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

```text
*.ckpt
logs/
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

충분하지 않습니다. 이전 키가 이력에 남아 있으므로 키를 폐기하고 새로 만드십시오. `.gitignore`에 `.env`를 추가하고 `git rm --cached .env`를 실행한 뒤 커밋하면 이후 커밋에는 들어가지 않습니다. 저장소를 이미 공유했다면 다른 사람도 이전 키를 가지고 있습니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

출력에서 `data/README.md`가 빠지고 `.gitignore`와 `src/hello.py`만 남습니다. 디렉터리 전체가 제외되어 예외로도 그 파일을 되살릴 수 없기 때문입니다.

</details>

## 참고 문헌

- Apple. (n.d.). *Code signing requirement language* (Documentation Archive). https://developer.apple.com/library/archive/documentation/Security/Conceptual/CodeSigningGuide/RequirementLang/RequirementLang.html (accessed 2026-12-22)
  - Supports: Apple 자사 코드의 서명을 뜻하는 `anchor apple` 요구 조건.
- Chacon, S., and Straub, B. (2014). *Pro Git* (2nd ed.). Apress. https://git-scm.com/book/en/v2 (accessed 2026-12-22)
  - Supports: 버전 관리의 뜻과 Git이 이력을 로컬에 보관한다는 점(1장), 스냅숏, 체크섬, 세 가지 상태("What is Git?"), macOS 설치("Installing Git").
- Debian Project. (n.d.). *apt-secure(8)* (Debian trixie manual pages). https://manpages.debian.org/trixie/apt/apt-secure.8.en.html (accessed 2026-12-22)
  - Supports: APT가 저장소 Release 파일의 서명을 확인함.
- Git project. (n.d.-a). *git-init* documentation, version 2.28.0. https://github.com/git/git/blob/v2.28.0/Documentation/git-init.txt
  - Supports: `--initial-branch`(`-b`) 옵션이며 2.27.0 문서에는 없음.
- Git project. (n.d.-b). *COPYING* (Git 2.50.0 license). https://github.com/git/git/blob/v2.50.0/COPYING
  - Supports: Git의 라이선스는 GPL 버전 2임.
- Git project. (n.d.-c). *Install for macOS*. https://git-scm.com/install/mac (accessed 2026-12-22)
  - Supports: Apple이 Xcode Command Line Tools에 Git을 포함해 배포하며 `xcode-select --install`로 설치함.
- Git project. (n.d.-d). *gitignore* documentation, version 2.42.0. https://git-scm.com/docs/gitignore/2.42.0
  - Supports: 패턴 형식, 부정 패턴과 제외된 부모 디렉터리, 추적 중인 파일에는 적용되지 않음.
- Git project. (n.d.-e). *git-restore* documentation, version 2.50.0. https://git-scm.com/docs/git-restore/2.50.0
  - Supports: 작업 트리 복원과, `--staged`를 쓴 스테이징 영역 복원.
- Microsoft. (n.d.). *Get-AuthenticodeSignature* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-authenticodesignature?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: Windows에서 파일의 서명과 상태를 읽는 명령.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: hashlib*. https://docs.python.org/3.14/library/hashlib.html
  - Supports: 표준 라이브러리의 SHA-256.
- Wilson, G., Bryan, J., Cranston, K., Kitzes, J., Nederbragt, L., and Teal, T. K. (2017). Good enough practices in scientific computing. *PLOS Computational Biology*, 13(6), e1005510. https://doi.org/10.1371/journal.pcbi.1005510
  - Supports: 프로젝트마다 디렉터리 하나, 데이터·결과·소스 디렉터리 분리, README("Project organization" 절).

## 관련 장

- [01-05 명령줄과 파일 시스템](05-command-line-and-filesystems.md)
- 02-09 재현성

[← 01-05 명령줄과 파일 시스템](05-command-line-and-filesystems.md) · [01부](README.md) · 02-01 Python 기초 →
