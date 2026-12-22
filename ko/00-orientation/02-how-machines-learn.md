# 기계는 어떻게 학습하는가

**한국어** · [English](../../en/00-orientation/02-how-machines-learn.md)

[← 00-01](01-what-is-ai.md) · [목차](README.md) · [00-03 →](03-first-learning-algorithm.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- Python 인터프리터(interpreter)를 설치하고, 터미널(terminal)을 열어, 스크립트(script)를 실행하기
- 짧은 반복문(loop)과 함수(function)를 읽고 쓰기
- 예시(example), 레이블(label), 예측(prediction), 손실(loss)을 설명하고, 평균 제곱 오차(mean squared error, MSE)를 손으로 계산하기
- 학습 MSE를 기준으로 상수 예측기(constant predictor) 고르기
- 미리 정해 둔 기준 모델(baseline)과 같은 평가용 데이터(held-out data)에서 비교하고, 예시 두 개가 왜 약한 근거인지 설명하기

## 선수 지식

- 00-01 인공지능이란 무엇인가

프로그래밍 경험은 필요하지 않습니다. 필요한 수학은 덧셈, 뺄셈, 곱셈, 나눗셈뿐입니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분, 설치 시간은 별도. macOS arm64에서 프로그램마다 실행 시간 0.05초 미만, 최대 상주 메모리(resident set size, RSS) 약 14 MB(Verification Record 참고). Linux와 Windows에서는 아직 측정하지 않음 | Python 인터프리터만. 패키지와 데이터는 없음 |

### 준비: 터미널을 열고 Python 확인하기

**Python 인터프리터**는 Python 코드를 읽고 실행하는 프로그램입니다. 컴퓨터에 이미 설치되어 있을 수 있으므로, 설치하기 전에 먼저 확인합니다.

**터미널**은 명령을 입력하고 Enter 키를 누르면 답을 보여 주는 창입니다.

- Windows: 시작 메뉴를 열고 **PowerShell**을 검색합니다.
- macOS: **터미널(Terminal)** 앱을 엽니다(응용 프로그램의 유틸리티 폴더).
- Linux: **터미널(Terminal)** 프로그램을 엽니다(데스크톱 환경마다 이름이 다릅니다).

사용 중인 시스템의 버전 확인 명령을 입력하고 Enter 키를 누릅니다.

| Windows | macOS와 Linux |
|---|---|
| `py --version` | `python3 --version` |

`Python`이라는 단어와 버전 번호가 표시됩니다. 번호가 3.10 이상이면 설치를 건너뛰고 "첫 스크립트 실행"으로 갑니다. 터미널이 명령을 찾지 못하거나 번호가 3.10보다 낮으면 Python을 설치합니다. 이 책의 뒷부분에서는 Python 3.12–3.14에서 지원하는 라이브러리를 추가로 사용하므로, 아래 절차에서는 3.14를 설치합니다.

### 준비: Python 설치 (필요한 경우만)

> [!WARNING]
> Python을 설치하면 소프트웨어를 내려받습니다. 여기의 크기는 python.org 릴리스 페이지처럼 1 MB(메가바이트)를 1,048,576바이트로 셉니다. 2026-12-22에 확인한 Python 3.14.11 기준으로 macOS 설치 파일은 71.7 MB, Windows 64비트 설치 파일은 31.8 MB입니다. Windows의 다른 방법은 Python 설치 관리자(Python install manager, 74.2 MB)를 내려받은 다음 64비트 런타임(31.8 MB)을 내려받습니다. Linux에서는 크기가 배포판에 따라 다릅니다. 설치 후 차지하는 공간은 이보다 크며 측정하지 않았습니다. Python은 [Python Software Foundation(PSF) License Version 2](https://docs.python.org/3.14/license.html)로 배포됩니다(Python Software Foundation, n.d.-c). [python.org](https://www.python.org/downloads/), Python 문서가 안내하는 Microsoft Store 항목, 또는 사용 중인 Linux 배포판에서만 내려받습니다.

| 운영체제 | 할 일 |
|---|---|
| Windows, 설치 관리자 | [python.org/downloads](https://www.python.org/downloads/)나 Microsoft Store에서 **Python install manager**를 설치합니다. 그런 다음 다른 `py` 명령보다 먼저 `py install 3.14`를 입력합니다. 설치된 런타임이 없으면 다른 `py` 명령이 최신 Python을 대신 내려받을 수 있습니다(Python Software Foundation, n.d.-a). Windows는 이런 형식(MSIX)의 패키지에 서명을 요구하며, Store는 배포하는 패키지에 서명합니다(Microsoft, n.d.). `py install 3.14`는 그 시점의 최신 3.14 릴리스를 설치합니다 |
| Windows, 버전 고정 | 설치 관리자 대신 [Python 3.14.11 릴리스 페이지](https://www.python.org/downloads/release/python-31411/)에서 **Windows installer (64-bit)** 를 내려받습니다. 실행하기 전에 `Get-FileHash <내려받은 파일> -Algorithm SHA256`을 실행하고, 결과를 그 페이지의 SHA-256(Secure Hash Algorithm, 256비트) 체크섬과 비교합니다. 설치 화면에서는 `py` 실행기(launcher)도 함께 설치하는 **Install Now**를 선택합니다. 문서는 이 설치 파일을 지원 중단 예정(deprecated)으로 표시합니다(Python Software Foundation, n.d.-a) |
| macOS | [Python 3.14.11 릴리스 페이지](https://www.python.org/downloads/release/python-31411/)에서 **macOS installer**(`.pkg` 파일)를 내려받습니다. `shasum -a 256 <내려받은 파일>`을 실행해 결과를 그 페이지의 체크섬과 비교한 다음, 파일을 두 번 클릭하고 안내를 따릅니다(Python Software Foundation, n.d.-a; n.d.-c) |
| Linux | 대부분의 배포판에는 Python이 이미 들어 있습니다. 없거나 3.10보다 낮으면 배포판의 패키지 관리자로 더 새로운 패키지를 설치합니다(Python Software Foundation, n.d.-a). 패키지 관리자는 보통 서명을 확인합니다. Debian과 Ubuntu의 APT(Advanced Package Tool)는 서명된 패키지 색인과 패키지의 체크섬을 확인합니다(Debian Project, n.d.) |

설치한 다음에는 터미널을 닫았다가 다시 열고 버전 확인을 반복합니다. 여러 버전이 설치되어 있으면 Windows에서는 `py -V:3.14 --version`, 다른 시스템에서는 `python3.14 --version`으로 3.14를 이름으로 지정합니다(Python Software Foundation, n.d.-a).

### 준비: 첫 스크립트 실행

먼저 이 장에서 쓸 폴더를 만들고 그 폴더로 이동합니다. 두 명령을 한 줄씩 입력합니다. 세 시스템에서 모두 같습니다.

1. `mkdir frilai-00-02`: 폴더를 만듭니다.
2. `cd frilai-00-02`: 터미널의 위치를 그 폴더로 옮깁니다("change directory").

**스크립트**는 코드를 담은 텍스트 파일입니다. 워드 프로세서가 아니라 일반 텍스트 편집기를 사용합니다. Python에 함께 들어 있는 편집기인 IDLE(Integrated Development and Learning Environment, 통합 개발·학습 환경)을 써도 됩니다(Python Software Foundation, n.d.-d). `hello.py`라는 파일을 만들어 아래 두 줄을 입력하고, `frilai-00-02` 폴더에 UTF-8(Unicode Transformation Format, 8비트. 문자를 저장하는 표준 방식이며 Python 소스 파일의 기본 인코딩입니다(Python Software Foundation, n.d.-b)) 일반 텍스트로 저장합니다. 파일 이름이 `.py.txt`로 끝나지 않는지 확인합니다.

```python
# "#"로 시작하는 줄은 주석입니다. Python은 주석을 무시합니다.
print("hello from a script")
```

**예상 출력**

```text
hello from a script
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 hello.py` (or `python3 hello.py` where `python3` is 3.10+; Windows: `py hello.py`)
> - **Observed**: `hello from a script` · wall time `0.03s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.6 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

실행하려면 터미널에 사용 중인 시스템의 명령을 입력합니다.

| Windows | macOS와 Linux |
|---|---|
| `py hello.py` | `python3 hello.py` |

`print`는 괄호 안의 내용을 터미널에 출력합니다. 이 장의 다른 파일도 각자의 파일 이름으로 같은 방법으로 실행합니다. 파일을 고쳤다면 저장한 다음 다시 실행합니다.

### 준비: 반복문

**반복문**은 항목마다 같은 단계를 되풀이합니다. 아래 내용을 `loop.py`로 저장합니다.

```python
numbers = [3.0, 5.0, 10.0]  # 리스트: 여러 값을 순서대로 담습니다
total = 0.0  # 변수: 값에 붙인 이름

for number in numbers:
    total = total + number  # 들여 쓴 줄이 반복문에 속합니다
    print("added", number, "total is now", total)

print("sum", total)  # 들여 쓰지 않은 줄: 반복이 끝난 뒤 한 번 실행합니다
```

**예상 출력**

```text
added 3.0 total is now 3.0
added 5.0 total is now 8.0
added 10.0 total is now 18.0
sum 18.0
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 loop.py` (or `python3 loop.py` where `python3` is 3.10+; Windows: `py loop.py`)
> - **Observed**: 4 lines matching Expected output above · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.7 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

`for` 문은 항목을 순서대로 하나씩 처리합니다(Python Software Foundation, n.d.-b). `for number in numbers:`는 "리스트의 값을 하나씩 `number`라고 부르고, 들여 쓴 줄을 실행하라"는 뜻입니다. 들여쓰기(공백 네 칸)는 코드의 일부입니다. Python은 들여쓰기를 보고 어느 줄을 반복할지 정합니다.

### 준비: 함수

**함수**는 이름을 붙인 단계의 묶음입니다. 입력을 주면 결과를 돌려줍니다. 아래 내용을 `function.py`로 저장합니다.

```python
def average(numbers):  # "def"로 average라는 함수를 정의합니다
    total = 0.0
    for number in numbers:
        total = total + number
    return total / len(numbers)  # len은 항목의 개수를 알려 줍니다


print(average([3.0, 5.0, 10.0]))  # 함수 호출
print(average([2.0, 4.0]))
```

**예상 출력**

```text
6.0
3.0
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 function.py` (or `python3 function.py` where `python3` is 3.10+; Windows: `py function.py`)
> - **Observed**: `6.0` / `3.0` · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.7 MB`)
> - **Acceptable variation**: exact output; wall time and memory vary by platform

함수를 정의하는 것만으로는 실행되지 않습니다. 이름 뒤의 괄호에 입력을 적어 **호출**할 때마다 실행됩니다(Python Software Foundation, n.d.-b).

## 동기와 직관

상자가 하나 있다고 생각해 봅니다. 숫자를 넣으면 다른 숫자가 나옵니다. 상자 안의 규칙은 모르지만, 넣은 값과 나온 값의 쌍을 몇 개 적어 두었습니다. 이제 다음 입력에 대한 출력을 맞히고 싶습니다.

머신러닝(machine learning, ML)에서는 규칙을 손으로 직접 쓰지 않습니다. 가능한 규칙의 모음을 정하고, 가지고 있는 쌍에서 각 규칙이 얼마나 틀리는지 잰 다음, 가장 덜 틀리는 규칙을 남깁니다. 이 장에서 "학습"은 데이터를 보고 이렇게 고르는 일을 말합니다.

여기서는 가장 단순한 규칙 모음을 씁니다. 입력을 무시하고 항상 같은 숫자를 답하는 규칙입니다. 대부분의 문제에는 너무 단순해서 쓸모가 없지만, 학습과 평가의 모든 단계를 숨김없이 보여 줍니다.

## 핵심 용어

- 예시(example)
- 레이블(label)
- 예측(prediction)
- 모델(model)
- 상수 예측기(constant predictor)
- 학습 데이터(training data)
- 평가용 데이터(held-out data)
- 손실 함수(loss function)
- 평균 제곱 오차(mean squared error, MSE)
- 기준 모델(baseline)
- 일반화(generalization)
- 인터프리터(interpreter), 터미널(terminal), 스크립트(script), 반복문(loop), 함수(function)

## 개념과 정의

> **정의 (Definition): 예시와 레이블**
> 예시는 관측 하나입니다. 입력 $x$와 그 입력에서 관측한 출력 $y$로 이루어집니다. 출력 $y$를 레이블이라고 합니다. 통계학 책에서는 흔히 반응(response)이라고 부릅니다.

> **정의 (Definition): 모델과 예측**
> 모델은 입력을 받아 출력을 내는 규칙입니다. 그 출력이 예측이며 $\hat{y}$("와이 햇")로 씁니다. 예측은 레이블과 다를 수 있습니다.

> **정의 (Definition): 상수 예측기**
> 상수 예측기는 모든 입력에 같은 예측 $c$를 냅니다: $\hat{y} = c$.

> **정의 (Definition): 학습 데이터와 평가용 데이터**
> 학습 데이터는 모델을 고르는 데 쓰는 예시입니다. 평가용 데이터는 따로 떼어 둔 예시로, 모델을 고를 때는 쓰지 않고 평가할 때만 씁니다(James et al., 2023).

> **정의 (Definition): 손실 함수**
> 손실 함수는 예측과 레이블의 차이를 숫자 하나로 바꿉니다. 그 손실을 기준으로, 숫자가 작을수록 해당 예시에 더 잘 맞습니다.

> **정의 (Definition): 기준 모델**
> 기준 모델은 다른 결과를 견주어 보는 단순한 방법이며, 항상 상수를 답하는 예측기가 흔히 쓰입니다(scikit-learn developers, n.d.). 이 책에서는 평가용 결과를 보기 전에 먼저 정해 둡니다.

> **정의 (Definition): 일반화**
> 일반화는 모델을 고를 때 쓰지 않은, 같은 출처의 새 예시에서 모델이 얼마나 잘하는지를 말합니다(James et al., 2023).

> **단순화 (Simplification):** 여기서 "학습"은 숫자 세 개를 하나씩 시험해 보고 하나를 고르는 일입니다. 실제 모델에는 보통 조절할 수 있는 숫자가 아주 많아서 하나씩 시험할 수 없습니다. 00-03장에서는 다른 방법으로 숫자 두 개를 조금씩 조절합니다.

### 이 장의 데이터

이 데이터는 학습용으로 지어낸 것입니다. 현실의 어떤 것도 나타내지 않습니다. 00-03장은 똑같은 예시, 똑같은 평가용 입력, 똑같은 기준 모델을 사용합니다.

| 구분 | 예시 | 입력 $x$ | 레이블 $y$ |
|---|---|---|---|
| 학습 | 1 | 1.0 | 0.0 |
| 학습 | 2 | 3.0 | 2.0 |
| 평가용 | 1 | 1.5 | 0.0 |
| 평가용 | 2 | 2.5 | 0.0 |

어떤 결과도 계산하기 전에 규칙을 정해 둡니다.

- **후보:** $c$는 0.0, 1.0, 2.0 중 하나입니다.
- **선택:** 학습 MSE가 가장 낮은 후보를 고릅니다.
- **기준 모델:** 항상 0.0을 예측합니다. "아무것도 예측하지 않는" 추측입니다.
- **평가:** 고른 상수와 기준 모델을 같은 평가용 예시 두 개에서 채점합니다.

상수 예측기는 $x$를 사용하지 않습니다. 입력을 적어 둔 것은, 입력을 사용하는 다음 모델도 같은 예시에서 채점할 수 있게 하기 위해서입니다.

## 수학적 기초

예시에 $1$부터 $n$까지 번호를 붙입니다. $i$번째 예시의 레이블은 $`y^{(i)}`$, 그 예시에 대한 예측은 $`\hat{y}^{(i)}`$입니다. 괄호 안의 숫자는 거듭제곱이 아니라 번호입니다.

예측 하나의 **오차(error)**는 $`\hat{y}^{(i)} - y^{(i)}`$입니다. 평균 제곱 오차는 각 오차를 제곱한 다음 평균을 냅니다(James et al., 2023).

```math
\mathrm{MSE} = \frac{1}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right)^2
```

말로 풀면, 모든 예시에서 예측에서 레이블을 빼고 그 값을 자기 자신과 곱한 뒤, 모두 더해 예시의 개수로 나눕니다. 기호 $\sum$은 "모두 더한다"는 뜻입니다.

제곱에는 두 가지 효과가 있습니다. 오차 $-1$과 오차 $+1$이 모두 $1$이 되므로 서로 상쇄되지 않습니다. 또 큰 오차는 작은 오차보다 훨씬 크게 반영됩니다. 오차 $2$는 $4$가 됩니다.

상수 예측기에서는 모든 예시에서 $`\hat{y}^{(i)} = c`$입니다.

## 단계별 설명

**1. 후보별 학습 MSE.** 학습 레이블은 0과 2입니다.

| $c$ | 오차 | 오차의 제곱 | 학습 MSE |
|---|---|---|---|
| 0 | 0, −2 | 0, 4 | (0 + 4) / 2 = 2 |
| 1 | 1, −1 | 1, 1 | (1 + 1) / 2 = 1 |
| 2 | 2, 0 | 4, 0 | (4 + 0) / 2 = 2 |

**2. 선택.** 가장 낮은 학습 MSE는 1이므로 고른 상수는 $c = 1$입니다. 학습 데이터만 사용했습니다.

**3. 평가용 데이터에서 비교.** 평가용 레이블은 0과 0입니다.

| 예측기 | 오차 | 평가용 MSE |
|---|---|---|
| 고른 상수, 1 | 1, 1 | (1 + 1) / 2 = 1 |
| 기준 모델, 0 | 0, 0 | (0 + 0) / 2 = 0 |

**4. 결론.** 평가용 예시에서는 기준 모델이 학습으로 고른 상수보다 낫습니다. 학습 MSE가 낮다고 처음 보는 예시의 MSE가 낮다는 보장은 없습니다(James et al., 2023). 이 결과를 그대로 보고합니다. 0으로 바꾼 뒤 그것을 학습한 모델이라고 부르지 않습니다. 그렇게 하면 평가용 데이터로 모델을 고른 것이 되어, 더는 따로 떼어 둔 데이터가 아니게 됩니다.

0은 후보 중 하나였고, 학습에서는 탈락했습니다. 두 데이터의 레이블이 다를 뿐입니다. 학습 레이블의 평균은 1이고, 평가용 레이블의 평균은 0입니다.

**평가용 예시 두 개가 약한 근거인 이유.** 두 번째 평가용 레이블이 0이 아니라 2였다고 해 봅니다. 그러면 고른 상수의 오차는 1과 −1(MSE 1)이고, 기준 모델의 오차는 0과 −2(MSE 2)입니다. 레이블 하나가 바뀌자 더 좋아 보이는 예측기가 뒤바뀝니다. 예시가 이렇게 적으면 새 예시에서 어느 쪽이 더 잘할지 말할 수 없습니다. 실제 평가에서는 모델을 사용할 환경에 맞게 모은 훨씬 많은 평가용 예시를 씁니다.

주의할 점이 하나 더 있습니다. 00-03장에서는 이 평가용 예시 두 개를 다시 사용합니다. 학습 목적으로 여러 방법을 그 위에서 비교하는 것은 괜찮습니다. 하지만 평가용 결과가 좋아질 때까지 방법을 고치기 시작하면, 그 예시는 모델을 고르는 과정의 일부가 됩니다.

## 기본 원리부터 구현하기

아래 내용을 `constant_predictor.py`로 저장합니다. 위의 계산을 한 다음 두 가지를 따로 확인합니다. 학습 데이터만 사용하는 선택과, 평가용 데이터에서의 비교입니다.

```python
# 데이터: (입력 x, 레이블 y) 쌍의 리스트
train_examples = [(1.0, 0.0), (3.0, 2.0)]
heldout_examples = [(1.5, 0.0), (2.5, 0.0)]  # 고를 때는 쓰지 않습니다

# 어떤 결과도 보기 전에 정합니다
candidates = [0.0, 1.0, 2.0]
baseline = 0.0


def mean_squared_error(constant, examples):
    total = 0.0
    for x, y in examples:
        error = constant - y  # 상수 예측기는 x를 무시합니다
        total = total + error * error
    return total / len(examples)


# 선택: 학습 데이터만 사용합니다
training_losses = []
best = None  # None은 "아직 고른 것이 없음"을 뜻합니다
best_loss = None
for candidate in candidates:
    loss = mean_squared_error(candidate, train_examples)
    training_losses.append(loss)  # 리스트 끝에 추가합니다
    print("candidate", candidate, "training MSE", loss)
    if best is None or loss < best_loss:
        best = candidate
        best_loss = loss
print("selected constant", best)

# 확인 1: 학습 MSE에 따른 선택
assert training_losses == [2.0, 1.0, 2.0]
assert best == 1.0
print("check 1 passed: selection by training MSE")

# 평가용 비교: 두 쪽 모두 같은 예시를 씁니다
selected_loss = mean_squared_error(best, heldout_examples)
baseline_loss = mean_squared_error(baseline, heldout_examples)
print("held-out MSE of selected constant", selected_loss)
print("held-out MSE of baseline", baseline_loss)

# 확인 2: 기준 모델과의 평가용 비교
assert selected_loss == 1.0
assert baseline_loss == 0.0
print("check 2 passed: held-out comparison with the baseline")
```

**예상 출력**

```text
candidate 0.0 training MSE 2.0
candidate 1.0 training MSE 1.0
candidate 2.0 training MSE 2.0
selected constant 1.0
check 1 passed: selection by training MSE
held-out MSE of selected constant 1.0
held-out MSE of baseline 0.0
check 2 passed: held-out comparison with the baseline
```

> **Verification Record** · `status: verified` · `2026-12-22`
> - **Env**: Python `3.14.5`, stdlib only · **OS**: `macOS 27.2.1 (arm64)`
> - **Hardware**: `Apple M2 (8 cores, 8 GB RAM), CPU only`
> - **Seed and determinism**: `Seed: none (deterministic)`
> - **Command**: `python3.14 constant_predictor.py` (or `python3 constant_predictor.py` where `python3` is 3.10+; Windows: `py constant_predictor.py`)
> - **Observed**: 8 lines matching Expected output above; both `assert` checks passed · wall time `0.01s` · peak RSS `13.9 MB` (also identical stdout on Python `3.15.0`, `0.01s`, `12.9 MB`)
> - **Acceptable variation**: exact output (all values are exact in IEEE 754 binary64); wall time and memory vary by platform

| 코드 | 뜻 |
|---|---|
| `(1.0, 0.0)` | 예시 하나: 입력 1.0, 레이블 0.0 |
| `for x, y in examples:` | 예시를 하나씩 꺼내 두 부분을 `x`, `y`라고 부름 |
| `constant - y` | 오차 $\hat{y} - y$ |
| `total / len(examples)` | $n$으로 나누어 MSE를 구함 |
| `if best is None or loss < best_loss:` | 첫 번째 후보이거나, 이번 손실이 지금까지 가장 좋은 값보다 낮을 때 들여 쓴 줄을 실행. 값이 같으면 앞의 후보를 유지 |
| `assert ...` | 뒤의 문장이 거짓이면 오류를 내고 멈춤. 참이면 아무것도 출력하지 않음 |

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 터미널이 `python3`나 `py`를 찾을 수 없다고 함 | Python이 설치되지 않았거나, 설치 중에 터미널이 열려 있었음 | Python을 설치한 뒤 터미널을 닫고 다시 엶. Windows에서는 `py`를 사용 |
| 파일이 없다는 메시지가 나옴 | 터미널이 다른 폴더에 있거나, 파일이 `.py.txt`로 저장됨 | `cd`로 파일이 있는 폴더로 이동하고 파일 이름을 확인 |
| `IndentationError` | 반복문이나 함수 안의 들여쓰기가 일정하지 않음 | 한 단계마다 공백 네 칸을 사용 |
| 평가용 MSE를 보고 상수를 고름 | 선택과 평가를 섞음 | `train_examples`만으로 고름 |
| "학습한 모델이니 기준 모델보다 나을 것"이라고 생각함 | 학습 손실이 낮다고 평가용 손실이 낮다는 보장은 없음 | 어느 쪽이 더 좋든 두 값을 모두 보고 |
| 데이터를 바꾼 뒤 `AssertionError` 발생 | 확인 코드는 원래 데이터를 전제로 함 | 실험하는 동안 `assert` 줄과 "passed"를 출력하는 `print` 두 줄을 삭제 |

## 요약

- 예시는 입력과 레이블의 쌍입니다. 모델은 입력을 예측으로 바꿉니다.
- MSE는 오차를 제곱한 값의 평균입니다.
- 여기서 학습은 학습 MSE가 가장 낮은 후보를 고르는 일입니다. 1이 선택됩니다.
- 기준 모델(항상 0)은 결과를 보기 전에 정했고, 둘 다 같은 평가용 예시에서 채점했습니다.
- 평가용 예시에서는 기준 모델이 더 좋았습니다(MSE 0 대 1). 학습 손실이 낮다고 평가용 손실이 낮다는 보장은 없습니다.
- 평가용 예시 두 개는 아주 약한 근거입니다. 레이블 하나가 바뀌면 결과가 뒤집힐 수 있습니다.

## 연습 문제

1. ★ 예시, 레이블, 손실이 무엇인지 자신의 말로 설명하십시오. 상수는 어느 데이터로 고릅니까?
2. ★★ `function.py`에서 `average([1.0, 2.0, 6.0])`은 무엇을 돌려줍니까? 손으로 먼저 계산한 다음, 그 값을 출력하는 줄을 추가해 실행하십시오.
3. ★★ $c = 0.5$와 $c = 1.5$의 학습 MSE를 손으로 계산하십시오. 두 값을 후보에 추가하면 선택이 달라집니까?
4. ★★ 평가용 레이블이 0과 2라고 가정합니다. 두 평가용 MSE를 계산하십시오. 어떤 결론을 내릴 수 있습니까?
5. ★★★ 오차의 제곱을 절대 오차(오차에서 음수 부호를 뗀 값. Python에서는 `abs(error)`)로 바꾸십시오. 세 후보의 학습 손실을 손으로 계산하십시오. 프로그램은 어느 후보를 고르며, 그 이유는 무엇입니까?

## 풀이

<details>
<summary>풀이 1</summary>

예시는 관측한 입력 하나와 그 출력의 묶음입니다. 레이블은 그 출력입니다. 손실은 예측이 레이블에서 얼마나 먼지를 나타내는 숫자 하나입니다. 상수는 학습 데이터로 고르며, 평가용 데이터로는 고르지 않습니다.

</details>

<details>
<summary>풀이 2</summary>

(1 + 2 + 6) / 3 = 3이므로 3.0을 돌려줍니다. 추가할 줄은 들여쓰기 없이 `print(average([1.0, 2.0, 6.0]))`입니다.

</details>

<details>
<summary>풀이 3</summary>

0.5의 오차는 0.5와 −1.5이므로 MSE는 (0.25 + 2.25) / 2 = 1.25입니다. 1.5의 오차는 1.5와 −0.5이므로 MSE는 역시 1.25입니다. 둘 다 1보다 크므로 고른 상수는 그대로 1입니다.

</details>

<details>
<summary>풀이 4</summary>

고른 상수 1의 오차는 1과 −1이므로 MSE는 1입니다. 기준 모델 0의 오차는 0과 −2이므로 MSE는 2입니다. 이 두 예시에서는 고른 상수가 더 낫습니다. 본문의 레이블과 비교하면 레이블 하나만 바뀌었는데 순위가 뒤집혔으므로, 어느 결과도 강한 근거가 아닙니다.

</details>

<details>
<summary>풀이 5</summary>

절대 오차는 후보 0이 0과 2, 후보 1이 1과 1, 후보 2가 2와 0입니다. 세 평균은 모두 1입니다. 손실이 같으면 `loss < best_loss`가 거짓이라 첫 번째 후보를 유지하므로 프로그램은 0.0을 고릅니다. 손실 함수는 "가장 좋다"는 말의 정의에 들어갑니다. 손실 함수를 바꾸면 학습 결과가 달라질 수 있습니다.

직접 해 보려면 `total = total + error * error`를 `total = total + abs(error)`로 바꾸고, `assert` 줄과 "passed"를 출력하는 `print` 두 줄을 삭제합니다.

</details>

## 참고 문헌

- Debian Project. (n.d.). *apt-secure(8)*, Debian trixie manual pages. https://manpages.debian.org/trixie/apt/apt-secure.8.en.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261209023116/https://manpages.debian.org/trixie/apt/apt-secure.8.en.html)
  - Supports: APT가 서명된 저장소 색인과 패키지 체크섬을 확인한다는 점(패키지 단위 서명은 검토하지 않음).
  - Verified: 2026-12-22, drafting AI agent, against the trixie page. Independent check pending.
- James, G., Witten, D., Hastie, T., Tibshirani, R., and Taylor, J. (2023). *An introduction to statistical learning with applications in Python*. Springer. https://doi.org/10.1007/978-3-031-38747-0 · https://www.statlearning.com/
  - Supports: 평균 제곱 오차, 학습 MSE와 처음 보는 데이터에 대한 테스트 MSE, 그리고 학습 MSE가 가장 낮다고 테스트 MSE가 가장 낮다는 보장은 없다는 점(2.2.1절, 식 2.5와 2.6. 저자 무료 PDF, 초판 1쇄, 2023-07-05).
  - Verified: 2026-12-22, drafting AI agent, against the authors' PDF; Crossref showed no update notice for the DOI. A separate agent review (Sentinel) the same day retrieved it and checked the locators.
- Microsoft. (n.d.). *Sign an MSIX package*, Microsoft Learn. https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview · [archived copy](https://web.archive.org/web/20261219074939/https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview)
  - Supports: Windows가 MSIX 패키지에 서명을 요구하고, Microsoft Store 배포에서는 제출 시 Store가 서명한다는 점(도입부와 Signing options).
  - Verified: 2026-12-22, drafting AI agent, against the live page, accessed that day. Independent check pending.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Python setup and usage*. https://docs.python.org/3.14/using/unix.html · https://docs.python.org/3.14/using/windows.html · https://docs.python.org/3.14/using/mac.html
  - Supports: Linux 배포판의 Python(Unix, 2.1.1절), Python install manager와 `py` 명령(Windows, 4.1.1절, 4.1.2절, 4.1.5절, 4.11절), macOS 설치 파일과 스크립트 실행(macOS, 5.1.1절과 5.1.2절).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) the same day checked the sections cited in the first draft; Secs. 4.1.5 and 4.11 were added afterwards and await that check.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python tutorial*. https://docs.python.org/3.14/tutorial/controlflow.html · https://docs.python.org/3.14/tutorial/interpreter.html
  - Supports: `for` 문(4.2절), 함수 정의(4.8절), 소스 파일의 기본 인코딩이 UTF-8이라는 점(2.2.1절).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) the same day retrieved it and checked the locators.
- Python Software Foundation. (n.d.-c). *Python 3.14.11 release page*. https://www.python.org/downloads/release/python-31411/ · [archived copy](https://web.archive.org/web/20261220005027/https://www.python.org/downloads/release/python-31411/) · https://docs.python.org/3.14/license.html
  - Supports: macOS 설치 파일과 Windows 64비트 설치 파일의 크기와 게시된 SHA-256 체크섬(Files 표), PSF License Version 2(License 페이지). 설치 관리자와 런타임의 크기는 서버가 알려 준 [`python-manager-26.5.msix`](https://www.python.org/ftp/python/pymanager/python-manager-26.5.msix)와 [`python-3.14.11-amd64.zip`](https://www.python.org/ftp/python/3.14.11/python-3.14.11-amd64.zip)의 길이입니다.
  - Verified: 2026-12-22, drafting AI agent, against the live page and the servers' response headers; the archived copy was not compared. A separate agent review (Sentinel) the same day reported the release page's installer sizes and checksums.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: IDLE, Python editor and shell*. https://docs.python.org/3.14/library/idle.html
  - Supports: IDLE이 Python의 Integrated Development and Learning Environment라는 점(도입부).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14 page. Independent check pending.
- scikit-learn developers. (n.d.). *`sklearn.dummy.DummyRegressor`, scikit-learn 1.8 documentation*. https://scikit-learn.org/1.8/modules/generated/sklearn.dummy.DummyRegressor.html
  - Supports: 상수를 포함한 단순한 규칙으로 예측하는 모델을 다른 회귀 모델과 비교하는 기준 모델로 쓴다는 점(클래스 설명과 `strategy` 매개변수).
  - Verified: 2026-12-22, drafting AI agent, against the 1.8 page. A separate agent review (Sentinel) the same day retrieved it and checked the locators.

## 관련 장

- 00-01 인공지능이란 무엇인가
- 00-03 첫 번째 학습 알고리즘
- 05-02 선형 회귀(00-03에서 소개하는 갱신 규칙의 전체 유도)

[← 00-01](01-what-is-ai.md) · [목차](README.md) · [00-03 →](03-first-learning-algorithm.md)
