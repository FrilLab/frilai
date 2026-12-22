# 모듈과 실행 환경

**한국어** · [English](../../en/02-programming/03-modules-and-environments.md)

[← 02-02 파이썬 자료 구조](02-python-data-structures.md) · [02부](README.md) · [02-04 알고리즘과 복잡도 →](04-algorithms-and-complexity.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- `import`로 표준 라이브러리의 코드 사용하기
- 직접 만든 함수를 모듈에 담고 다른 파일에서 가져다 쓰기
- `if __name__ == "__main__":`이 하는 일 설명하기
- 사용하는 운영 체제에서 가상 환경을 만들고, 활성화하고, 빠져나오고, 지우기
- 요구 사항 파일의 버전 고정을 읽고, 버전 고정과 해시를 쓰는 이유 말하기

## 선수 지식

- [02-02 파이썬 자료 구조](02-python-data-structures.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 과정에서 설정한 Python을 사용합니다. `mkdir frilai-02-03`과 `cd frilai-02-03`을 차례로 입력해 폴더를 만들고, 각 파일을 그 안에 저장하십시오.

## 동기와 직관

지금까지는 프로그램 하나가 파일 하나였고, 모든 일을 스스로 했습니다. 실제 프로젝트는 다른 사람이 쓴 코드를 사용하고, 자기 코드도 여러 파일에 나눕니다. 또 다음 달에도, 다른 컴퓨터에서도 동작해야 합니다.

작은 것에서 큰 것 순서로 세 가지 개념이 이 문제를 풉니다.

| 개념 | 답하는 질문 | 비유 |
|---|---|---|
| 모듈 | 다시 쓰고 싶은 코드는 어디에 있는가? | 이름표를 붙인 공구 상자 |
| 가상 환경 | *이* 프로젝트에는 어떤 설치된 패키지가 보이는가? | 프로젝트마다 따로 쓰는 작업대 |
| 버전 고정 | 패키지의 정확히 어느 판을 썼는가? | 부품 번호 |

## 핵심 용어

- 모듈(module)
- 패키지(package)
- 가상 환경(virtual environment, venv)
- 버전 고정(version pinning)
- 체크섬(checksum), 해시(hash)

## 개념과 정의

### 모듈

> **정의 (Definition): 모듈**
> 모듈(module)은 Python의 정의와 문을 담은 파일입니다. 모듈의 이름은 파일 이름에서 `.py`를 뺀 것입니다(Python Software Foundation, n.d.-a).

**표준 라이브러리**(standard library)는 Python과 함께 제공되는 모듈의 모음입니다. `import` 문을 쓰면 모듈에 있는 이름을 내 파일에서 사용할 수 있습니다. 아래 내용을 `imports.py`로 저장합니다.

```python
import math  # 모듈 전체
import statistics as st  # 같은 방식이지만 더 짧은 이름으로
from random import Random  # 모듈에서 이름 하나만

print(math.sqrt(16))
print(math.floor(2.7), math.ceil(2.2))
print(st.mean([2, 4, 9]))

first = Random(7)  # 7은 시드입니다
second = Random(7)
print(first.randint(1, 100) == second.randint(1, 100))
```

**예상 출력**

```text
4.0
2 3
5
True
```

마지막 줄은 머신러닝에서 필요하게 될 습관을 보여 줍니다. 같은 **시드**(seed)를 준 난수 생성기 두 개는 같은 Python 버전에서 같은 수를 만듭니다.

`import math`를 한 다음 `math.sqrt`처럼 쓰는 방식을 권합니다. 읽는 사람이 `sqrt`가 어디에서 왔는지 알 수 있습니다. `from math import *`는 눈에 보이지 않는 이름들을 끌어오므로 피하십시오(Python Software Foundation, n.d.-a).

### 내가 만든 모듈

직접 만든 `.py` 파일은 모두 모듈입니다. 아래 내용을 `geometry.py`로 저장합니다.

```python
def rectangle_area(width, height):
    return width * height


def square_area(side):
    return rectangle_area(side, side)


if __name__ == "__main__":
    print(square_area(3))  # 직접 실행했을 때만 하는 간단한 확인
```

**예상 출력**

```text
9
```

이제 아래 내용을 **같은 폴더**에 `use_geometry.py`로 저장합니다.

<!-- ci: skip: imports geometry.py, which the reader saves from the previous block, and each block runs alone without saved files -->
```python
import geometry

print(geometry.rectangle_area(2, 5))
print(geometry.__name__)
print(__name__)
```

**예상 출력**

```text
10
geometry
__main__
```

`python3 geometry.py`를 실행하면 수가 출력되지만, 가져오기(import)만 할 때는 아무것도 출력되지 않습니다. Python은 직접 실행한 파일에서는 `__name__` 변수를 `"__main__"`으로, 가져온 파일에서는 그 모듈의 이름으로 정합니다(Python Software Foundation, n.d.-a; n.d.-b). 그래서 이 `if`를 쓰면 시험 코드나 시작 코드가 가져오기만 할 때는 실행되지 않습니다.

가져오기를 하면 `__pycache__`라는 폴더도 생깁니다. 다음 가져오기를 빠르게 하려고 컴파일한 사본을 담아 두는 곳이며, 지워도 됩니다(Python Software Foundation, n.d.-a).

### Python이 찾는 위치

`import spam`을 만나면 Python은 먼저 인터프리터에 내장된 모듈을 확인합니다. 그다음 `sys.path`에 있는 폴더들을 차례로 찾습니다. 그 첫 번째는 실행한 스크립트가 있는 폴더이며, 표준 라이브러리보다 앞섭니다(Python Software Foundation, n.d.-a; n.d.-c).

이 때문에 흔히 당황스러운 일이 생깁니다. 내 파일 이름을 `random.py`로 지으면, 그 폴더에서 `import random`은 표준 모듈이 아니라 **내 파일**을 찾습니다. 사용하는 모듈과 같은 이름을 파일에 붙이지 마십시오.

### 패키지

**패키지**(package)라는 말은 두 가지 뜻으로 쓰이며, 둘 다 일상적으로 사용합니다.

> **정의 (Definition): 패키지**
> 1. *가져오기 패키지(import package)* 는 `email.message`처럼 점으로 연결한 이름 아래 다른 모듈들을 묶는 모듈입니다(Python Software Foundation, n.d.-a).
> 2. *배포 패키지(distribution package)* 는 Python 패키지, 모듈, 그 밖의 파일을 담은 압축 파일로, 내려받아 설치합니다(Python Packaging Authority, n.d.-b). 보통 Python 패키지 색인(Python Package Index, PyPI)에서 받으며, 이를 설치하는 도구가 **pip**입니다(Python Software Foundation, n.d.-e).

### 가상 환경

프로젝트 A에는 어떤 패키지의 옛 버전이, 프로젝트 B에는 새 버전이 필요하다고 해 보겠습니다. Python 설치 하나에는 한 번에 둘 중 하나만 둘 수 있습니다.

> **정의 (Definition): 가상 환경**
> 가상 환경(virtual environment)은 자신만의 설치 패키지를 담는 폴더입니다. 이미 설치된 Python을 바탕으로 만들며, 기본적으로 그 설치의 패키지와 분리됩니다(Python Software Foundation, n.d.-d).

가상 환경에는 내 코드를 넣지 않습니다. 언제든 지우고 다시 만들 수 있는 일회용입니다. 옮기거나 복사하지 말고, 버전 관리 시스템에도 올리지 마십시오(Python Software Foundation, n.d.-d).

```mermaid
flowchart TD
  P["Python 설치 하나"] --> A["프로젝트 A: 자기 패키지를 담은 .venv"]
  P --> B["프로젝트 B: 자기 패키지를 담은 .venv"]
```

**그림 설명:** Python 설치 하나를 바탕으로 프로젝트 A와 프로젝트 B의 가상 환경이 따로 만들어지며, 각각 자기 패키지를 가집니다.

### 버전 고정과 해시

**요구 사항 파일**(requirements file)은 프로젝트에 필요한 패키지를 한 줄에 하나씩 적은 파일입니다. 정확한 버전을 적는 것을 **버전 고정**(version pinning)이라고 합니다.

```text
numpy==2.5.5
```

`==`를 쓰면 이 파일로 설치하는 모든 사람이 같은 버전을 받습니다. `numpy>=2.0,<3.0` 같은 줄은 범위 안의 어떤 버전이든 허용하므로, 두 사람이 서로 다른 버전을 받을 수 있습니다.

버전 번호는 어떤 배포판인지를 가리킬 뿐, 받은 파일이 올바른 파일이라는 증거는 아닙니다. 그 확인을 해 주는 것이 **체크섬**(checksum), 곧 **해시**(hash)입니다. 파일의 바이트로부터 계산한 짧은 지문이며, 여기서는 SHA-256(Secure Hash Algorithm, 256-bit) 방식을 씁니다. pip은 내려받은 파일이 적어 둔 해시와 일치해야만 설치하도록 할 수 있습니다(The pip developers, n.d.). 02-05장에서 실제 패키지로 해 봅니다.

## 단계별 설명

이 장의 폴더에 가상 환경을 만듭니다. 이름은 보통 `.venv`로 합니다(Python Software Foundation, n.d.-e). 아래 명령은 아무것도 내려받지 않습니다.

**1. 만들기.**

| 운영 체제 | 명령 |
|---|---|
| macOS와 Linux | `python3 -m venv .venv` |
| Windows(PowerShell) | `py -3 -m venv .venv` |

`-m venv`는 Python에게 `venv` 모듈을 실행하라고 하는 것입니다. Debian과 Ubuntu에서는 먼저 `sudo apt install python3-venv`가 필요할 수 있습니다. 기본 버전이 아닌 Python을 쓴다면 `python3.14-venv`처럼 버전에 맞는 패키지가 필요할 수 있습니다.

**2. 활성화하기.**

| 운영 체제와 셸 | 명령 |
|---|---|
| macOS와 Linux, bash 또는 zsh | `source .venv/bin/activate` |
| Windows, PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows, 명령 프롬프트 | `.venv\Scripts\activate.bat` |

활성화하면 보통 입력 줄 앞에 `(.venv)`가 붙습니다. 활성화한 환경 안에서는 어느 운영 체제에서나 `python` 명령이 그 환경의 Python을, `python -m pip`이 그 환경의 pip을 뜻합니다.

PowerShell이 스크립트 실행을 거부하면, `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`로 현재 사용자에게 로컬 스크립트를 허용할 수 있습니다(Python Software Foundation, n.d.-d). 이것은 보안 설정을 바꾸는 일입니다. 바꾸고 싶지 않다면 활성화를 건너뛰고, 이 책에서 `python`이라고 쓴 곳에 `.venv\Scripts\python.exe`를 입력하면 됩니다.

**3. 지금 어디인지 확인하기.** 아래 내용을 `check_env.py`로 저장하고 환경을 활성화한 상태에서 `python check_env.py`를 실행하십시오.

<!-- ci: skip: the result depends on whether a virtual environment is active -->
```python
import sys

print(sys.prefix != sys.base_prefix)  # 가상 환경 안이면 True
```

**예상 출력**

```text
True
```

`sys.prefix`는 Python이 지금 사용하는 폴더이고, `sys.base_prefix`는 바탕이 된 설치 위치입니다. 가상 환경 안에서만 둘이 다릅니다(Python Software Foundation, n.d.-f).

**4. 빠져나오기**는 `deactivate`입니다. 환경을 없애려면 `.venv` 폴더를 지우면 됩니다.

설치된 것을 보려면 환경을 활성화한 상태에서 `python -m pip list`를 실행합니다. 현재 버전을 파일에 적으려면 `python -m pip freeze`를 쓰고, 그런 파일로 설치하려면 `python -m pip install -r requirements.txt`를 씁니다(Python Software Foundation, n.d.-e). 마지막 명령은 인터넷에서 내려받습니다. 먼저 파일을 읽고, 믿을 수 있는 것만 설치하십시오.

## 기본 원리부터 구현하기

버전 비교는 도구가 해 주지만, 한 번 직접 해 보면 글자 비교로는 왜 부족한지 알 수 있습니다. 아래 내용을 `versions.py`로 저장합니다.

```python
def version_tuple(text):
    return tuple(int(part) for part in text.split("."))


def parse_pin(line):
    name, version = line.split("==")
    return name.strip(), version.strip()


print("3.9" > "3.14")  # 문자열은 글자를 하나씩 비교합니다
print(version_tuple("3.9") > version_tuple("3.14"))  # 숫자를 부분별로 비교합니다

pins = ["alpha==1.4.0", "beta==2.0.1"]  # 지어낸 패키지
installed = {"alpha": "1.4.0", "beta": "2.1.0"}

for line in pins:
    name, wanted = parse_pin(line)
    found = installed.get(name)
    status = "ok" if found == wanted else "different"
    print(name, wanted, found, status)
```

**예상 출력**

```text
True
False
alpha 1.4.0 1.4.0 ok
beta 2.0.1 2.1.0 different
```

> **단순화 (Simplification):** 실제 버전 번호에는 `2.0.0rc1`처럼 글자가 들어갈 수 있고, `3.0`과 `3.0.0`은 같은 배포판입니다. 이 프로그램은 둘 다 처리하지 못합니다. 전체 규칙은 버전 지정자 명세에 있으며(Python Packaging Authority, n.d.-c), pip은 이 규칙을 적용합니다.

운영 체제마다 다르게 쓰는 파일 경로에도 같은 주의가 필요합니다. `pathlib` 모듈은 알맞은 구분 기호를 대신 써 줍니다(Python Software Foundation, n.d.-g). 아래 내용을 `paths.py`로 저장합니다.

```python
from pathlib import PurePosixPath, PureWindowsPath

print(PurePosixPath("data") / "train" / "words.txt")  # macOS, Linux
print(PureWindowsPath("data") / "train" / "words.txt")  # Windows
```

**예상 출력**

```text
data/train/words.txt
data\train\words.txt
```

직접 만드는 프로그램에서는 실행하는 컴퓨터의 방식을 골라 주는 `Path`를 사용하십시오. 여기서는 어느 컴퓨터에서나 두 방식을 모두 보여 주려고 `Pure`가 붙은 두 클래스를 썼습니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 내 모듈에서 `ModuleNotFoundError` | 파일이 다른 폴더에 있거나 이름의 철자가 틀림 | 두 파일을 한 폴더에 두고, `.py` 없이 가져오기 |
| 설치한 패키지에서 `ModuleNotFoundError` | 다른 Python에 설치함 | 환경을 활성화한 다음 `python -m pip` 사용 |
| 표준 모듈에 "has no attribute" 오류 | 내 파일 이름이 모듈 이름과 같음 | 내 파일 이름 바꾸기 |
| 가져오기만 하려 했는데 코드가 실행됨 | 코드가 `__name__` 검사 아래에 있지 않음 | `if __name__ == "__main__":` 아래로 옮기기 |
| pip의 `externally-managed-environment` 오류 | 운영 체제가 관리하는 Python임 | 가상 환경 사용(Python Packaging Authority, n.d.-a) |
| 폴더를 옮긴 뒤 환경이 동작하지 않음 | 가상 환경은 옮길 수 없음 | 지우고 다시 만들기 |

## 요약

- 모듈은 `.py` 파일이며, `import`로 그 안의 이름을 사용합니다.
- `if __name__ == "__main__":` 아래의 코드는 그 파일을 직접 실행할 때만 실행됩니다.
- Python은 표준 라이브러리보다 스크립트의 폴더를 먼저 찾으므로 파일 이름을 신중히 정합니다.
- 가상 환경은 프로젝트마다 별도의 패키지를 갖게 하며, 지우고 다시 만들 수 있습니다.
- `==`를 쓴 요구 사항 파일은 버전을 기록하고, 해시는 내려받은 것이 기대한 파일인지 확인합니다.

## 연습 문제

1. ★ 직접 실행한 파일에서 `__name__`의 값은 무엇입니까? 그 파일이 가져온 모듈에서는 무엇입니까?
2. ★ 가상 환경에서 빠져나오는 명령은 무엇이며, 환경을 완전히 없애려면 어떻게 합니까?
3. ★★ `to_fahrenheit(celsius)`(9를 곱하고 5로 나눈 뒤 32를 더함)를 담은 모듈 `temperature.py`를 작성하십시오. 직접 실행할 때만 100에 대한 결과 `212.0`이 출력되어야 합니다.
4. ★★ 어떤 프로젝트의 파일에 `alpha>=1.0`이라고 적혀 있습니다. 두 사람이 한 달 간격으로 설치하면 결과가 다를 수 있습니까? 대신 무엇을 적겠습니까?
5. ★★★ `"3.0"`과 `"3.0.0"`이 같다고 비교되도록 `version_tuple`을 고치십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

직접 실행한 파일에서는 `"__main__"`이고, 가져온 모듈에서는 `"geometry"`처럼 그 모듈의 이름입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

`deactivate`로 빠져나옵니다. `.venv` 폴더를 지우면 환경이 없어집니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
def to_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


if __name__ == "__main__":
    print(to_fahrenheit(100))
```

**예상 출력**

```text
212.0
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

그렇습니다. 두 설치 사이에 새 배포판이 나왔을 수 있습니다. `alpha==1.4.0`처럼 정확한 버전을 고정하고, 파일을 확인할 해시를 덧붙입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

비교하기 전에 끝에 있는 0을 없앱니다.

```python
def version_tuple(text):
    parts = [int(part) for part in text.split(".")]
    while parts and parts[-1] == 0:
        parts.pop()
    return tuple(parts)


print(version_tuple("3.0") == version_tuple("3.0.0"))
print(version_tuple("3.10") > version_tuple("3.9"))
```

**예상 출력**

```text
True
True
```

</details>

## 참고 문헌

- Python Packaging Authority. (n.d.-a). *Externally managed environments* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/specifications/externally-managed-environments/ (archived: https://web.archive.org/web/20261210073500/https://packaging.python.org/en/latest/specifications/externally-managed-environments/)
  - Supports: 배포자가 설치를 외부 관리 상태로 표시할 수 있고, 그러면 pip 같은 설치 도구가 설치를 거부하며, 가상 환경 사용을 권한다는 점.
- Python Packaging Authority. (n.d.-b). *Glossary* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/glossary/ (archived: https://web.archive.org/web/20261215220823/https://packaging.python.org/en/latest/glossary/)
  - Supports: 배포 패키지, 가져오기 패키지, Python 패키지 색인의 뜻("Distribution Package", "Import Package", "Python Package Index (PyPI)" 항목).
- Python Packaging Authority. (n.d.-c). *Version specifiers* (Python Packaging User Guide). Retrieved December 22, 2026, from https://packaging.python.org/en/latest/specifications/version-specifiers/ (archived: https://web.archive.org/web/20261221135540/https://packaging.python.org/en/latest/specifications/version-specifiers/)
  - Supports: 사전 배포를 포함한 버전 번호의 형식과, 비교할 때 0을 채우는 규칙("Public version identifiers" 절과 "Final releases" 절).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Modules*. https://docs.python.org/3.14/tutorial/modules.html
  - Supports: 모듈의 정의(6장), `from ... import *`(6.1절), `__name__`과 모듈을 스크립트로 실행하기(6.1.1절), 검색 경로와 이름 가림(6.1.2절), `__pycache__`(6.1.3절), 패키지(6.4절).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: `__main__` — top-level code environment*. https://docs.python.org/3.14/library/__main__.html
  - Supports: `__name__ == "__main__"`의 의미("Idiomatic usage" 절).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: The initialization of the sys.path module search path*. https://docs.python.org/3.14/library/sys_path_init.html
  - Supports: `sys.path`의 첫 항목이 스크립트의 폴더라는 점(문서 도입부).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: venv — creation of virtual environments*. https://docs.python.org/3.14/library/venv.html
  - Supports: 분리, 일회용, 옮기거나 버전 관리에 올리지 않는다는 점(문서 도입부), 활성화 명령과 PowerShell 실행 정책("How venvs work" 절).
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Virtual environments and packages*. https://docs.python.org/3.14/tutorial/venv.html
  - Supports: `.venv`, 만들기와 활성화(12.2절), pip, Python 패키지 색인, `pip list`, `pip freeze`, `pip install -r`(12.3절).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: sys — system-specific parameters and functions*. https://docs.python.org/3.14/library/sys.html
  - Supports: 가상 환경에서의 `sys.prefix`와 `sys.base_prefix`("sys.base_prefix" 항목).
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: pathlib — object-oriented filesystem paths*. https://docs.python.org/3.14/library/pathlib.html
  - Supports: POSIX 방식과 Windows 방식의 경로 클래스, 현재 운영 체제용 `Path`(문서 도입부와 "Pure paths" 절).
- The pip developers. (n.d.). *Secure installs* (pip documentation, version 26.3.1 when retrieved on December 22, 2026). https://pip.pypa.io/en/stable/topics/secure-installs/ (archived: https://web.archive.org/web/20261220112356/https://pip.pypa.io/en/stable/topics/secure-installs/)
  - Supports: 해시 확인 방식("Hash-checking Mode" 절).

## 관련 장

- [02-02 파이썬 자료 구조](02-python-data-structures.md)
- [02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md)
- [02-05 NumPy 배열](05-numpy-arrays.md)
- [02-06 디버깅과 테스트](06-debugging-and-testing.md)

[← 02-02 파이썬 자료 구조](02-python-data-structures.md) · [02부](README.md) · [02-04 알고리즘과 복잡도 →](04-algorithms-and-complexity.md)
