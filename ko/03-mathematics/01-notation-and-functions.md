# 표기법과 함수

**한국어** · [English](../../en/03-mathematics/01-notation-and-functions.md)

[← 00-01 인공지능이란 무엇인가](../00-orientation/01-what-is-ai.md) · [03부](README.md) · [03-02 벡터와 행렬 →](02-vectors-and-matrices.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 집합 표기를 읽고, 어떤 값이 그 집합에 속하는지 말하기
- 함수의 입력 집합, 출력 집합, 규칙을 말하고, 두 함수의 합성을 계산하기
- $\sum$ 기호로 쓴 합을 풀어 쓰고 반복문으로 옮기기
- 1부터 세는 수식의 첨자와 0부터 세는 Python의 첨자를 서로 바꾸기
- 간단한 로그를 계산하고, 곱과 거듭제곱의 로그 규칙을 사용하기
- 이 책의 기호를 표기법 표에서 찾아보기

## 선수 지식

- [00-01 인공지능이란 무엇인가](../00-orientation/01-what-is-ai.md)
- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)

덧셈, 뺄셈, 곱셈, 나눗셈과 $2^3 = 8$ 같은 거듭제곱을 알면 됩니다. 00-02에서 Python을 준비하고, 이 장의 코드가 쓰는 리스트, 반복문, 함수를 배웁니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

수식은 머릿속에서 실행하는 짧은 프로그램입니다. "모든 예시를 하나씩 가져와 예측에서 레이블을 빼고, 그 결과를 제곱해서 모두 더한 다음 예시의 수로 나눈다"라고 쓰는 대신 한 줄로 씁니다. 한 줄은 더 짧고, 계산 순서를 헷갈릴 여지가 없습니다.

초보자에게 어려운 것은 대개 계산이 아닙니다. 기호를 읽는 법을 모르는 것입니다. 이 장에서는 이 책의 나머지 부분에서 쓰는 기호를 하나씩 배우고, 나중에 다시 찾아볼 수 있도록 표 하나에 모읍니다.

수식은 소리 내어 읽어 보십시오. 문장으로 말할 수 있으면 이해한 것입니다.

## 핵심 용어

- 집합(set)
- 원소(element)
- 함수(function)
- 정의역(domain)
- 공역(codomain)
- 로그(logarithm)

## 개념과 정의

### 집합

**집합**은 대상을 모은 것이고, 그 안의 대상을 **원소**라고 합니다(Hammack, 2018). 순서는 상관없고 같은 것이 여러 번 나와도 한 번으로 셉니다. $\lbrace 1, 2, 3 \rbrace$과 $\lbrace 3, 1, 2, 2 \rbrace$는 같은 집합입니다.

| 쓰기 | 읽기 |
|---|---|
| $3 \in A$ | 3은 $A$의 원소이다 |
| $5 \notin A$ | 5는 $A$의 원소가 아니다 |
| $A \subseteq B$ | $A$의 모든 원소가 $B$에도 있다 |
| $\emptyset$ | 공집합. 원소가 없는 집합 |
| $\lvert A \rvert$ | 유한 집합 $A$의 원소 개수 |

자주 나오는 수의 집합에는 전용 문자가 있습니다.

- $\mathbb{N}$: 1, 2, 3, … 으로 이어지는 자연수. 이 책은 Hammack(2018)처럼 1부터 시작합니다. 0을 포함하는 책도 있습니다.
- $\mathbb{Z}$: 정수. 자연수와 그 음수, 그리고 0입니다.
- $\mathbb{R}$: 실수. $-2$, $0.5$, $\sqrt{2}$처럼 수직선 위의 모든 점입니다.

조건으로 집합을 나타낼 수도 있습니다. 쌍점(:)은 "다음을 만족하는"으로 읽습니다.

$$
B = \lbrace x^2 : x \in \lbrace -2, -1, 0, 1, 2 \rbrace \rbrace = \lbrace 0, 1, 4 \rbrace
$$

말로 하면, $B$는 다섯 수의 제곱을 모은 것이며 같은 제곱은 한 번만 적습니다.

### 함수

함수는 규칙이 하나인 기계라고 생각하면 됩니다. 같은 입력에는 항상 같은 출력이 나옵니다.

