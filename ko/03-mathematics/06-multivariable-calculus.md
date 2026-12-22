# 다변수 미적분

**한국어** · [English](../../en/03-mathematics/06-multivariable-calculus.md)

[← 03-05 도함수와 기울기](05-derivatives-and-gradients.md) · [03부](README.md) · [03-07 확률 →](07-probability.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 입력과 출력이 여럿인 함수의 야코비 행렬 쓰기
- 야코비 행렬로 출력의 변화를 어림하고, 연쇄 법칙으로 야코비 행렬 결합하기
- 헤세 행렬을 계산해 최솟점, 최댓점, 안장점 구별하기
- 1차 또는 2차 테일러 다항식으로 한 점 근처의 함수 근사하기
- 몇 가지 행렬 미분 공식을 쓰고 유한 차분으로 확인하기

## 선수 지식

- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다.

## 시작하기 전에

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 절차를 따릅니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

03-05의 기울기는 한 가지 질문에 답합니다. **입력마다** 살짝 건드리면 **출력 하나**가 어떻게 변합니까? 신경망의 한 층은 입력도 출력도 여럿입니다. 입력과 출력의 모든 짝에 대한 답을 담은 표가 하나 필요합니다. 그 표가 **야코비 행렬**(Jacobian)입니다.

둘째 질문이 이어집니다. 기울기는 어느 쪽이 내리막인지 알려 주지만, 비탈 자체가 더 가팔라지는지 완만해지는지는 알려 주지 않습니다. 그릇, 둥근 지붕, 산의 고개는 모두 한 점에서 평평할 수 있습니다. **헤세 행렬**(Hessian)은 기울기가 어떻게 변하는지 기록하므로 이 모양들을 구별해 줍니다.

둘을 함께 쓰면 한 점 근처의 복잡한 함수를 단순한 함수, 곧 평면이나 그릇 모양의 곡면으로 바꾸어 볼 수 있습니다. 이것이 **테일러 근사**(Taylor approximation)입니다.

## 핵심 용어

- 야코비 행렬(Jacobian)
- 헤세 행렬(Hessian)
- 테일러 근사(Taylor approximation)

## 개념과 정의

### 야코비 행렬

함수 $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$은 수 $n$개를 받아 수 $m$개를 내놓습니다. 각 출력 $f_i$는 변수가 $n$개인 보통의 함수입니다.

> **정의 (Definition): 야코비 행렬**
> 한 점에서 $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$의 **야코비 행렬** $\mathbf{J}$는 모든 1차 편도함수를 모은 $m \times n$ 행렬이며, 성분은 $J_{ij} = \partial f_i / \partial x_j$입니다(Deisenroth et al., 2020, Sec. 5.3).

행은 출력에, 열은 입력에 대응합니다. 다음 함수를 봅니다.

$$
\mathbf{f}(x_1, x_2) = \begin{bmatrix}
x_1 x_2 \\
x_1 + x_2^2 \\
3 x_1
\end{bmatrix}
$$

입력이 2개, 출력이 3개이므로 야코비 행렬은 $3 \times 2$입니다.

$$
\mathbf{J} = \begin{bmatrix}
x_2 & x_1 \\
1 & 2 x_2 \\
3 & 0
\end{bmatrix}
$$

출력이 하나뿐이면 야코비 행렬은 행이 하나입니다. 그 행에는 기울기와 같은 수가 담기므로, 열벡터를 쓰는 이 책의 방식(03-05)에서는 $\nabla f = \mathbf{J}^\top$입니다.

### 국소 선형 사상으로서의 야코비 행렬

입력의 작은 변화 $\boldsymbol{\delta}$에 대해 다음이 성립합니다.

$$
\mathbf{f}(\mathbf{x} + \boldsymbol{\delta}) \approx \mathbf{f}(\mathbf{x}) + \mathbf{J} \boldsymbol{\delta}
$$

말로 하면, $\mathbf{x}$ 근처에서 함수는 고정된 출발값에 행렬 $\mathbf{J}$를 곱한 것을 더한 것처럼 움직입니다.

### 야코비 행렬의 연쇄 법칙

$\mathbf{f}$의 출력이 $\mathbf{g}$로 들어가면, 작은 변화는 먼저 $\mathbf{J}_f$를 지나고 다음에 $\mathbf{J}_g$를 지납니다. 따라서 합성 함수의 야코비 행렬은 행렬의 곱입니다(Deisenroth et al., 2020, Sec. 5.3).

$$
\mathbf{J}_{g \circ f}(\mathbf{x}) = \mathbf{J}_g(\mathbf{f}(\mathbf{x})) \mathbf{J}_f(\mathbf{x})
$$

말로 하면, 변화가 지나가는 차례대로 곱하되 마지막 함수를 왼쪽에 둡니다. $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$이고 $\mathbf{g} : \mathbb{R}^m \to \mathbb{R}^k$이면 모양은 $(k \times m)(m \times n) = k \times n$입니다.

### 몇 가지 행렬 미분 공식

여기에서 $\mathbf{a}$, $\mathbf{b}$, $\mathbf{A}$는 상수입니다.

| $\mathbf{x}$의 함수 | 결과 | 결과의 종류 |
|---|---|---|
| $\mathbf{a}^\top \mathbf{x}$ | $\mathbf{a}$ | 기울기 |
| $\mathbf{A} \mathbf{x}$ | $\mathbf{A}$ | 야코비 행렬 |
| $\mathbf{x}^\top \mathbf{x}$ | $2 \mathbf{x}$ | 기울기 |
| $\mathbf{x}^\top \mathbf{A} \mathbf{x}$ | $(\mathbf{A} + \mathbf{A}^\top) \mathbf{x}$ | 기울기, $\mathbf{A}$는 정사각 행렬 |
| $\Vert \mathbf{A} \mathbf{x} - \mathbf{b} \Vert^2$ | $2 \mathbf{A}^\top (\mathbf{A} \mathbf{x} - \mathbf{b})$ | 기울기 |

이런 항등식은 Deisenroth et al.(2020, Sec. 5.5)에 정리되어 있습니다. 그 책은 기울기를 행벡터로 쓰므로 결과가 위 표의 전치입니다.

마지막 행은 연쇄 법칙에서 나옵니다. $\mathbf{r} = \mathbf{A}\mathbf{x} - \mathbf{b}$라고 합니다. $\mathbf{r}$의 야코비 행렬은 $\mathbf{A}$이고, 함수 $\mathbf{r}^\top \mathbf{r}$의 행 하나짜리 야코비 행렬은 $2 \mathbf{r}^\top$입니다. 곱은 $2 \mathbf{r}^\top \mathbf{A}$이며 전치하면 $2 \mathbf{A}^\top \mathbf{r}$입니다. 03-05의 손실의 기울기는 이 식을 예시 수로 나눈 것입니다.

### 헤세 행렬

> **정의 (Definition): 헤세 행렬**
> 한 점에서 $f : \mathbb{R}^n \to \mathbb{R}$의 **헤세 행렬** $\mathbf{H}$는 모든 2차 편도함수를 모은 $n \times n$ 행렬이며, 성분은 $H_{ij} = \partial^2 f / \partial x_i \partial x_j$입니다(Deisenroth et al., 2020, Sec. 5.7).

기호 $\partial^2 f / \partial x_i \partial x_j$는 먼저 $x_j$에 대해 미분하고, 그 결과를 $x_i$에 대해 미분한다는 뜻입니다. 2차 도함수가 연속이면 차례는 상관없으므로 $\mathbf{H}$는 대칭 행렬입니다(Deisenroth et al., 2020, Sec. 5.7). 헤세 행렬은 기울기의 야코비 행렬입니다.

## 수학적 기초

### 테일러 근사

변수가 하나일 때, 충분히 매끄러운 함수는 $x$ 근처에서 다항식에 가깝습니다.

$$
f(x + \delta) \approx f(x) + f'(x) \delta + \frac{1}{2} f''(x) \delta^2
$$

여기에서 $f''$은 $f'$의 도함수입니다. 변수가 여럿이면 기울기와 헤세 행렬이 $f'$과 $f''$의 자리를 차지합니다(Deisenroth et al., 2020, Sec. 5.8).

$$
f(\mathbf{x} + \boldsymbol{\delta}) \approx f(\mathbf{x}) + \nabla f(\mathbf{x})^\top \boldsymbol{\delta} + \frac{1}{2} \boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}
$$

