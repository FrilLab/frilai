# 명령줄과 파일 시스템

**한국어** · [English](../../en/01-computing/05-command-line-and-filesystems.md)

[← 01-04 메모리와 대역폭](04-memory-and-bandwidth.md) · [01부](README.md) · [01-06 버전 관리 →](06-version-control.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 셸이 무엇이며 명령이 어디에서 실행되는지 설명하기
- 디렉터리 사이를 이동하고 절대 경로와 상대 경로 구별하기
- 파일을 만들고 복사, 이동, 삭제하며 어떤 명령이 덮어쓰거나 삭제하는지 말하기
- 파이프로 두 명령 연결하기
- 환경 변수를 읽고 설정하고 제거하며 `PATH`의 용도 설명하기

## 선수 지식

- [00-01 인공지능이란 무엇인가](../00-orientation/01-what-is-ai.md)
- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md): [터미널을 열고 Python을 확인하는 방법](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)이 있습니다

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽고 입력하는 데 약 40분 | Python만. 패키지와 데이터는 없음 |

Python 3.10 이상을 사용합니다. 설치가 필요하면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따르십시오. 이 절차는 Python 3.14.11을 설치하며 체크섬 확인 단계가 있습니다.

명령은 두 환경용으로 보여 줍니다.

- **macOS와 Linux:** 터미널 애플리케이션과 그것이 시작하는 셸(macOS는 보통 `zsh`, Linux는 보통 `bash`).
- **Windows:** PowerShell.

한 줄을 입력하고 Enter를 누른 다음 응답을 읽고 나서 다음 줄을 입력하십시오. 배우는 동안에는 블록 전체를 한꺼번에 붙여 넣지 마십시오.

## 동기와 직관

마우스로는 대상을 하나씩 가리킵니다. 명령줄에서는 원하는 일을 글로 적습니다. 글로 적은 명령은 다시 읽고, 동료에게 보내고, 파일에 저장하고, 똑같이 반복할 수 있습니다. AI 작업 도구 상당수는 이렇게 실행하며, 빌려 쓰거나 함께 쓰는 컴퓨터 중에는 명령줄만 제공하는 것이 많습니다.

컴퓨터의 파일들을 폴더의 나무라고 생각해 보십시오. 어느 순간이든 여러분은 그중 한 폴더에 서 있습니다. 명령은 서 있는 자리에서 동작하므로 지금 어디에 있는지 아는 것이 중요합니다.

## 핵심 용어

- 셸(shell)
- 명령(command)
- 파일 시스템(file system)
- 디렉터리(directory), 폴더(folder)
- 경로(path), 절대 경로(absolute path), 상대 경로(relative path)
- 작업 디렉터리(working directory)
- 리디렉션(redirection)
- 파이프(pipe)
- 환경 변수(environment variable)

## 개념과 정의

### 터미널과 셸

> **정의 (Definition): 셸**
> 입력한 명령을 읽어 실행하고 결과를 보여 주는 프로그램입니다.

[터미널](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)은 창이고, 셸은 그 안에서 실행되는 프로그램입니다.

> **정의 (Definition): 명령**
> 셸에 내리는 지시 하나입니다. 보통 이름 뒤에 작업 대상인 **인수**(argument)가 옵니다. 그중 하이픈으로 시작해 동작 방식을 바꾸는 것을 **옵션**(option)이라고 합니다.

`cp -i fruit.txt copy.txt`에서 이름은 `cp`, 옵션은 `-i`, 나머지 두 인수는 파일 이름입니다.

### 파일, 디렉터리, 경로

> **정의 (Definition): 파일 시스템**
> [저장 장치](01-how-computers-work.md)의 데이터를 이름 있는 파일과 디렉터리로 정리하는 체계입니다.

> **정의 (Definition): 디렉터리**
> 파일과 다른 디렉터리를 담는 것으로, 폴더라고도 합니다.

디렉터리들은 나무 모양을 이룹니다. **경로**는 나무에서 무언가가 있는 곳을 이름 사이에 `/`를 넣어 나타낸 글자열입니다.

> **정의 (Definition): 절대 경로와 상대 경로**
> 절대 경로는 나무의 꼭대기에서 시작하므로 어디에서 읽어도 뜻이 같습니다. 상대 경로는 작업 디렉터리에서 시작합니다(The Open Group, 2024).

> **정의 (Definition): 작업 디렉터리**
> 셸(또는 프로그램)이 지금 있는 디렉터리입니다. 상대 경로는 여기를 기준으로 읽습니다(The Open Group, 2024).