> **정의 (Definition): 함수**
> 집합 $A$에서 집합 $B$로 가는 함수 $f$는 $f : A \to B$로 쓰며, $A$의 원소 $a$마다 $B$의 원소 $f(a)$를 정확히 하나 대응시킵니다. 집합 $A$를 **정의역**, 집합 $B$를 **공역**이라고 합니다. 실제로 나오는 출력의 집합은 **치역**(range)입니다(Hammack, 2018).

예를 들어 $f : \mathbb{R} \to \mathbb{R}$, $f(x) = x^2 + 1$이라고 하겠습니다. $f(3) = 10$이고 $f(-3) = 10$입니다. 두 입력이 같은 출력을 가질 수는 있습니다. 한 입력이 두 출력을 가질 수는 없습니다. 공역은 $\mathbb{R}$이지만 치역에는 1 이상의 수만 있습니다.

함수의 입력은 둘 이상일 수도 있습니다. $g(w, x) = wx$는 수 두 개를 받아 곱을 돌려줍니다.

**합성**은 한 함수의 출력을 다른 함수의 입력으로 쓰는 것입니다. $g \circ f$로 쓰며 $(g \circ f)(x) = g(f(x))$입니다. 오른쪽에 적힌 함수를 먼저 계산합니다. $f(x) = x + 1$, $g(x) = 2x$라고 하겠습니다.

- $g(f(3)) = g(4) = 8$
- $f(g(3)) = f(6) = 7$

순서가 중요합니다. 이 책의 뒷부분에서는 작은 함수를 여러 개 합성해 큰 모델을 만듭니다.

> **참고:** Python의 함수(00-02 참고)는 이름을 붙인 단계의 묶음입니다. 화면에 출력할 수도 있고, 난수를 쓰는 경우처럼 같은 입력에 다른 결과를 낼 수도 있습니다. 수학의 함수는 그럴 수 없습니다.

## 수학적 기초

### 첨자

값이 여러 개면 $a_1, a_2, a_3, a_4$처럼 번호를 붙입니다. 아래의 작은 수가 **첨자**(index)입니다. 연산이 아니라 이름표입니다.

괄호에 넣어 위에 쓴 수도 첨자입니다. 이 책에서 $x^{(3)}$은 "3번 예시의 입력"이고, $x^3$은 $x$를 세 번 곱한 값입니다.

Python은 0부터 세므로 리스트 `a`의 첫 항목은 `a[0]`입니다(Python Software Foundation, n.d.-b). 수식의 $a_i$는 코드의 `a[i - 1]`입니다.

### 합과 곱

그리스 문자 대문자 시그마 $\sum$은 "모두 더하라"는 뜻입니다(Hammack, 2018).

$$
\sum_{i=1}^{n} a_i = a_1 + a_2 + \cdots + a_n
$$

말로 하면, $i$를 1부터 $n$까지 바꾸면서 모든 $a_i$를 더합니다. 문자 $i$는 세는 데만 씁니다. 대신 $k$라고 써도 아무것도 달라지지 않습니다.

보통의 산술에서 세 가지 규칙이 나옵니다. 여기서 $c$는 $i$에 따라 변하지 않습니다.

$$
\sum_{i=1}^{n} c a_i = c \sum_{i=1}^{n} a_i
$$

$$
\sum_{i=1}^{n} (a_i + b_i) = \sum_{i=1}^{n} a_i + \sum_{i=1}^{n} b_i
$$

$$
\sum_{i=1}^{n} c = n c
$$

말로 하면, 상수인 인수는 합 기호 앞으로 뺄 수 있고, 두 값의 합을 더하는 식은 두 개의 합으로 나눌 수 있으며, 같은 $c$를 $n$번 더하면 $c$의 $n$배입니다.

대문자 파이 $\prod$는 곱셈에 대한 같은 표기입니다.

$$
\prod_{i=1}^{n} a_i = a_1 \times a_2 \times \cdots \times a_n
$$

수 $n$개의 평균은 합을 $n$으로 나눈 값입니다.

$$
\bar{a} = \frac{1}{n} \sum_{i=1}^{n} a_i
$$

$\bar{a}$처럼 문자 위의 가로줄은 "평균"을 뜻합니다.