말로 하면, 함숫값에서 출발해 기울기가 예측하는 변화를 더하고, 기울기 자체가 변하는 만큼의 보정을 더합니다. 기울기 항에서 멈추면 **1차** 근사이고, 마지막 항까지 두면 **2차** 근사입니다.

> **단순화 (Simplification):** 오차가 얼마나 큰지는 증명하지 않습니다. 연속인 도함수가 충분히 있는 함수에서 1차 근사의 오차는 대략 걸음의 제곱에 비례해 줄고, 2차 근사의 오차는 세제곱에 비례해 줍니다. 연습 문제 6에서 직접 관찰합니다. 정확한 서술은 미적분학 교과서의 테일러 정리입니다.

### 최솟점, 최댓점, 안장점

기울기가 $\mathbf{0}$인 점을 **정류점**(stationary point)이라고 합니다. 그곳에서는 기울기 항이 사라지므로 $\boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}$의 부호가 근처의 모습을 결정합니다. 변수가 둘일 때 다음과 같이 씁니다.

$$
\mathbf{H} = \begin{bmatrix}
a & b \\
b & c
\end{bmatrix}
$$

$\boldsymbol{\delta} = (u, v)^\top$라고 하면 $\boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta} = a u^2 + 2 b u v + c v^2$입니다. $a$가 0이 아닐 때 완전제곱식으로 고치면 다음과 같습니다.