| 표기 | 뜻 |
|---|---|
| `/home/you/notes.txt` | Linux의 절대 경로 |
| `/Users/you/notes.txt` | macOS의 절대 경로 |
| `C:\Users\you\notes.txt` | 드라이브 문자로 시작하는 Windows의 절대 경로 |
| `data/notes.txt` | 상대 경로 |
| `.` | 작업 디렉터리 자신 |
| `..` | 한 단계 위 디렉터리 |
| `~` | 내 홈 디렉터리 |

PowerShell은 이름 사이에 `\`뿐 아니라 `/`도 받아들입니다. 이름에 공백이 있으면 `"my notes.txt"`처럼 경로를 따옴표로 감쌉니다. 어떤 시스템은 `Notes.txt`와 `notes.txt`를 같은 파일로 보고 어떤 시스템은 다르게 보므로, 대소문자만으로 이름을 구별하지 마십시오.

### 환경 변수

> **정의 (Definition): 환경 변수**
> 프로세스가 가지고 있다가 자신이 시작하는 프로그램에 물려주는, 이름 붙은 글자 값입니다(The Open Group, 2024; Microsoft, n.d.-a).

[프로세스](01-how-computers-work.md)는 시작할 때 이 변수들의 복사본을 받습니다. 복사본을 바꿔도 자신을 시작한 프로세스의 변수는 바뀌지 않습니다.

중요한 변수 하나가 `PATH`입니다. 디렉터리 목록입니다. 경로 없이 명령 이름만 입력하면 셸은 그 디렉터리들에서 차례대로 같은 이름의 프로그램을 찾습니다(The Open Group, 2024). 디렉터리는 macOS와 Linux에서는 `:`로, Windows에서는 `;`로 구분합니다(Microsoft, n.d.-a).

## 단계별 설명

### 두 환경에서 같은 작업

| 작업 | macOS와 Linux | Windows(PowerShell) |
|---|---|---|
| 작업 디렉터리 보기 | `pwd` | `Get-Location` |
| 디렉터리 목록 보기 | `ls` | `Get-ChildItem` |
| 디렉터리 이동 | `cd data` | `cd data` |
| 디렉터리 만들기 | `mkdir data` | `mkdir data` |
| 파일 내용 보기 | `cat fruit.txt` | `Get-Content fruit.txt` |
| 파일 복사 | `cp -i a.txt b.txt` | `Copy-Item -Confirm a.txt b.txt` |
| 파일 이동이나 이름 바꾸기 | `mv -i a.txt b.txt` | `Move-Item a.txt b.txt` |
| 파일 삭제 | `rm -i a.txt` | `Remove-Item -Confirm a.txt` |
| 빈 디렉터리 삭제 | `rmdir data` | `rmdir data` |

### 연습용 디렉터리 만들기

**macOS와 Linux**

```text
pwd
mkdir frilai-01-05
cd frilai-01-05
pwd
```

**Windows(PowerShell)**

```text
Get-Location
mkdir frilai-01-05
cd frilai-01-05
Get-Location
```

두 번째 `pwd`나 `Get-Location`은 `frilai-01-05`로 끝나는 경로를 보여 줍니다. 아래의 모든 작업은 이 디렉터리 안에서 합니다. `mkdir`가 이름이 이미 있다고 하면 다른 이름을 고르십시오.

### 파일 쓰고 읽기

`>`와 `>>`는 명령의 출력을 화면 대신 파일로 보내는 **리디렉션**입니다. `>`는 파일을 새로 만들거나, **있는 파일의 내용 전체를 묻지 않고 바꿉니다.** `>>`는 끝에 덧붙입니다(Free Software Foundation, n.d.; Microsoft, n.d.-b).

**macOS와 Linux**

```text
echo "banana" > fruit.txt
echo "apple" >> fruit.txt
cat fruit.txt
ls
```

**Windows(PowerShell)**

```text
echo "banana" > fruit.txt
echo "apple" >> fruit.txt
Get-Content fruit.txt
Get-ChildItem
```

`cat`이나 `Get-Content`는 `banana`와 `apple` 두 줄을 출력합니다.

> **참고:** Windows에 기본으로 들어 있는 Windows PowerShell 5.1은 `>`로 만든 파일을 UTF-16이라는 인코딩으로 씁니다. PowerShell 7은 UTF-8로 씁니다(Microsoft, n.d.-b; n.d.-c). 프로그램이 읽을 파일은 텍스트 편집기로 만들어 UTF-8로 저장하십시오.

### 복사와 이동

> **주의:** `cp`와 `mv`는 같은 이름의 파일이 있으면 바꿔 버릴 수 있고, 그러면 이전 내용은 사라집니다(The Open Group, 2024). `-i` 옵션을 붙이면 먼저 묻습니다. `Copy-Item`도 파일을 덮어쓰며(Microsoft, n.d.-d), `-Confirm`을 붙이면 복사 전에 묻습니다. `Move-Item`은 대상 파일이 있으면 오류를 내고 멈춥니다(Microsoft, n.d.-e).

**macOS와 Linux**

```text
cp -i fruit.txt copy.txt
mkdir data
mv -i copy.txt data/copy.txt
ls data
cd data
pwd
cd ..
```

**Windows(PowerShell)**

```text
Copy-Item -Confirm fruit.txt copy.txt
mkdir data
Move-Item copy.txt data/copy.txt
Get-ChildItem data
cd data
Get-Location
cd ..
```

`ls data`나 `Get-ChildItem data`는 `copy.txt`를 보여 줍니다. `data` 안에서 실행한 `pwd`는 `frilai-01-05/data`(또는 `frilai-01-05\data`)로 끝납니다. `cd ..`로 다시 위로 올라옵니다. PowerShell이 확인을 요청하면 `Y`를 입력하고 Enter를 누르십시오.

### 파이프

`|`로 쓰는 **파이프**는 한 명령의 출력을 다음 명령에 넘깁니다(Free Software Foundation, n.d.).

**macOS와 Linux**

```text
cat fruit.txt | sort
```

**Windows(PowerShell)**

```text
Get-Content fruit.txt | Sort-Object
```

둘 다 `apple`, `banana` 순서로 출력합니다. 파일 자체는 바뀌지 않습니다.

### 환경 변수

`python3 -c`(또는 `py -c`)는 따옴표 안의 짧은 프로그램을 실행합니다.

**macOS와 Linux**

```text
export GREETING="hello"
echo "$GREETING"
python3 -c "import os; print(os.environ.get('GREETING'))"
unset GREETING
python3 -c "import os; print(os.environ.get('GREETING'))"
```

**Windows(PowerShell)**

```text
$env:GREETING = "hello"
$env:GREETING
py -c "import os; print(os.environ.get('GREETING'))"
Remove-Item Env:GREETING
py -c "import os; print(os.environ.get('GREETING'))"
```

첫 번째 Python 줄은 `hello`를 출력합니다. Python 프로세스가 변수의 복사본을 받았기 때문입니다. 변수를 제거한 뒤 두 번째 줄은 `None`을 출력합니다. 이렇게 설정한 변수는 이 터미널 창에서만 유지됩니다(Microsoft, n.d.-a). 셸은 입력한 내용을 기록해 둘 수 있으므로 비밀번호나 키를 명령줄에 입력하지 마십시오.

`PATH`를 보고 명령이 어디에 있는지 찾으려면 다음과 같이 합니다.

**macOS와 Linux**

```text
echo "$PATH"
command -v python3
```

**Windows(PowerShell)**

```text
$env:PATH
Get-Command py
```

출력은 컴퓨터마다 다릅니다. 셸이 명령을 찾을 수 없다고 하면, 프로그램이 설치되지 않았거나 `PATH`에 없는 디렉터리에 있는 것입니다.

### 만든 것 삭제하기

> **주의:** `rm`과 `Remove-Item`은 지정한 파일을 삭제합니다. 휴지통에 남아 있으리라 기대하지 말고, 영영 사라진다고 생각하십시오. 아래 명령은 위에서 만든 복사본 `data/copy.txt`와, 그다음 빈 디렉터리 `data`만 삭제합니다. Enter를 누르기 전에 이름을 확인하십시오.

**macOS와 Linux**

```text
rm -i data/copy.txt
rmdir data
ls
```

**Windows(PowerShell)**

```text
Remove-Item -Confirm data/copy.txt
rmdir data
Get-ChildItem
```

묻는 말에는 `y`로 답합니다. 이제 `ls`나 `Get-ChildItem`에는 `fruit.txt`만 보입니다. 디렉터리를 지울 때는 `rmdir`가 안전한 선택입니다. macOS와 Linux에서는 비어 있지 않은 디렉터리를 지우지 않으며, PowerShell은 내용을 지우기 전에 묻습니다(Microsoft, n.d.-f).

`rm -r`과 `Remove-Item -Recurse`는 디렉터리와 **그 안의 모든 것**을 삭제합니다. 이 장에서는 필요하지 않습니다.

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `import`, `with`, `pathlib`, `subprocess` 등을 지금 익힐 필요는 없습니다.

Python으로도 경로, 파일, 변수를 모든 시스템에서 같은 방식으로 다룰 수 있습니다. 각 프로그램을 연습용 디렉터리에 저장하고 `python3 파일.py`(Windows에서는 `py 파일.py`)로 실행하십시오.

### 경로 나누어 보기

`PurePosixPath`와 `PureWindowsPath`는 경로의 글자만 다루며 디스크를 보지 않습니다(Python Software Foundation, n.d.-a). `paths.py`로 저장합니다.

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

**예상 출력**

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

여기서 두 경로 사이의 `/`는 나눗셈이 아니라 경로를 잇는다는 뜻입니다.

### 파일 만들고 목록 보기

이 프로그램은 임시 디렉터리를 만들므로 여러분의 파일을 건드리지 않습니다. `list_files.py`로 저장합니다.

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    project = Path(folder)  # 마지막에 지워지는 빈 디렉터리
    (project / "data").mkdir()
    (project / "notes.txt").write_text("hello\n", encoding="utf-8")
    (project / "data" / "fruit.txt").write_text("banana\napple\n", encoding="utf-8")

    found = []
    for path in project.rglob("*"):  # 디렉터리 아래의 모든 것
        found.append(path.relative_to(project).as_posix())

    for name in sorted(found):
        print(name)

    text = (project / "data" / "fruit.txt").read_text(encoding="utf-8")
    print(sorted(text.split()))
```