### 지수와 로그

거듭제곱은 "2를 세 번 곱하면 얼마인가?"에 답합니다. $2^3 = 8$입니다. **로그**는 거꾸로 묻습니다. "2를 몇 제곱해야 8이 되는가?" 답은 3입니다.

> **정의 (Definition): 로그**
> 밑 $b$가 $b > 0$, $b \neq 1$이고 수 $x$가 $x > 0$일 때, $\log_b x$는 $b^y = x$를 만족하는 수 $y$입니다.

**자연로그**는 밑이 $e \approx 2.71828$인 로그입니다. 이 책에서 밑을 쓰지 않은 $\log$는 자연로그입니다. 다른 책에서는 $\ln$으로 씁니다(NIST, 2026). Python의 `math.log(x)`도 자연로그입니다(Python Software Foundation, n.d.-a). 함수 $e^x$는 $\exp(x)$로도 씁니다.

> **단순화 (Simplification):** 여기서는 실수만 다룹니다. 음수나 복소수의 로그에는 복소해석학이 필요하며(NIST, 2026, §4.2), 이 책에서는 쓰지 않습니다.

양수 $x$, $y$와 임의의 실수 $r$에 대해 다음이 성립합니다.

$$
\log (x y) = \log x + \log y
$$

$$
\log \left( x^r \right) = r \log x
$$

말로 하면, 로그는 곱을 합으로, 거듭제곱을 곱셈으로 바꿉니다(일반적인 항등식은 NIST, 2026, §4.8). 특별한 값 두 가지는 $\log 1 = 0$과 $\log e = 1$입니다. 밑은 나눗셈으로 바꿀 수 있습니다(NIST, 2026, §4.2).

$$
\log_b x = \frac{\log x}{\log b}
$$

머신러닝(machine learning)에서 로그를 왜 이렇게 많이 씁니까? 확률을 여러 개 곱하면 아주 작은 수가 됩니다. 그 로그는 크기가 적당한 수들의 합이라서 다루기 쉽습니다. 또 $\log$는 입력이 커지면 함께 커지므로, $\log p$를 가장 크게 만드는 입력이 $p$도 가장 크게 만듭니다.

### 이 책의 표기법 표

이 표는 모든 장의 기준입니다. 많은 항목은 뒤의 장에서 설명하므로 지금 알 필요는 없습니다.

| 대상 또는 연산 | 표기 | 읽기 또는 예 |
|---|---|---|
| 스칼라(수 하나) | 기울임 소문자 | $x$, $\eta$("에타") |
| 벡터, 기본은 열벡터 | 굵은 소문자 | $\mathbf{x} \in \mathbb{R}^d$([03-02](02-vectors-and-matrices.md)) |
| 행렬 | 굵은 대문자 | $\mathbf{W}$([03-02](02-vectors-and-matrices.md)) |
| 고차 텐서 | 모양을 밝힌 굵은 대문자 | 모양이 $(n, c, h, w)$인 $\mathbf{X}$(03-04 텐서) |
| 집합 | 기울임 대문자 | $A$, $B$ |
| 자연수, 정수, 실수의 집합 | 칠판 볼드체 | $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{R}$ |
| 한 집합에서 다른 집합으로 가는 함수 | 화살표 | $f : A \to B$ |
| 합성 | 동그라미 | $g \circ f$ |
| 합, 곱 | 시그마, 파이 | $\sum_{i=1}^{n} a_i$, $\prod_{i=1}^{n} a_i$ |
| 데이터셋 | 필기체 | $\mathcal{D} = \lbrace (\mathbf{x}^{(i)}, y^{(i)}) \rbrace_{i=1}^{n}$ |
| 예시 번호 | 괄호로 묶은 위 첨자 | $\mathbf{x}^{(i)}$ |
| 성분 번호 | 아래 첨자 | $x_j$, $A_{ij}$ |
| 크기: 예시, 특성, 클래스, 시퀀스 길이 | $T$를 빼고 기울임 소문자 | $n$, $d$, $k$, $T$ |
| 매개변수, 손실, 예측 | 세타, 필기체 L, 햇 | $\theta$, $\mathcal{L}$, $\hat{y}$ |
| 전치, 원소별 곱 | 위의 T, 점이 있는 동그라미 | $\mathbf{A}^\top$, $\odot$ |
| 기댓값, 밀도, 사건의 확률 | | $\mathbb{E}[\cdot]$, $p(\cdot)$, $P(\cdot)$(03-07 확률) |
| 로그, 밑을 쓰지 않으면 자연로그 | | $\log$, $\log_2$ |