$$
a \left( u + \frac{b}{a} v \right)^2 + \frac{ac - b^2}{a} v^2
$$

두 제곱은 음수가 되지 않으므로, 앞에 붙은 두 계수의 부호가 결정합니다.

| 조건 | 0이 아닌 모든 걸음에서의 부호 | 정류점의 종류 |
|---|---|---|
| $ac - b^2 > 0$이고 $a > 0$ | 양수 | 근처에서의 최솟점 |
| $ac - b^2 > 0$이고 $a < 0$ | 음수 | 근처에서의 최댓점 |
| $ac - b^2 < 0$ | 어떤 방향에서는 양수, 다른 방향에서는 음수 | **안장점**(saddle point) |
| $ac - b^2 = 0$ | 어떤 방향에서 0이 될 수 있음 | 이 판정법으로는 알 수 없음 |

($a = 0$이고 $b$가 0이 아니면 $ac - b^2$는 음수이며, 이때도 두 부호가 모두 나옵니다.) 수 $ac - b^2$는 이 행렬의 **행렬식**(determinant)입니다. 03-03의 말로 하면, 대칭 행렬은 고윳값이 모두 양수일 때 모든 방향에서 양수가 됩니다.

안장점은 산의 고개와 같습니다. 능선을 따라 보면 가장 낮은 곳이고, 고갯길을 따라 보면 가장 높은 곳입니다.

## 단계별 설명

$f(x_1, x_2) = x_1^3 + x_1 x_2 + x_2^2$를 다룹니다.

**1. 기울기와 헤세 행렬.**

$$
\nabla f = \begin{bmatrix}
3 x_1^2 + x_2 \\
x_1 + 2 x_2
\end{bmatrix}
$$

$$
\mathbf{H} = \begin{bmatrix}
6 x_1 & 1 \\
1 & 2
\end{bmatrix}
$$

**2. 점 $(1, 1)^\top$에서** $f = 3$이고 기울기는 $(4, 3)^\top$이며 $\mathbf{H}$의 행은 $(6, 1)$과 $(1, 2)$입니다.

**3. $f(1.1, 1.2)$를 어림합니다.** $\boldsymbol{\delta} = (0.1, 0.2)^\top$입니다.

| 항 | 계산 | 값 |
|---|---|---|
| 함숫값 | $f(1, 1)$ | 3 |
| 기울기 항 | $4 \times 0.1 + 3 \times 0.2$ | 1.0 |
| 곡률 항 | $\frac{1}{2} (6 \times 0.01 + 2 \times 1 \times 0.02 + 2 \times 0.04)$ | 0.09 |

1차 근삿값은 4.0이고 2차 근삿값은 4.09입니다. 참값은 $1.331 + 1.32 + 1.44 = 4.091$입니다.

**4. 정류점.** 기울기의 둘째 성분에서 $x_2 = -x_1 / 2$입니다. 그러면 $3 x_1^2 - x_1 / 2 = 0$이므로 $x_1 = 0$ 또는 $x_1 = 1/6$입니다.

