# 수치 안정성

**한국어** · [English](../../en/03-mathematics/10-numerical-stability.md)

← 03-09 정보 이론 · [03부](README.md) · [03-11 최적화 →](11-optimization.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 오버플로, 언더플로, 반올림 오차를 구별하고 각 경우에 Python이 어떻게 동작하는지 말하기
- 크거나 아주 작은 음수 입력에도 문제없이 log-sum-exp와 소프트맥스 계산하기
- 문제의 나쁜 조건과 불안정한 계산 방법 구별하기
- 유한 차분의 간격을 고르고 그 절충 관계 설명하기
- 기울기 공식을 수치적으로 확인하기

## 선수 지식

- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)

코드는 [02-01](../02-programming/01-python-basics.md)과 [02-02](../02-programming/02-python-data-structures.md)의 Python을 사용합니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 35분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다.

## 시작하기 전에

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 절차를 따릅니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

종이에서 옳은 수식이 컴퓨터에서는 틀린 답을 낼 수 있습니다. Python의 `float`는 크기와 자릿수에 한계가 있습니다([01-02](../01-computing/02-number-representation.md)). 모델이 두 클래스에 점수 1000과 1001을 주었다고 해 봅니다. 각 클래스의 확률은 쉽게 구할 수 있지만, 정의를 그대로 계산하면 $e^{1000}$이 필요하고, 이 값은 `float`에 담기지 않습니다.

해결책은 대개 더 강력한 하드웨어가 아닙니다. 보통은 값은 같지만 모양이 다른 수식입니다. 이 장에서는 앞으로 거듭 만나게 될 두세 가지 변형을 보여 줍니다.

편지의 무게를 재려고 편지를 실은 트럭과 싣지 않은 트럭의 무게를 각각 다는 것을 떠올려 봅니다. 계산은 옳지만 저울은 그 차이를 알아보지 못합니다.

## 핵심 용어

- 언더플로(underflow)
- 소프트맥스(softmax)
- log-sum-exp
- 조건수(condition number)
- 수치 안정성(numerical stability)
- 절단 오차(truncation error)
- 반올림 오차(rounding error)

## 개념과 정의

### 수를 잃는 세 가지 방식

> **정의 (Definition): 오버플로, 언더플로, 반올림 오차**
> **오버플로**(overflow)는 결과의 크기가 수 형식에 담기에 너무 큰 경우입니다. **언더플로**(underflow)는 0이 아닌 결과가 0에 너무 가까워, 형식이 0을 저장하거나 아주 적은 자릿수만 남기는 경우입니다. **반올림 오차**(rounding error)는 정확한 결과와, 형식이 저장할 수 있는 가장 가까운 수의 차이입니다(Goodfellow et al., 2016, Sec. 4.1).

64비트 `float`에서 가장 큰 유한한 값은 약 $1.8 \times 10^{308}$이고, 반올림 한 번은 값을 상대적으로 최대 약 $1.1 \times 10^{-16}$만큼 바꿉니다(Blanchard et al., 2021, Table 1.1). 지수 함수는 이 한계에 일찍 닿습니다. $e^x$는 $x$가 약 710보다 크면 오버플로가 나고, $x$가 약 −745보다 작으면 언더플로로 0이 됩니다. 32비트 형식의 상한은 약 89, 16비트 형식은 약 11에 불과합니다(Blanchard et al., 2021, Table 1.2).

Python이 모든 경우를 똑같이 다루지는 않습니다. `math.exp(1000)`은 `OverflowError`를 냅니다(Python Software Foundation, n.d.). 곱셈 `1e308 * 10`은 알림 없이 `inf`가 되고, `math.exp(-1000)`은 알림 없이 `0.0`이 됩니다. 알림 없는 `inf`나 `0.0`이 더 위험합니다. 프로그램이 계속 실행되기 때문입니다.

### 소프트맥스와 log-sum-exp

> **정의 (Definition): 소프트맥스와 log-sum-exp**
> 점수 $k$개로 이루어진 벡터 $\mathbf{x}$에 대해, **소프트맥스**(softmax)는 합이 1인 양수 $k$개를 만들고, **log-sum-exp**는 지수 함숫값의 합에 로그를 취한 값입니다(Blanchard et al., 2021, Sec. 1).

$$
\mathrm{softmax}(\mathbf{x})_i = \frac{e^{x_i}}{\sum_{j=1}^{k} e^{x_j}}
\qquad
\mathrm{lse}(\mathbf{x}) = \log \sum_{j=1}^{k} e^{x_j}
$$