$\mathbb{E}[\cdot]$의 점은 인수가 들어갈 자리를 나타냅니다.

이 책의 데이터 표는 **예시를 먼저** 둡니다. 데이터 표의 모양은 $(n, d)$이며, 예시 $n$개가 행, 특성 $d$개가 열이라는 뜻입니다. 다른 책은 다르게 정할 수 있습니다. 예를 들어 Deisenroth et al.(2020)은 데이터 점의 수를 $N$, 차원의 수를 $D$로 씁니다. 무엇을 읽든 그 자료의 표기법 표를 확인하십시오.

데이터셋 표기에서 $\mathcal{D}$는 입력과 레이블의 쌍 $n$개를 모은 것입니다. 관례에 따라 집합의 중괄호를 쓰지만, 예시에는 번호가 있고 값이 같은 예시가 두 번 나올 수도 있습니다.

## 단계별 설명

네 수 $a_1 = 2$, $a_2 = 4$, $a_3 = 6$, $a_4 = 8$을 사용합니다.

**1. 합.**

$$
\sum_{i=1}^{4} a_i = 2 + 4 + 6 + 8 = 20
$$

**2. 평균.** $\bar{a} = 20 / 4 = 5$입니다.

**3. 안에 규칙이 있는 합.** 먼저 $i$마다 합 기호 안의 연산을 하고 나서 더합니다.

| $i$ | $a_i$ | $a_i - \bar{a}$ | $(a_i - \bar{a})^2$ |
|---|---|---|---|
| 1 | 2 | −3 | 9 |
| 2 | 4 | −1 | 1 |
| 3 | 6 | 1 | 1 |
| 4 | 8 | 3 | 9 |

따라서 $\sum_{i=1}^{4} (a_i - \bar{a})^2 = 20$입니다. [00-02](../00-orientation/02-how-machines-learn.md)의 평균 제곱 오차가 이런 합을 $n$으로 나눈 것입니다.

**4. 곱의 로그.** 곱은 $\prod_{i=1}^{4} a_i = 2 \times 4 \times 6 \times 8 = 384$입니다. 곱의 로그 규칙에 따라 다음이 성립합니다.

$$
\log 384 = \log 2 + \log 4 + \log 6 + \log 8
$$

아래 프로그램에서 양변이 같은지 확인합니다.

## 기본 원리부터 구현하기

아래 내용을 `notation.py`로 저장하고 00-02에서처럼 실행합니다. 00-02에서 설명하지 않은 것이 몇 가지 있습니다.

| 코드 | 뜻 |
|---|---|
| `import math` | Python의 표준 수학 모듈을 불러옵니다. 그러면 `math.log` 등을 쓸 수 있습니다 |
| `math.log(x)`, `math.log2(x)` | 자연로그, 밑이 2인 로그 |
| `math.isclose(u, v)` | `u`와 `v`가 아주 작은 반올림 차이를 빼고 같으면 `True` |
| `round(x, 6)` | `x`를 소수점 아래 6자리로 반올림한 값 |
| `x ** 2` | `x`의 2제곱 |
| `a[0]` | 리스트 `a`의 첫 항목. 위치는 0부터 셉니다 |
| `squared = []`, `squared.append(v)` | 빈 리스트를 만든 다음 끝에 `v`를 덧붙입니다 |