| 점 | $a$ | $ac - b^2$ | 종류 |
|---|---|---|---|
| $(0, 0)$ | 0 | −1 | 안장점 |
| $(1/6, -1/12)$ | 1 | 1 | 근처에서의 최솟점 |

둘째 점은 $f$의 전체에서 가장 작은 값이 아닙니다. $x_1$이 음의 무한대로 가면 $x_1^3$도 음의 무한대로 갑니다.

## 기본 원리부터 구현하기

아래 내용을 `multivariable.py`로 저장합니다. 위의 공식들을 03-05의 중앙 유한 차분으로 확인합니다. 처음 보는 Python 문법이 있습니다.

| 코드 | 뜻 |
|---|---|
| `zip(a, b)` | 두 리스트를 나란히 훑으며 한 번에 한 쌍씩 줌 |
| `[list(row) for row in zip(*m)]` | 행렬 `m`의 열을 행으로 바꿈. 곧 전치 |
| `sum(a * b for a, b in zip(u, v))` | `sum` 안의 리스트 컴프리헨션과 같지만 리스트를 만들지 않음 |
| `all(...)` | 모든 항목이 참이면 참 |
| `jacobian(f, x)` | 03-05처럼 함수 `f`를 다른 함수에 넘기면 그 함수가 호출함 |
| `all(...)` 안의 `for` 두 개 | 첫째 반복의 항목마다 둘째 반복이 돎 |
| `math.isclose(a, b, abs_tol=1e-5)` | `a`와 `b`의 차이가 약 $10^{-5}$ 이하이면 참 |
| `value + 0.0` | 출력할 때 `-0.0`을 `0.0`으로 바꿈 |

```python
import math


def shifted(x, j, h):
    moved = list(x)  # x가 바뀌지 않도록 복사합니다
    moved[j] = moved[j] + h
    return moved


def transpose(m):
    return [list(row) for row in zip(*m)]


def jacobian(f, x, h=1e-5):
    columns = []
    for j in range(len(x)):
        up = f(shifted(x, j, h))
        down = f(shifted(x, j, -h))
        columns.append([(u - d) / (2 * h) for u, d in zip(up, down)])
    return transpose(columns)  # 입력마다 열 하나씩 모았습니다


def hessian(f, x, h=1e-4):
    result = []
    for i in range(len(x)):
        row = []
        for j in range(len(x)):
            total = (f(shifted(shifted(x, i, h), j, h))
                     - f(shifted(shifted(x, i, h), j, -h))
                     - f(shifted(shifted(x, i, -h), j, h))
                     + f(shifted(shifted(x, i, -h), j, -h)))
            row.append(total / (4 * h * h))
        result.append(row)
    return result


def matches(a, b):
    return all(math.isclose(p, q, abs_tol=1e-5)
               for row_a, row_b in zip(a, b)
               for p, q in zip(row_a, row_b))


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def matvec(m, v):
    return [dot(row, v) for row in m]


# 수 2개를 수 3개로 보내는 함수의 야코비 행렬
def f(x):
    return [x[0] * x[1], x[0] + x[1] ** 2, 3 * x[0]]


x = [2.0, 3.0]
by_formula = [[x[1], x[0]], [1.0, 2 * x[1]], [3.0, 0.0]]
print("Jacobian", by_formula)
print("check", matches(by_formula, jacobian(f, x)))

delta = [0.1, -0.1]
estimate = [value + change for value, change in zip(f(x), matvec(by_formula, delta))]
print("estimate", rounded(estimate))
print("true", rounded(f([x[0] + delta[0], x[1] + delta[1]])))

# 연쇄 법칙: A x - b의 제곱의 합
A = [[1.0, 2.0], [0.0, 1.0], [3.0, 1.0]]
b = [1.0, 2.0, 3.0]


def residual(x):
    return [p - q for p, q in zip(matvec(A, x), b)]


def squared_length(x):
    r = residual(x)
    return [dot(r, r)]  # 출력이 하나인 리스트


point = [1.0, 1.0]
gradient = [2 * value for value in matvec(transpose(A), residual(point))]
print("residual", residual(point))
print("gradient", gradient, "check", matches([gradient], jacobian(squared_length, point)))


# 헤세 행렬과 테일러 근사
def g(x):
    return x[0] ** 3 + x[0] * x[1] + x[1] ** 2


def g_gradient(x):
    return [3 * x[0] ** 2 + x[1], x[0] + 2 * x[1]]


def g_hessian(x):
    return [[6 * x[0], 1.0], [1.0, 2.0]]


start = [1.0, 1.0]
H = g_hessian(start)
print("Hessian", H)
print("check with values", matches(H, hessian(g, start)))
print("check with gradient", matches(H, jacobian(g_gradient, start)))

step = [0.1, 0.2]
first = g(start) + dot(g_gradient(start), step)
second = first + 0.5 * dot(step, matvec(H, step))
true = g([start[0] + step[0], start[1] + step[1]])
print("first order", round(first, 6))
print("second order", round(second, 6))
print("true value", round(true, 6))


def kind(m):
    a = m[0][0]
    determinant = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    if determinant < 0:
        return "saddle"
    if determinant > 0 and a > 0:
        return "minimum"
    if determinant > 0:
        return "maximum"
    return "undecided"


for stationary in [[0.0, 0.0], [1 / 6, -1 / 12]]:
    print(rounded(stationary), "gradient", rounded(g_gradient(stationary)),
          kind(g_hessian(stationary)))
```