말로 하면, 소프트맥스는 각 점수를 $e$의 지수로 올리고 전체 합으로 나눕니다. 그래서 점수가 클수록 몫이 큽니다. log-sum-exp는 그 합의 로그입니다. 점수 자체는 흔히 **로짓**(logit)이라고 부릅니다.

### 조건과 안정성

결과가 부정확해지는 원인은 두 가지로 나뉩니다.

> **정의 (Definition): 조건수**
> 문제의 **조건수**(condition number)는 입력의 작은 상대 변화에 비해 출력의 상대 변화가 몇 배까지 커질 수 있는지를 말합니다. 조건수가 큰 문제를 **나쁜 조건**(ill-conditioned)의 문제라고 합니다(Blanchard et al., 2021, Sec. 2; Goodfellow et al., 2016, Sec. 4.2).

$f(x) \ne 0$인 일변수 함수에서는 도함수로 조건수를 구합니다.

$$
\kappa(x) = \left\lvert \frac{x f'(x)}{f(x)} \right\rvert
$$

말로 하면, 입력의 상대 오차가 약 $\kappa$배가 됩니다. 1에 가까운 수에서 1을 빼는 것은 나쁜 조건입니다. $f(x) = x - 1$은 $x = 1.001$에서 $\kappa$가 약 1001입니다.

조건은 **문제**의 성질입니다. **수치 안정성**(numerical stability)은 **방법**의 성질입니다. 안정한 방법은 조건 때문에 어쩔 수 없는 정도보다 오차를 훨씬 크게 키우지 않습니다. 안정한 방법으로도 나쁜 조건의 문제를 고칠 수는 없고, 불안정한 방법은 좋은 조건의 문제도 망칠 수 있습니다.

## 수학적 기초

### 이동(shift)

가장 큰 점수를 $m$이라고 합니다. $e^{x_i} = e^{m} e^{x_i - m}$이므로 인수 $e^m$을 합 밖으로 뺄 수 있습니다.

$$
\log \sum_{j=1}^{k} e^{x_j} = m + \log \sum_{j=1}^{k} e^{x_j - m}
$$

말로 하면, 가장 큰 점수를 빼고 계산한 뒤 다시 더합니다. 소프트맥스에서는 인수 $e^m$이 분자와 분모에 모두 나타나 약분됩니다.

$$
\mathrm{softmax}(\mathbf{x})_i = \frac{e^{x_i - m}}{\sum_{j=1}^{k} e^{x_j - m}}
$$

이동한 뒤에는 모든 지수가 0 이하이므로 어떤 지수 함수도 오버플로가 나지 않습니다. 적어도 한 항은 $e^0 = 1$이므로 합은 1 이상이고 나눗셈이 안전합니다. 언더플로가 나는 항은 그 1에 비해 아주 작습니다(Goodfellow et al., 2016, Sec. 4.1; Blanchard et al., 2021, Sec. 4).

### 소프트맥스의 로그

손실에는 흔히 $\log \mathrm{softmax}(\mathbf{x})_i$가 필요합니다. 소프트맥스를 먼저 계산하면 0이 나올 수 있고, 0의 로그는 없습니다. 대신 차이를 사용합니다.

$$
\log \mathrm{softmax}(\mathbf{x})_i = x_i - \mathrm{lse}(\mathbf{x})
$$

말로 하면, 몫의 로그는 점수에서 합의 로그를 뺀 것입니다. log-sum-exp의 기울기는 소프트맥스입니다(Blanchard et al., 2021, Sec. 1). 아래에서 이 관계를 확인합니다.

### 유한 차분의 간격

유한 차분의 오차는 두 부분으로 이루어집니다(Baydin et al., 2018, Sec. 2.1).

- **절단 오차**(truncation error). $h$가 0이 아니어서 생깁니다. $h$를 줄이면 함께 줄어듭니다. 전진 차분에서는 $h$에, 중앙 차분에서는 $h^2$에 비례합니다.
- **반올림 오차**. $f(x + h)$와 $f(x - h)$를 약 16자리로 저장해서 생깁니다. 가까운 두 수를 빼면 옳은 자릿수가 조금만 남고, 작은 $h$로 나누면 틀린 부분이 커집니다. $h$가 작아질수록 커집니다.

> **가정 (Assumption):** $x$, $f$와 그 도함수들의 크기가 모두 1 정도이고, $u \approx 10^{-16}$이 반올림의 상대 단위라고 합니다. 그러면 오차는 전진 차분에서 대략 $h + u / h$, 중앙 차분에서 대략 $h^2 + u / h$입니다.

두 부분은 전진 차분에서 $h \approx \sqrt{u} \approx 10^{-8}$, 중앙 차분에서 $h \approx u^{1/3} \approx 5 \times 10^{-6}$ 근처에서 균형을 이룹니다. 이는 자릿수 수준의 어림이며 정확한 최적값이 아닙니다. $x$나 $f$의 크기가 1과 많이 다르면 여러 $h$를 시험합니다.

> **단순화 (Simplification):** 이 차수를 테일러 전개에서 유도하지 않습니다. 테일러 근사는 03-06 다변수 미적분에서 다룹니다.

## 단계별 설명

$(1000, 1001)$의 소프트맥스와 log-sum-exp를 손으로 계산합니다.

**1. 가장 큰 점수.** $m = 1001$입니다.

**2. 이동.** 점수가 $(-1, 0)$이 됩니다.

**3. 지수 함수.** $e^{-1} \approx 0.3679$이고 $e^{0} = 1$입니다. 합은 약 1.3679입니다.

**4. 소프트맥스.** $0.3679 / 1.3679 \approx 0.2689$, $1 / 1.3679 \approx 0.7311$입니다.

**5. log-sum-exp.** $1001 + \log 1.3679 \approx 1001 + 0.3133 = 1001.3133$입니다.

소프트맥스에는 두 점수의 차이만 영향을 주었습니다. $(1, 2)$와 $(-1000, -999)$에서도 같은 몫이 나옵니다.

## 기본 원리부터 구현하기

아래 세 블록을 순서대로 `stability.py` 한 파일에 저장합니다. 첫 블록은 직접 계산한 수식과 이동한 수식을 비교합니다.

```python
import math


def naive_softmax(values):
    exps = [math.exp(v) for v in values]
    total = 0.0
    for e in exps:
        total = total + e
    return [e / total for e in exps]


def log_sum_exp(values):
    largest = max(values)
    total = 0.0
    for v in values:
        total = total + math.exp(v - largest)  # 모든 지수가 0 이하입니다
    return largest + math.log(total)


def softmax(values):
    largest = max(values)
    exps = [math.exp(v - largest) for v in values]
    total = 0.0
    for e in exps:
        total = total + e
    return [e / total for e in exps]


def rounded(values):
    return [round(v, 4) for v in values]


print("1e308 * 10 =", 1e308 * 10)
print("exp(-1000) =", math.exp(-1000))

for values in [[1.0, 2.0], [1000.0, 1001.0], [-1000.0, -999.0]]:
    print("values", values)
    try:
        print("  naive  ", rounded(naive_softmax(values)))
    except OverflowError:
        print("  naive   failed: OverflowError")
    except ZeroDivisionError:
        print("  naive   failed: ZeroDivisionError")
    print("  stable ", rounded(softmax(values)))
    print("  log-sum-exp", round(log_sum_exp(values), 4))

logits = [0.0, 1000.0]
print("softmax", softmax(logits))
lse = log_sum_exp(logits)
print("log-softmax", [v - lse for v in logits])
```

**예상 출력**

```text
1e308 * 10 = inf
exp(-1000) = 0.0
values [1.0, 2.0]
  naive   [0.2689, 0.7311]
  stable  [0.2689, 0.7311]
  log-sum-exp 2.3133
values [1000.0, 1001.0]
  naive   failed: OverflowError
  stable  [0.2689, 0.7311]
  log-sum-exp 1001.3133
values [-1000.0, -999.0]
  naive   failed: ZeroDivisionError
  stable  [0.2689, 0.7311]
  log-sum-exp -998.6867
softmax [0.0, 1.0]
log-softmax [-1000.0, 0.0]
```

직접 계산은 첫 번째 쌍에서만 동작합니다. 점수가 크면 `math.exp`가 오류를 냅니다. 점수가 아주 작은 음수이면 모든 지수 함숫값이 0이 되어 나눗셈이 0 나누기 0이 됩니다.

둘째 블록은 상쇄(cancellation), `math.log1p`, 그리고 나쁜 조건의 연립방정식을 보여 줍니다.

<!-- ci: continues -->
```python
x = 1e16
print("x + 1 == x:", x + 1 == x)
print("direct   ", math.sqrt(x + 1) - math.sqrt(x))
print("rewritten", 1 / (math.sqrt(x + 1) + math.sqrt(x)))

z = 1e-18
print("log(1 + z) =", math.log(1 + z))
print("log1p(z)   =", math.log1p(z))


def solve_2x2(a, b):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    first = (b[0] * a[1][1] - a[0][1] * b[1]) / det
    second = (a[0][0] * b[1] - b[0] * a[1][0]) / det
    return [first, second]


matrix = [[1.0, 1.0], [1.0, 1.0001]]
for b in [[2.0, 2.0001], [2.0, 2.0002]]:
    print("b", b, "solution", rounded(solve_2x2(matrix, b)))

# 2 x 2 대칭행렬의 고윳값
p, q, r = matrix[0][0], matrix[0][1], matrix[1][1]
middle = (p + r) / 2
half = math.sqrt((p - r) * (p - r) / 4 + q * q)
print("condition number", round((middle + half) / (middle - half)))
```

**예상 출력**

```text
x + 1 == x: True
direct    0.0
rewritten 5e-09
log(1 + z) = 0.0
log1p(z)   = 1e-18
b [2.0, 2.0001] solution [1.0, 1.0]
b [2.0, 2.0002] solution [0.0, 2.0]
condition number 40002
```

- $\sqrt{x + 1} - \sqrt{x}$는 여기서 좋은 조건의 문제이지만, 직접 계산하면 똑같이 저장된 두 수를 뺍니다. 두 제곱근의 합을 위아래에 곱하면 뺄셈이 없는 수식이 됩니다.
- `math.log1p(z)`는 $1 + z$를 먼저 반올림하지 않고 $\log(1 + z)$를 계산합니다(Python Software Foundation, n.d.).
- 두 직선 $x_1 + x_2 = 2$와 $x_1 + 1.0001 x_2 = b_2$는 거의 평행합니다. $b_2$를 0.0001만 바꿔도 해가 $(1, 1)$에서 $(0, 2)$로 옮겨 갑니다. 이는 방법이 아니라 문제 자체의 성질입니다. 이런 대칭행렬에서는 절댓값이 가장 큰 고윳값과 가장 작은 고윳값([03-03](03-matrix-decompositions.md))의 비가 조건수입니다(Goodfellow et al., 2016, Sec. 4.2).

셋째 블록은 $x^3$의 1에서의 유한 차분 오차를 잽니다. 참 도함수는 3입니다. 그다음 log-sum-exp의 기울기를 확인합니다.

<!-- ci: continues -->
```python
def cube(x):
    return x * x * x


def forward(f, x, h):
    return (f(x + h) - f(x)) / h


def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


# x 세제곱의 1에서의 참 도함수는 3입니다
print("h      forward error  central error")
for k in [1, 3, 5, 6, 8, 10, 12, 14]:
    h = float("1e-" + str(k))
    forward_error = abs(forward(cube, 1.0, h) - 3.0)
    central_error = abs(central(cube, 1.0, h) - 3.0)
    print(f"{h:.0e}  {forward_error:.0e}          {central_error:.0e}")


def numerical_gradient(f, point, h):
    gradient = []
    for j in range(len(point)):
        up = list(point)
        down = list(point)
        up[j] = up[j] + h  # 좌표 j만 바꿉니다
        down[j] = down[j] - h
        gradient.append((f(up) - f(down)) / (2 * h))
    return gradient


def max_difference(u, v):
    return max(abs(a - b) for a, b in zip(u, v))


point = [1000.0, 1001.0, 999.0]
formula = softmax(point)  # log-sum-exp의 기울기는 소프트맥스입니다
print("formula", rounded(formula))
for h in [1e-1, 1e-5, 1e-12]:
    estimate = numerical_gradient(log_sum_exp, point, h)
    print(f"h {h:.0e} check", max_difference(formula, estimate) < 1e-6)

wrong = [p * 1.001 for p in formula]  # 일부러 넣은 실수
estimate = numerical_gradient(log_sum_exp, point, 1e-5)
print("check of wrong formula", max_difference(wrong, estimate) < 1e-6)
```

**예상 출력**

```text
h      forward error  central error
1e-01  3e-01          1e-02
1e-03  3e-03          1e-06
1e-05  3e-05          1e-10
1e-06  3e-06          2e-11
1e-08  4e-09          7e-09
1e-10  2e-07          2e-07
1e-12  3e-04          1e-04
1e-14  2e-03          2e-03
formula [0.2447, 0.6652, 0.09]
h 1e-01 check False
h 1e-05 check True
h 1e-12 check False
check of wrong formula False
```

어림한 대로 전진 차분의 오차는 $h = 10^{-8}$ 근처에서, 중앙 차분의 오차는 $h = 10^{-6}$ 근처에서 가장 작습니다. 더 작은 간격은 오히려 나쁩니다. 기울기 확인에서 간격 $10^{-1}$은 절단 오차 때문에, $10^{-12}$는 반올림 오차 때문에 실패합니다.

확인은 한 점에서 두 계산을 정해 둔 허용 오차 안에서 비교하는 일입니다. 통과는 증거이지 증명이 아닙니다.

이 프로그램에는 처음 보는 Python 문법이 있을 수 있습니다.

| 코드 | 뜻 |
|---|---|
| `try:` ... `except OverflowError:` | `try` 아래의 줄을 실행하다가 그 오류가 나면 대신 `except` 아래의 줄을 실행 |
| `max(values)` | 가장 큰 항목 |
| `float("1e-" + str(k))` | 글자로부터 수 $10^{-k}$ 만들기 |
| `f"{h:.0e}"` | 수를 유효 숫자 한 자리의 과학적 표기법으로 만들기 |
| `inf` | `float`가 무한대를 나타내는 값 |

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 소프트맥스에서 `OverflowError`나 `nan` 발생 | 큰 점수의 지수 함수 | 가장 큰 점수를 먼저 빼기 |
| `math.log`에서 `ValueError` 발생 | 확률이 언더플로로 0이 됨 | 소프트맥스의 로그 대신 $x_i - \mathrm{lse}(\mathbf{x})$ 계산 |
| 아주 작은 양이 0으로 나옴 | 거의 같은 두 수를 뺐거나 1을 먼저 더함 | 수식을 바꾸거나 `math.log1p` 사용 |
| 옳은 기울기가 확인에서 실패 | $h$가 너무 작거나 큼 | 크기 1 정도의 값에는 $10^{-5}$ 근처의 $h$와 다른 값 몇 개 시험 |
| 입력이 조금만 바뀌어도 결과가 크게 바뀜 | 나쁜 조건의 문제 | 입력의 크기를 다시 맞추는 등 문제 자체를 바꾸기. 더 좋은 방법만으로는 해결되지 않음 |
| 만들어진 곳에서 먼 데서 `inf`나 `0.0`이 나타남 | 알림 없는 오버플로나 언더플로 | 발생한 곳 가까이에서 `math.isfinite`로 검사 |

## 요약

- `float`는 오버플로, 언더플로, 반올림이 일어납니다. 오류를 내는 경우도 있고 알림이 없는 경우도 있습니다.
- 가장 큰 점수를 빼면 값을 바꾸지 않고 소프트맥스와 log-sum-exp를 안전하게 계산합니다.
- 소프트맥스의 로그는 점수에서 log-sum-exp를 빼서 계산합니다.
- 조건은 문제의 성질이고 안정성은 방법의 성질입니다.
- 유한 차분에는 절단 오차와 반올림 오차가 있으므로 중간 크기의 간격이 가장 좋습니다.

## 연습 문제

1. ★ `math.exp(1000)`, `math.exp(-1000)`, `math.log(0.0)`은 Python에서 각각 어떻게 됩니까?
2. ★★ $(-1000, -1000)$의 소프트맥스와 log-sum-exp를 손으로 계산하십시오.
3. ★★ 모든 점수에 같은 수 $c$를 더해도 소프트맥스가 바뀌지 않음을 보이십시오. log-sum-exp는 어떻게 됩니까?
4. ★★ $f(x) = x - 1$의 $x = 1.0001$에서의 조건수를 구하십시오. 상대 오차가 $10^{-6}$인 입력에는 어떤 의미가 있습니까?
5. ★★ $x$가 0에 가까우면 $(\sqrt{1 + x} - 1) / x$는 가까운 두 수를 뺍니다. 그 뺄셈이 없는, 값이 같은 수식을 구하십시오.
6. ★★★ 예시 하나의 교차 엔트로피 손실은 $-\log \mathrm{softmax}(\mathbf{x})_c$이며 $c$는 정답 클래스입니다(클래스 번호는 0부터). 확률의 로그를 한 번도 취하지 않는 함수 `cross_entropy(logits, correct)`를 `stability.py`에 추가하십시오. 로짓 $(0, 1000)$과 $c = 0$에 사용해 직접 계산한 수식과 비교하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

첫째는 `OverflowError`를 냅니다. 둘째는 아무 알림 없이 `0.0`을 돌려줍니다. 셋째는 `ValueError`를 냅니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

가장 큰 점수가 −1000이므로 이동한 점수는 $(0, 0)$이고 지수 함숫값의 합은 2입니다. 소프트맥스는 $(0.5, 0.5)$이고 log-sum-exp는 $-1000 + \log 2 \approx -999.3069$입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

모든 지수 함숫값에 같은 인수가 붙습니다. $e^{x_i + c} = e^{c} e^{x_i}$입니다. 이 인수는 분자와 분모에서 약분되므로 소프트맥스는 그대로입니다. log-sum-exp에서는 약분되지 않아 $\mathrm{lse}(\mathbf{x} + c) = c + \mathrm{lse}(\mathbf{x})$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$\kappa = \lvert x \times 1 / (x - 1) \rvert = 1.0001 / 0.0001 = 10001$입니다. 입력의 상대 오차 $10^{-6}$이 출력에서 약 $10^{-2}$까지 될 수 있으므로, 믿을 수 있는 자릿수는 약 두 자리뿐입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

분자와 분모에 $\sqrt{1 + x} + 1$을 곱합니다. 분자는 $(1 + x) - 1 = x$가 되어 분모의 $x$와 약분되므로, 결과는 $1 / (\sqrt{1 + x} + 1)$입니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

손실은 $-(x_c - \mathrm{lse}(\mathbf{x})) = \mathrm{lse}(\mathbf{x}) - x_c$입니다. `stability.py` 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
def cross_entropy(logits, correct):
    return log_sum_exp(logits) - logits[correct]


probability = softmax([0.0, 1000.0])[0]
print("probability of class 0:", probability)
try:
    print("direct", -math.log(probability))
except ValueError:
    print("direct formula failed: ValueError")
print("from logits", cross_entropy([0.0, 1000.0], 0))
```

**예상 출력**

```text
probability of class 0: 0.0
direct formula failed: ValueError
from logits 1000.0
```

클래스 0의 참 확률은 (많은 자릿수까지) $e^{-1000}$입니다. 언더플로로 0이 되므로 직접 계산은 실패합니다. 다른 수식은 1000을 돌려줍니다.

</details>

## 참고 문헌

- Baydin, A. G., Pearlmutter, B. A., Radul, A. A., and Siskind, J. M. (2018). Automatic differentiation in machine learning: A survey. *Journal of Machine Learning Research, 18*(153), 1–43. https://jmlr.org/papers/v18/17-468.html
  - Supports: 간격에 따른 유한 차분의 절단 오차와 반올림 오차, 중앙 차분의 차수(Sec. 2.1, Eqs. 1–2, Fig. 3).
- Blanchard, P., Higham, D. J., and Higham, N. J. (2021). Accurately computing the log-sum-exp and softmax functions. *IMA Journal of Numerical Analysis, 41*(4), 2311–2330. https://doi.org/10.1093/imanum/draa038 · open version (MIMS EPrint 2019.16): https://eprints.maths.manchester.ac.uk/2728/1/paper.pdf
  - Supports: log-sum-exp와 소프트맥스의 정의와 기울기 관계(Sec. 1), 수 형식의 한계와 오버플로 문턱(Tables 1.1, 1.2), 조건수(Sec. 2), 이동 알고리즘(Sec. 4). 위치는 공개판 기준.
- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html))
  - Supports: 반올림, 언더플로, 오버플로와 안정화한 소프트맥스(Sec. 4.1), 조건과 고윳값의 비(Sec. 4.2).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: math — Mathematical functions*. https://docs.python.org/3.14/library/math.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261208010048/https://docs.python.org/3.14/library/math.html))
  - Supports: `log1p`(항목 `math.log1p`)와, `exp(1000.0)`처럼 오버플로가 나는 결과의 `OverflowError`.

## 관련 장

- [01-02 수의 표현](../01-computing/02-number-representation.md)
- [03-01 표기법과 함수](01-notation-and-functions.md)
- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)
- 03-09 정보 이론
- [03-11 최적화](11-optimization.md)

← 03-09 정보 이론 · [03부](README.md) · [03-11 최적화 →](11-optimization.md)