```python
import math

a = [2.0, 4.0, 6.0, 8.0]
n = len(a)


def summation(values):
    total = 0.0  # 빈 합은 0입니다
    for value in values:
        total = total + value
    return total


def product(values):
    result = 1.0  # 빈 곱은 1입니다
    for value in values:
        result = result * value
    return result


mean = summation(a) / n
squared = []
for value in a:
    squared.append((value - mean) ** 2)

print("sum", summation(a))
print("mean", mean)
print("sum of squared differences", summation(squared))
print("product", product(a))

# 수식의 a_1은 Python의 a[0]입니다
print("a_1", a[0], "a_n", a[n - 1])


def f(x):
    return x + 1


def g(x):
    return 2 * x


print("g(f(3))", g(f(3)), "f(g(3))", f(g(3)))

# 곱의 로그는 로그의 합과 같습니다
log_of_product = math.log(product(a))
logs = []
for value in a:
    logs.append(math.log(value))
print("log of product", round(log_of_product, 6))
print("sum of logs", round(summation(logs), 6))
print("close", math.isclose(log_of_product, summation(logs)))
print("log base 2 of 8", math.log2(8.0))
```

**예상 출력**

```text
sum 20.0
mean 5.0
sum of squared differences 20.0
product 384.0
a_1 2.0 a_n 8.0
g(f(3)) 8 f(g(3)) 7
log of product 5.950643
sum of logs 5.950643
close True
log base 2 of 8 3.0
```

컴퓨터는 대부분의 실수를 근삿값으로 저장하므로, 같은 값을 두 가지 방법으로 계산하면 마지막 자리가 다를 수 있습니다. 그래서 프로그램은 로그를 반올림해 출력하고, `==` 대신 `math.isclose`로 비교합니다.

Python에는 `sum`과 `math.prod`가 이미 있습니다. 여기서 반복문을 직접 쓴 것은 $\sum$과 $\prod$가 하는 일을 보여 주기 위해서입니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 합의 항이 하나 모자라거나 하나 많음 | 시작과 끝을 잘못 읽음 | $\sum_{i=1}^{n}$은 $i = 1$과 $i = n$을 모두 포함하며 항이 $n$개입니다 |
| `IndexError: list index out of range` | 수식의 첨자 $n$을 Python에 그대로 씀 | $a_i$에는 `a[i - 1]`을 씁니다 |
| $x^{(2)}$를 $x$의 제곱으로 계산함 | 예시 번호를 거듭제곱으로 읽음 | 위 첨자의 괄호는 "예시 번호"라는 뜻입니다 |
| $\sum_{i} (a_i)^2$과 $\left( \sum_{i} a_i \right)^2$의 답이 다름 | 서로 다른 식임 | 괄호가 말하는 대로 제곱을 먼저 하거나 합을 먼저 합니다 |
| $\log (x + y)$를 $\log x + \log y$로 나눔 | 곱의 규칙을 합에 적용함 | 이 규칙은 $\log (x y)$에만 성립합니다 |
| `math.log`에서 `ValueError` 발생 | 입력이 0 또는 음수 | 로그의 입력은 양수여야 합니다 |

## 요약

- 집합은 원소를 모은 것입니다. $\in$은 "의 원소이다"라는 뜻입니다.
- 함수는 정의역의 입력마다 출력을 정확히 하나 줍니다. $g \circ f$에서는 $f$를 먼저 계산합니다.
- $\sum$은 첨자를 따라 더하고 $\prod$는 곱합니다. 여기의 수식은 1부터, Python은 0부터 셉니다.
- 로그는 지수를 묻습니다. 곱을 합으로 바꿉니다. 여기서 $\log$는 자연로그입니다.
- 표기법 표는 책 전체의 기호 뜻을 정하며, 데이터 표는 예시가 먼저인 $(n, d)$ 모양입니다.

## 연습 문제

1. ★ $A = \lbrace 1, 2, 3, 4, 5 \rbrace$일 때 $\lbrace x \in A : x^2 > 5 \rbrace$의 원소를 모두 쓰십시오. 원소는 몇 개입니까?
2. ★ 다음 규칙을 생각해 봅니다. 양수 $x$마다 $y^2 = x$를 만족하는 수 $y$를 대응시킵니다. 이 규칙은 양수의 집합에서 $\mathbb{R}$로 가는 함수입니까? 그 이유는 무엇입니까?
3. ★★ $f(x) = x - 2$, $g(x) = x^2$일 때 $g(f(5))$와 $f(g(5))$를 계산하십시오.
4. ★★ $\sum_{i=1}^{4} (2i + 1)$을 항을 모두 써서 계산하십시오. 그런 다음 합의 규칙으로 확인하십시오.
5. ★★ 컴퓨터를 쓰지 말고 $\log_2 32$, $\log_{10} 0.01$, $\log (e^5)$를 구하십시오.
6. ★★★ 양수 $p_i$에 대해 $\log \prod_{i=1}^{n} p_i = \sum_{i=1}^{n} \log p_i$임을 로그의 규칙으로 보이십시오. 그런 다음 `notation.py`에서 0.1을 천 개 사용해 양변을 계산하십시오. 어떤 일이 일어나며, 합의 형태가 왜 유용합니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