**예상 출력**

```text
Jacobian [[3.0, 2.0], [1.0, 6.0], [3.0, 0.0]]
check True
estimate [6.1, 10.5, 6.3]
true [6.09, 10.51, 6.3]
residual [2.0, -1.0, 1.0]
gradient [10.0, 8.0] check True
Hessian [[6.0, 1.0], [1.0, 2.0]]
check with values True
check with gradient True
first order 4.0
second order 4.09
true value 4.091
[0.0, 0.0] gradient [0.0, 0.0] saddle
[0.1667, -0.0833] gradient [0.0, 0.0] minimum
```

유한 차분은 참 도함수에 가까울 뿐이므로, 확인할 때는 허용 오차를 두고 비교합니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 행렬 곱의 모양이 맞지 않음 | 입력을 행으로 놓고 야코비 행렬을 씀 | 행은 출력, 열은 입력입니다. 곧 $m \times n$입니다 |
| 연쇄 법칙의 결과가 틀림 | 야코비 행렬을 반대 차례로 곱함 | 마지막 함수의 야코비 행렬을 왼쪽에 둡니다 |
| 야코비 행렬을 엉뚱한 점에서 계산함 | $\mathbf{J}_g$를 $\mathbf{x}$에서 계산함 | $\mathbf{f}(\mathbf{x})$에서 계산합니다 |
| 2차 근삿값이 몇 배 어긋남 | $\frac{1}{2}$을 빠뜨림 | $\frac{1}{2} \boldsymbol{\delta}^\top \mathbf{H} \boldsymbol{\delta}$를 씁니다 |
| 정류점을 곧바로 최솟점이라 부름 | 기울기만 확인함 | 헤세 행렬이나 근처의 값을 확인합니다 |
| 테일러 근삿값이 참값과 크게 다름 | 걸음이 너무 큼 | 출발점 근처에서만 씁니다 |

## 요약

- $\mathbf{f} : \mathbb{R}^n \to \mathbb{R}^m$의 야코비 행렬은 편도함수를 모은 $m \times n$ 행렬입니다. 한 점 근처에서 $\mathbf{f}$는 약 $\mathbf{J}\boldsymbol{\delta}$만큼 변합니다.
- 합성 함수의 야코비 행렬은 야코비 행렬의 곱입니다.
- 헤세 행렬은 2차 편도함수를 담습니다. 2차 편도함수가 연속이면 대칭 행렬입니다.
- 테일러 근사는 함숫값과 기울기를 쓰며, 2차 근사는 헤세 행렬도 씁니다.
- 정류점에서 헤세 행렬은 최솟점, 최댓점, 안장점을 알려 줄 수 있고, 때로는 결정하지 못합니다.

## 연습 문제