**예상 출력**

```text
data
data/fruit.txt
notes.txt
['apple', 'banana']
```

`with`는 들여 쓴 블록이 끝나면 임시 디렉터리와 그 안의 모든 것을 지웁니다. `rglob("*")`는 디렉터리 아래의 모든 것을 방문합니다. 문자열 안의 `\n`은 줄을 바꿉니다. 시스템이 파일을 나열하는 순서는 보장되지 않으므로 이름을 정렬합니다.

### 자식 프로세스와 그 변수

`environment.py`로 저장합니다.

```python
import os
import subprocess
import sys

os.environ.pop("GREETING", None)  # 변수가 없는 상태로 시작
print("before:", os.environ.get("GREETING", "(not set)"))

child = "import os; print('child sees:', os.environ.get('GREETING', '(not set)'))"

environment = dict(os.environ)  # 이 프로세스 변수의 복사본
environment["GREETING"] = "hello"  # 복사본만 바꿈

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

**예상 출력**

```text
before: (not set)
child sees: hello
after: (not set)
```

`os.environ`은 이 프로세스의 환경 변수를 담고 있습니다(Python Software Foundation, n.d.-b). `subprocess.run`은 다른 Python 프로세스를 시작하면서 바꾼 복사본을 줍니다(Python Software Foundation, n.d.-c). 원래 값은 그대로입니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "No such file or directory" | 생각한 곳과 다른 디렉터리에 있음 | `pwd`나 `Get-Location`을 실행한 뒤 `ls`나 `Get-ChildItem`을 실행합니다 |
| 파일의 이전 내용이 사라짐 | `>`가 덮어씀 | 덧붙일 때는 `>>`를 쓰고 이름을 먼저 확인합니다 |
| 공백 있는 경로가 이름 두 개로 읽힘 | 따옴표가 없음 | `"my notes.txt"`처럼 씁니다 |
| "command not found" | 설치되지 않았거나 `PATH`에 없음 | 철자를 확인한 뒤 `command -v`나 `Get-Command`를 씁니다 |
| 새 창에서 변수가 없음 | 한 세션에만 설정함 | 다시 설정합니다 |
| 웹에서 본 명령이 동작하지 않음 | 다른 셸용으로 쓴 것임 | 지금 쓰는 셸을 확인합니다 |

## 요약

- 셸은 작업 디렉터리를 기준으로 명령을 실행합니다.
- 절대 경로는 나무 꼭대기에서, 상대 경로는 지금 있는 곳에서 시작합니다.
- `>`, `cp`, `mv`는 이전 내용을 없앨 수 있고, `rm`과 `Remove-Item`은 파일을 삭제합니다.
- 파이프는 한 명령의 출력을 다른 명령에 넣어 줍니다.
- 환경 변수는 프로세스가 시작하는 프로그램에 복사되며, `PATH`는 프로그램을 어디에서 찾을지 알려 줍니다.

## 연습 문제

1. ★ 절대 경로와 상대 경로는 어떻게 다릅니까? `data/notes.txt`는 절대 경로입니까, 상대 경로입니까?
2. ★★ 작업 디렉터리가 `/home/you/project/data`입니다. `..`는 어느 디렉터리입니까? `../notes.txt`는 어느 파일입니까?
3. ★★ 파일 `log.txt`에 `old`라는 줄이 있습니다. `echo "new" > log.txt`를 실행한 뒤의 내용은 무엇입니까? `>>`를 썼다면 무엇입니까?
4. ★★★ 새 디렉터리 `frilai-ex`에서 다음을 하는 명령을 여러분의 시스템용으로 작성하십시오. `zebra`와 `ant` 두 줄이 있는 `animals.txt`를 만들고, 줄을 정렬해서 보여 준 다음, 확인을 받고 `animals.txt`만 삭제합니다. 어떤 파일이 사라집니까?
5. ★★★ `environment.py`에서 자식이 `os.environ`으로 `GREETING`을 바꾸면 부모에게도 보입니까? 그 까닭은 무엇입니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

절대 경로는 나무 꼭대기에서 시작해 어디에서나 뜻이 같고, 상대 경로는 작업 디렉터리에서 시작합니다. `data/notes.txt`는 상대 경로입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

`..`는 `/home/you/project`이므로 `../notes.txt`는 `/home/you/project/notes.txt`입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

`>`를 쓰면 `new`만 남습니다. `>>`를 썼다면 `old` 다음에 `new`가 있습니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

macOS와 Linux:

```text
mkdir frilai-ex
cd frilai-ex
echo "zebra" > animals.txt
echo "ant" >> animals.txt
cat animals.txt | sort
rm -i animals.txt
```

Windows(PowerShell):

```text
mkdir frilai-ex
cd frilai-ex
echo "zebra" > animals.txt
echo "ant" >> animals.txt
Get-Content animals.txt | Sort-Object
Remove-Item -Confirm animals.txt
```

정렬한 출력은 `ant`, `zebra` 순서입니다. 삭제되는 것은 `animals.txt`뿐이며, 되찾을 수 있으리라 기대해서는 안 됩니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

보이지 않습니다. 자식은 자기 복사본을 다루며, 그 복사본은 자식이 끝나면 사라집니다.

</details>

## 참고 문헌

- Free Software Foundation. (n.d.). *Bash reference manual*. https://www.gnu.org/software/bash/manual/bash.html (accessed 2026-12-22)
  - Supports: 파이프라인(3.2.3절), 출력 리디렉션과 덧붙이기(3.6.2, 3.6.3절).
- Microsoft. (n.d.-a). *about_Environment_Variables* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_environment_variables?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: 자식 프로세스의 상속, 변경이 현재 세션에만 적용된다는 점, `PATH`의 구분 문자.
- Microsoft. (n.d.-b). *about_Redirection* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: `>`는 경고 없이 덮어쓰고 `>>`는 덧붙이며, PowerShell 7은 UTF-8로 씀.
- Microsoft. (n.d.-c). *about_Character_Encoding* (PowerShell 5.1 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1 (accessed 2026-12-22)
  - Supports: Windows PowerShell 5.1에서 `>`와 `>>`는 UTF-16LE 파일을 만듦.
- Microsoft. (n.d.-d). *Copy-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/copy-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: 복사할 때 같은 이름의 파일은 덮어씀(예제).
- Microsoft. (n.d.-e). *Move-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/move-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: `-Force`가 없으면 대상이 이미 있을 때 오류가 남.
- Microsoft. (n.d.-f). *Remove-Item* (PowerShell 7.5 documentation). https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/remove-item?view=powershell-7.5 (accessed 2026-12-22)
  - Supports: `-Recurse` 없이 내용이 있는 디렉터리를 지우려 하면 확인을 요청함.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: pathlib*. https://docs.python.org/3.14/library/pathlib.html
  - Supports: 순수 경로(pure path)는 파일 시스템에 접근하지 않고 경로 글자를 다룸.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: os*. https://docs.python.org/3.14/library/os.html
  - Supports: 프로세스 환경의 매핑인 `os.environ`.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: subprocess*. https://docs.python.org/3.14/library/subprocess.html
  - Supports: `env` 인수가 새 프로세스의 환경을 정함.
- The Open Group. (2024). *The Open Group base specifications, issue 8* (IEEE Std 1003.1-2024). https://pubs.opengroup.org/onlinepubs/9799919799/
  - Supports: 절대 경로명과 상대 경로명, 작업 디렉터리(XBD 3장 3.2, 3.311, 3.421절), 환경 변수와 `PATH`(XBD 8장), 기존 파일에 대한 `cp`와 `mv`의 동작과 `-i` 옵션(XCU `cp`, `mv`).

## 관련 장

- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)
- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)
- [01-06 버전 관리](06-version-control.md)

[← 01-04 메모리와 대역폭](04-memory-and-bandwidth.md) · [01부](README.md) · [01-06 버전 관리 →](06-version-control.md)