제곱은 1, 4, 9, 16, 25입니다. 5보다 큰 것은 3, 4, 5에서 나오므로 집합은 $\lbrace 3, 4, 5 \rbrace$이고 원소는 3개입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

함수가 아닙니다. $x = 4$일 때 $y = 2$와 $y = -2$가 모두 규칙을 만족하므로 한 입력에 출력이 두 개가 됩니다. $y > 0$이라는 조건을 붙이면 함수(제곱근)가 됩니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

$g(f(5)) = g(3) = 9$이고 $f(g(5)) = f(25) = 23$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

항은 3, 5, 7, 9이고 합은 24입니다. 규칙을 쓰면 $2 \sum_{i=1}^{4} i + \sum_{i=1}^{4} 1 = 2 \times 10 + 4 = 24$입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

$2^5 = 32$이므로 $\log_2 32 = 5$입니다. $10^{-2} = 0.01$이므로 $\log_{10} 0.01 = -2$입니다. $\log (e^5) = 5 \log e = 5$입니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

인수가 둘이면 곱의 규칙에 따라 $\log (p_1 p_2) = \log p_1 + \log p_2$입니다. 인수를 하나씩 늘리며 이 규칙을 되풀이해 적용하면 $n$개의 인수가 모두 나뉩니다.

`notation.py`의 끝에 다음 줄을 추가합니다. `[0.1] * 1000`은 0.1이 천 번 들어 있는 리스트를 만듭니다.

<!-- ci: continues -->
```python
p = [0.1] * 1000
print(product(p))
logs = []
for value in p:
    logs.append(math.log(value))
print(round(summation(logs), 3))
```

**예상 출력**

```text
0.0
-2302.585
```

실제 곱은 $10^{-1000}$입니다. 양수이지만 Python의 보통 부동소수점 수로 나타내기에는 너무 작아서 0이 되며, `math.log(0.0)`은 오류를 냅니다. 로그의 합은 보통 크기의 수로 남습니다. 이 문제는 03-10 수치 안정성 장에서 다룹니다.

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 다른 책은 크기에 다른 문자를 씁니다. 예: 데이터 점 $N$개, 차원 $D$(Table of Symbols, 무료 PDF, 2024-01-15 초안).
- Hammack, R. (2018). *Book of proof* (3rd ed., edition 3.4). Richard Hammack. ISBN 978-0-9894721-2-8. https://richardhammack.github.io/BookOfProof/Main.pdf
  - Supports: 집합, 원소, 조건제시법, 1부터 시작하는 자연수(Sec. 1.1), 시그마 표기(Sec. 1.8), 함수, 정의역, 공역, 치역(Sec. 12.1, Definitions 12.1·12.2).
- NIST. (2026). *Digital library of mathematical functions* (Release 1.2.9, Secs. 4.2 and 4.8). National Institute of Standards and Technology. https://dlmf.nist.gov/4.2 · https://dlmf.nist.gov/4.8
  - Supports: 자연로그와 그 표기, 일반 밑의 로그와 밑 변환(Sec. 4.2), 곱과 거듭제곱의 항등식(Sec. 4.8).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: math*. https://docs.python.org/3.14/library/math.html
  - Supports: 인수가 하나인 `math.log`는 자연로그를 돌려줍니다.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: 시퀀스의 항목은 0부터 셉니다(Common Sequence Operations).

## 관련 장

- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)
- [03-02 벡터와 행렬](02-vectors-and-matrices.md)
- [03-07 확률](07-probability.md)
- [03-10 수치 안정성](10-numerical-stability.md)

[← 00-01 인공지능이란 무엇인가](../00-orientation/01-what-is-ai.md) · [03부](README.md) · [03-02 벡터와 행렬 →](02-vectors-and-matrices.md)