1. ★ $\mathbb{R}^5$에서 $\mathbb{R}^3$으로 가는 함수의 야코비 행렬은 어떤 모양입니까? $\mathbb{R}^5$에서 $\mathbb{R}$로 가는 함수의 헤세 행렬은 어떤 모양입니까?
2. ★ $f(x_1, x_2) = x_1^2 x_2$의 헤세 행렬을 구하십시오.
3. ★★ $\mathbf{f}(x_1, x_2) = (x_1 + x_2, x_1 x_2)^\top$의 $(1, 2)^\top$에서의 야코비 행렬을 구하고, 이를 써서 $\mathbf{f}(1.1, 2.1)$을 어림하십시오.
4. ★★ $x_1^2 - x_2^2$, $x_1^2 + x_1 x_2 + x_2^2$, $x_1^4 + x_2^4$ 각각의 정류점 $(0, 0)$이 어떤 종류인지 판정하십시오.
5. ★★ 행이 $(1, 0)$과 $(0, 2)$인 $\mathbf{A}$, $\mathbf{b} = (1, 1)^\top$, $\mathbf{x} = (0, 0)^\top$에 대해 $\Vert \mathbf{A}\mathbf{x} - \mathbf{b} \Vert^2$의 기울기를 계산하십시오.
6. ★★★ `multivariable.py`에서 $(1, 1)^\top$의 $g$에 대해, 걸음 $\boldsymbol{\delta} = s (1, 2)^\top$의 $s = 0.1$과 $s = 0.01$에서 1차 근사와 2차 근사의 오차를 계산하십시오. 각 오차는 몇 분의 1로 줄어듭니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

야코비 행렬은 $3 \times 5$, 헤세 행렬은 $5 \times 5$입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

기울기는 $(2 x_1 x_2, x_1^2)^\top$입니다. 헤세 행렬의 행은 $(2 x_2, 2 x_1)$과 $(2 x_1, 0)$입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

야코비 행렬의 행은 $(1, 1)$과 $(x_2, x_1) = (2, 1)$입니다. $\mathbf{f}(1, 2) = (3, 2)^\top$이고 $\mathbf{J}\boldsymbol{\delta} = (0.2, 0.3)^\top$이므로 근삿값은 $(3.2, 2.3)^\top$입니다. 참값은 $(3.2, 2.31)^\top$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$x_1^2 - x_2^2$는 $a = 2$, $b = 0$, $c = -2$이므로 $ac - b^2 = -4$, 안장점입니다. $x_1^2 + x_1 x_2 + x_2^2$는 $a = 2$, $b = 1$, $c = 2$이므로 $ac - b^2 = 3$이고 $a > 0$, 최솟점입니다. $x_1^4 + x_2^4$는 원점에서 2차 도함수가 모두 0이므로 이 판정법으로는 알 수 없습니다. 네제곱은 음수가 되지 않으므로 이 점은 최솟점입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

잔차는 $(-1, -1)^\top$입니다. 기울기는 $2 \mathbf{A}^\top (-1, -1)^\top = (-2, -4)^\top$입니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

`multivariable.py`의 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
for s in [0.1, 0.01]:
    step = [s, 2 * s]
    first = g(start) + dot(g_gradient(start), step)
    second = first + 0.5 * dot(step, matvec(H, step))
    true = g([start[0] + step[0], start[1] + step[1]])
    print(s, round(true - first, 6), round(true - second, 6))
```

**예상 출력**

```text
0.1 0.091 0.001
0.01 0.000901 1e-06
```

걸음을 10분의 1로 줄이면 1차 근사의 오차는 0.091에서 0.000901로, 약 100분의 1이 됩니다. 2차 근사의 오차는 0.001에서 0.000001로, 1000분의 1이 됩니다. 이 오차는 정확히 $s^3$이며, 2차 다항식이 빠뜨리는 3차 항입니다.

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 야코비 행렬과 도함수의 곱으로 쓴 연쇄 법칙(Sec. 5.3), 행벡터 방식으로 쓴 행렬의 기울기 항등식(Sec. 5.5), 헤세 행렬과 그 대칭성(Sec. 5.7), 1차 선형 근사와 다변수 테일러 급수(Sec. 5.8). 무료 PDF, 2024-01-15 초안.

## 관련 장

- [03-03 행렬 분해](03-matrix-decompositions.md)
- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)
- 03-10 수치 안정성
- 03-11 최적화

[← 03-05 도함수와 기울기](05-derivatives-and-gradients.md) · [03부](README.md) · [03-07 확률 →](07-probability.md)
