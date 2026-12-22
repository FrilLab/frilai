# 도함수와 기울기

**한국어** · [English](../../en/03-mathematics/05-derivatives-and-gradients.md)

[← 03-04 텐서](04-tensors.md) · [03부](README.md) · [03-06 다변수 미적분 →](06-multivariable-calculus.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 도함수를 한 점에서의 함수의 기울어진 정도로 설명하기
- 연쇄 법칙을 비롯한 몇 가지 규칙으로 간단한 함수 미분하기
- 편도함수를 계산해 기울기(gradient)로 모으기
- 기울기로 함수가 가장 빨리 커지는 방향 말하기
- 유한 차분으로 도함수를 수치적으로 확인하기

## 선수 지식

- [03-02 벡터와 행렬](02-vectors-and-matrices.md)

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)의 준비 절차를 따릅니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.12–3.14가 필요합니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

모델의 학습은 손실이 작아지도록 수를 조절하는 일입니다. 그러려면 수마다, 살짝 건드리면 손실이 어떻게 되는지 알아야 합니다. 손실이 커집니까, 작아집니까? 빠르게 변합니까, 느리게 변합니까?

**도함수**(derivative)는 수 하나에 대해 답하고, **기울기**(gradient)는 모든 수에 대한 답을 모읍니다. [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)을 읽었다면, 직선을 맞추면서 두 변화율 공식을 사용했습니다. 이 장에서는 그런 공식이 어디에서 나오는지 봅니다.

산비탈을 걷는다고 상상해 봅니다. 도함수는 한 방향, 가령 동쪽으로 땅이 얼마나 가파른지 알려 줍니다. 기울기는 지도 위에서 가장 가파른 오르막을 곧바로 가리키는 화살표입니다.

## 핵심 용어

- 도함수(derivative)
- 편도함수(partial derivative)
- 기울기(gradient)
- 연쇄 법칙(chain rule)
- 유한 차분(finite difference)

## 개념과 정의

### 도함수

직선 $y = 3x + 1$의 기울어진 정도(slope)는 3입니다. 오른쪽으로 1 갈 때마다 $y$가 3 커집니다. 곡선은 점마다 그 정도가 다릅니다. 점 $x$에서 이를 재려면, 작은 거리 $h$만큼 떨어진 둘째 점을 잡고 두 점을 잇는 직선의 것을 계산합니다.

$$
\frac{f(x + h) - f(x)}{h}
$$

$f(x) = x^2$이면 $((x + h)^2 - x^2) / h = 2x + h$입니다. $h$가 0에 가까워지면 이 값은 $2x$에 가까워집니다.

> **정의 (Definition): 도함수**
> $x$에서의 $f$의 도함수는 $f'(x)$ 또는 $\frac{df}{dx}$로 쓰며, $h$가 0에 가까워질 때 $(f(x + h) - f(x)) / h$가 가까워지는 값입니다. 이 값을 극한(limit)이라고 합니다. 그런 값이 없으면 $f$는 $x$에서 미분할 수 없습니다(Deisenroth et al., 2020, Sec. 5.1).

말로 하면, 입력이 $h$만큼 조금 변하면 출력은 약 $f'(x)$ 곱하기 $h$만큼 변합니다.

$$
f(x + h) \approx f(x) + f'(x) h
$$

도함수가 양수이면 $x$가 커질 때 $f$가 커지고, 음수이면 작아집니다. 매끄러운 골짜기의 바닥에서는 도함수가 0입니다. 하지만 언덕 꼭대기에서도, 둘 다 아닌 평평한 점에서도 0입니다.

> **단순화 (Simplification):** 극한은 "원하는 만큼 가깝게"라는 생각으로 다루며, 엄밀한 정의는 생략합니다. 엄밀한 정의는 미적분학 교과서에 있습니다.

### 규칙

| 함수 | 도함수 | 조건 |
|---|---|---|
| 상수 $c$ | $0$ | |
| $x^n$ | $n x^{n-1}$ | $n$은 양의 정수 |
| $c f(x)$ | $c f'(x)$ | |
| $f(x) + g(x)$ | $f'(x) + g'(x)$ | |
| $f(x) g(x)$ | $f'(x) g(x) + f(x) g'(x)$ | |
| $e^x$ | $e^x$ | |
| $\log x$ | $1/x$ | $x > 0$ |

합과 곱의 규칙은 Deisenroth et al.(2020, Sec. 5.1)에, 마지막 두 행은 NIST(2026, §4.7)에 있습니다. 예를 들어 $3x^2 - 4x + 5$의 도함수는 $6x - 4$입니다.

### 편도함수와 기울기

손실은 여러 수에 따라 정해집니다. 변수가 둘인 함수 $f(x_1, x_2)$를 생각합니다.

> **정의 (Definition): 편도함수와 기울기**
> **편도함수** $\frac{\partial f}{\partial x_j}$는 다른 변수를 모두 고정한 채 $x_j$에 대해 미분한 것입니다. $f : \mathbb{R}^d \to \mathbb{R}$의 **기울기** $\nabla f(\mathbf{x})$는 편도함수 $d$개를 모은 벡터입니다(Deisenroth et al., 2020, Sec. 5.2).

$$
\nabla f(\mathbf{x}) = \begin{bmatrix}
\partial f / \partial x_1 \\
\vdots \\
\partial f / \partial x_d
\end{bmatrix}
$$

기호 $\nabla$는 "나블라" 또는 "~의 기울기"라고 읽습니다. 둥근 $\partial$은 다른 변수가 있으며 그것들을 고정했다는 표시입니다.

$f(x_1, x_2) = x_1^2 + 3 x_2^2$에서 $x_2$를 고정하면 $\partial f / \partial x_1 = 2 x_1$이고, $x_1$을 고정하면 $\partial f / \partial x_2 = 6 x_2$입니다. 점 $(1, 1)^\top$에서 기울기는 $(2, 6)^\top$입니다.

이 책에서 기울기는 점 $\mathbf{x}$와 같은 열벡터입니다. 그래야 $\mathbf{x} - \eta \nabla f$가 그대로 계산됩니다. Deisenroth et al.(2020)처럼 행벡터로 쓰는 책도 있습니다.

## 수학적 기초

### 연쇄 법칙

모델은 함수의 합성입니다(03-01). **연쇄 법칙**은 합성 함수를 미분하는 규칙입니다(Deisenroth et al., 2020, Sec. 5.1). $h(x) = g(f(x))$이면 다음과 같습니다.

$$
h'(x) = g'(f(x)) f'(x)
$$

말로 하면, 변화율끼리 곱합니다. $f$가 작은 변화를 2배로 만들고 $g$가 그것을 5배로 만들면, 전체는 10배가 됩니다.

예: $h(x) = (2x + 1)^4$입니다. 안쪽 함수는 $u = 2x + 1$이고 도함수는 2입니다. 바깥 함수는 $u^4$이고 도함수는 $4u^3$입니다. 따라서 $h'(x) = 8 (2x + 1)^3$이고 $h'(1) = 216$입니다.

변수가 여럿이면, 입력에서 출력으로 가는 경로마다 곱을 하나씩 더합니다(Deisenroth et al., 2020, Sec. 5.2.2). $f$가 $u_1$과 $u_2$에 따라 정해지고, 둘 다 $t$에 따라 정해지면 다음과 같습니다.

$$
\frac{df}{dt} = \frac{\partial f}{\partial u_1} \frac{du_1}{dt} + \frac{\partial f}{\partial u_2} \frac{du_2}{dt}
$$

여러 층을 따라 연쇄 법칙을 차례로 적용하는 것이 역전파가 하는 일입니다(06-02).

### 가장 가파른 오르막 방향

$\mathbf{x}$에서 길이가 1인 벡터 $\mathbf{u}$의 방향으로 작은 거리 $t$만큼 움직입니다. 편도함수들이 더해집니다.

$$
f(\mathbf{x} + t \mathbf{u}) \approx f(\mathbf{x}) + t \nabla f(\mathbf{x})^\top \mathbf{u}
$$

따라서 $\mathbf{u}$ 방향의 변화율은 내적 $\nabla f^\top \mathbf{u}$입니다. $\mathbf{u}$의 길이가 1이므로 03-02의 각 공식에 따라 $\lVert \nabla f \rVert \cos \omega$와 같습니다. 이 값은 기울기 방향인 $\omega = 0$에서 가장 크고, 반대 방향에서 가장 작으며, 직각에서는 0입니다. 그래서 **경사 하강법**(gradient descent)은 기울기의 반대쪽으로 움직입니다(Deisenroth et al., 2020, Sec. 7.1).

$$
\mathbf{x} \leftarrow \mathbf{x} - \eta \nabla f(\mathbf{x})
$$

이 성질은 작은 걸음에서만 보장됩니다. 걸음이 너무 크면 지나쳐서 $f$가 커질 수 있습니다.

### 00-03의 직선의 기울기

평균 제곱 오차를 쓰는 모델 $\hat{y} = wx + b$의 손실은 다음과 같습니다.

$$
\mathcal{L}(w, b) = \frac{1}{n} \sum_{i=1}^{n} \left( w x^{(i)} + b - y^{(i)} \right)^2
$$

예시 $i$의 오차를 $e_i = w x^{(i)} + b - y^{(i)}$라고 씁니다. 각 항은 $e_i^2$입니다. 바깥 도함수는 $2 e_i$입니다. 안쪽 도함수는 $w$에 대해 $x^{(i)}$, $b$에 대해 1입니다. 연쇄 법칙과 합의 규칙에 따라 다음과 같습니다.

$$
\frac{\partial \mathcal{L}}{\partial w} = \frac{2}{n} \sum_{i=1}^{n} e_i x^{(i)}
$$

$$
\frac{\partial \mathcal{L}}{\partial b} = \frac{2}{n} \sum_{i=1}^{n} e_i
$$

00-03의 공식과 같습니다. 행이 $(x^{(i)}, 1)$인 행렬 $\mathbf{X}$와 $\boldsymbol{\theta} = (w, b)^\top$를 쓰면 두 식이 한 줄이 됩니다.

$$
\nabla \mathcal{L}(\boldsymbol{\theta}) = \frac{2}{n} \mathbf{X}^\top (\mathbf{X}\boldsymbol{\theta} - \mathbf{y})
$$

이 기울기를 0으로 두면 [03-03](03-matrix-decompositions.md)의 정규 방정식이 됩니다.

### 유한 차분으로 확인하기

**유한 차분**(finite difference)은 함숫값만으로 도함수를 어림합니다. **전진 차분**(forward difference)은 정의의 분수에 작은 $h$를 넣은 것입니다. **중앙 차분**(central difference)은 양쪽을 봅니다.

$$
f'(x) \approx \frac{f(x + h) - f(x - h)}{2h}
$$

매끄러운 함수에서는 중앙 차분이 훨씬 정확합니다. 참 도함수가 12인 $x = 2$의 $f(x) = x^3$에서, 정확한 산술로 계산하면 전진 차분은 $12 + 6h + h^2$이고 중앙 차분은 $12 + h^2$입니다.

$h$는 작을수록 좋은 것이 아닙니다. 컴퓨터는 유효 숫자를 약 16자리만 보관하므로, $f(x + h)$와 $f(x)$가 거의 같아지면 그 차는 대부분 반올림 오차입니다. 적당한 $h$를 고릅니다. 자세한 내용은 03-10 수치 안정성에서 다룹니다.

## 단계별 설명

00-03의 두 점 $(1, 0)$과 $(3, 2)$를 가지고 $w = 0$, $b = 0$에서 시작합니다.

**1. 오차.** $e_1 = 0 - 0 = 0$, $e_2 = 0 - 2 = -2$입니다. 손실은 $(0 + 4) / 2 = 2$입니다.

**2. 기울기.**

| 편도함수 | 계산 | 값 |
|---|---|---|
| $\partial \mathcal{L} / \partial w$ | $\frac{2}{2} (0 \times 1 + (-2) \times 3)$ | −6 |
| $\partial \mathcal{L} / \partial b$ | $\frac{2}{2} (0 + (-2))$ | −2 |

**3. 뜻.** 둘 다 음수이므로 $w$나 $b$를 조금 키우면 손실이 줄어듭니다.

**4. 한 걸음.** $\eta = 0.1$이면 $w = 0 - 0.1 \times (-6) = 0.6$, $b = 0 - 0.1 \times (-2) = 0.2$입니다. 새 손실은 0.32입니다.

## 기본 원리부터 구현하기

아래 내용을 `derivatives.py`로 저장합니다. 함수 `numerical_gradient`는 함수 자체만 있으면 되므로, 손으로 유도한 공식을 확인하는 데 쓸 수 있습니다.

```python
import math


def forward(f, x, h):
    return (f(x + h) - f(x)) / h


def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)


def cube(x):
    return x * x * x


# x의 세제곱의 2에서의 참 도함수는 12입니다
for h in [0.1, 0.01, 0.001]:
    print("h", h, "forward", round(forward(cube, 2.0, h), 6),
          "central", round(central(cube, 2.0, h), 6))
print("h 1e-15 forward", round(forward(cube, 2.0, 1e-15), 2))


def numerical_gradient(f, point, h=1e-5):
    gradient = []
    for j in range(len(point)):
        up = list(point)
        down = list(point)
        up[j] = up[j] + h
        down[j] = down[j] - h  # 좌표 j만 바뀝니다
        gradient.append((f(up) - f(down)) / (2 * h))
    return gradient


def close(u, v):
    return all(math.isclose(a, b, abs_tol=1e-6) for a, b in zip(u, v))


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]  # + 0.0은 -0.0을 0.0으로 바꿉니다


def fourth_power(x):
    return (2 * x + 1) ** 4


# 변수 하나의 규칙을 x = 1에서 확인합니다
checks = [
    ("chain rule", fourth_power, 216.0),
    ("exp", math.exp, math.e),
    ("log", math.log, 1.0),
]
for name, f, by_formula in checks:
    estimate = central(f, 1.0, 1e-5)
    print(name, round(estimate, 4), math.isclose(estimate, by_formula, rel_tol=1e-6))


def bowl(x):
    return x[0] ** 2 + 3 * x[1] ** 2


point = [1.0, 1.0]
gradient = [2 * point[0], 6 * point[1]]
print("gradient", gradient, "check", close(gradient, numerical_gradient(bowl, point)))

# 길이가 1인 여러 방향의 변화율
length = math.hypot(gradient[0], gradient[1])
directions = {
    "east": [1.0, 0.0],
    "north": [0.0, 1.0],
    "along gradient": [gradient[0] / length, gradient[1] / length],
    "against gradient": [-gradient[0] / length, -gradient[1] / length],
    "right angle": [-gradient[1] / length, gradient[0] / length],
}
for name, u in directions.items():
    slope = gradient[0] * u[0] + gradient[1] * u[1]
    print(name, round(slope, 4) + 0.0)

# 00-03장의 직선
examples = [(1.0, 0.0), (3.0, 2.0)]


def loss(theta):
    w, b = theta
    return sum((w * x + b - y) ** 2 for x, y in examples) / len(examples)


def loss_gradient(theta):
    w, b = theta
    errors = [w * x + b - y for x, y in examples]
    slope_w = 2 * sum(e * x for e, (x, y) in zip(errors, examples)) / len(examples)
    slope_b = 2 * sum(errors) / len(examples)
    return [slope_w, slope_b]


theta = [0.0, 0.0]
for step in range(2):
    g = loss_gradient(theta)
    print("theta", rounded(theta), "loss", round(loss(theta), 4),
          "gradient", rounded(g),
          "check", close(g, numerical_gradient(loss, theta)))
    theta = [t - 0.1 * g_j for t, g_j in zip(theta, g)]
```

**예상 출력**

```text
h 0.1 forward 12.61 central 12.01
h 0.01 forward 12.0601 central 12.0001
h 0.001 forward 12.006001 central 12.000001
h 1e-15 forward 10.66
chain rule 216.0 True
exp 2.7183 True
log 1.0 True
gradient [2.0, 6.0] check True
east 2.0
north 6.0
along gradient 6.3246
against gradient -6.3246
right angle 0.0
theta [0.0, 0.0] loss 2.0 gradient [-6.0, -2.0] check True
theta [0.6, 0.2] loss 0.32 gradient [0.8, 0.8] check True
```

이 프로그램에는 처음 보는 Python 문법이 있을 수 있습니다.

| 코드 | 뜻 |
|---|---|
| `forward(cube, 2.0, h)` | 함수를 다른 함수에 넘기면, 그 함수 안에서 `f`라는 이름으로 호출함 |
| `h=1e-5` | 호출할 때 `h`를 주지 않으면 쓰는 값. `1e-5`는 $10^{-5}$ |
| `list(point)` | 리스트의 복사본 |
| `[... for value in values]` | 반복문으로 만드는 리스트 |
| `zip(u, v)` | 두 리스트를 나란히 훑음 |
| `all(...)` | 모든 항목이 참이면 참 |
| `sum(...)` | 모든 항목을 더함 |
| `directions.items()` | 표 `directions`의 (이름, 값) 쌍 |
| `abs(x)` | 절댓값 |

`h 1e-15` 줄은 참값 12 대신 10.66을 출력합니다. 반올림 오차가 결과를 지배한 것입니다.

몇 점에서의 확인은 틀린 공식을 찾아낼 수 있습니다. 공식이 모든 곳에서 맞다는 증명은 아닙니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 연쇄 법칙의 결과가 상수 배만큼 작음 | 안쪽 도함수를 빠뜨림 | 바깥 도함수에 안쪽 도함수를 곱합니다 |
| 경사 하강법 중에 손실이 커짐 | 기울기 방향으로 움직였거나 학습률이 너무 큼 | 기울기를 빼고, 더 작은 $\eta$를 씁니다 |
| 아주 작은 $h$에서 수치 확인이 실패함 | 반올림 오차가 지배함 | 적당한 $h$를 씁니다. 1 근처의 값이면 $10^{-5}$ 정도입니다 |
| 편도함수 하나를 구할 때 다른 변수도 바뀜 | 고정하지 않음 | 한 번에 좌표 하나만 바꿉니다 |
| 도함수가 0이니 "최솟값을 찾았다"고 읽음 | 최댓값과 다른 평평한 점도 0임 | 근처의 값을 확인합니다 |
| 꺾인 점에서 확인이 통과하지만 도함수는 없음 | 중앙 차분은 양쪽을 평균함 | 전진 차분과 후진 차분을 비교합니다 |

## 요약

- 도함수는 한 점에서의 변화율입니다. $f(x + h) \approx f(x) + f'(x) h$입니다.
- 연쇄 법칙은 합성을 따라 변화율을 곱합니다.
- 편도함수는 변수 하나만 바꾸고 나머지를 고정합니다. 기울기는 편도함수를 모은 것입니다.
- 기울기는 가장 가파른 증가 방향을 가리키며, 경사 하강법은 그 반대로 움직입니다.
- 중앙 유한 차분은 도함수 공식을 확인합니다. $h$가 너무 작으면 반올림 오차가 생깁니다.

## 연습 문제

1. ★ $3x^2 - 4x + 5$를 미분하고 $x = 2$에서의 값을 구하십시오.
2. ★ $f(x_1, x_2) = x_1^2 x_2 + x_2^3$의 두 편도함수를 구하십시오.
3. ★★ $(x^2 + 1)^3$에 연쇄 법칙을 적용하고 $x = 1$에서의 값을 구하십시오.
4. ★★ $f(\mathbf{x}) = \mathbf{a}^\top \mathbf{x}$의 기울기는 무엇입니까? $f(\mathbf{x}) = \mathbf{x}^\top \mathbf{x}$의 기울기는 무엇입니까?
5. ★★ $f(x_1, x_2) = x_1^2 + 3 x_2^2$에서, $(1, 1)^\top$부터 $\eta = 0.1$로 경사 하강 한 걸음, $\eta = 0.5$로 한 걸음을 각각 가 보고 $f$의 값을 비교하십시오.
6. ★★★ 절댓값 $\lvert x \rvert$는 0에서 도함수가 없습니다. `derivatives.py`에서 0에서의 전진 차분을 $h = 0.001$과 $h = -0.001$로, 중앙 차분을 $h = 0.001$로 계산하고 결과를 설명하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

도함수는 $6x - 4$이며 $x = 2$에서 8입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$\partial f / \partial x_1 = 2 x_1 x_2$, $\partial f / \partial x_2 = x_1^2 + 3 x_2^2$입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

도함수는 $3 (x^2 + 1)^2 \times 2x$입니다. $x = 1$에서 $3 \times 4 \times 2 = 24$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$\mathbf{a}^\top \mathbf{x} = \sum_j a_j x_j$이므로 $x_j$에 대한 편도함수는 $a_j$이고 기울기는 $\mathbf{a}$입니다. $\mathbf{x}^\top \mathbf{x} = \sum_j x_j^2$의 편도함수는 $2 x_j$이므로 기울기는 $2\mathbf{x}$입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

기울기는 $(2, 6)^\top$이고 $f(1, 1) = 4$입니다. $\eta = 0.1$이면 새 점은 $(0.8, 0.4)^\top$이고 $f = 0.64 + 0.48 = 1.12$입니다. $\eta = 0.5$이면 $(0, -2)^\top$이고 $f = 12$입니다. 걸음이 너무 커서 둘째 방향에서 지나쳤습니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

`derivatives.py`의 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
print(forward(abs, 0.0, 0.001))
print(forward(abs, 0.0, -0.001))
print(central(abs, 0.0, 0.001))
```

**예상 출력**

```text
1.0
-1.0
0.0
```

오른쪽에서 본 변화율은 1, 왼쪽에서 본 것은 −1입니다. 서로 다르므로 도함수가 하나로 정해지지 않습니다. 중앙 차분은 둘을 평균해 0을 내놓으므로 문제를 가립니다.

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 극한으로서의 도함수와 합, 곱, 연쇄 법칙(Sec. 5.1), 편도함수, 행벡터로 쓴 기울기, 다변수 연쇄 법칙(Sec. 5.2), 음의 기울기 방향의 경사 하강법과 걸음 크기의 영향(Sec. 7.1). 무료 PDF, 2024-01-15 초안.
- NIST. (2026). *Digital library of mathematical functions* (Release 1.2.9, Sec. 4.7). National Institute of Standards and Technology. https://dlmf.nist.gov/4.7 (accessed 2026-12-22; [archived copy of Release 1.2.8](https://web.archive.org/web/20261215152825/https://dlmf.nist.gov/4.7))
  - Supports: 자연로그와 지수함수의 도함수(Eqs. 4.7.1, 4.7.7).

## 관련 장

- [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)
- [03-01 표기법과 함수](01-notation-and-functions.md)
- [03-03 행렬 분해](03-matrix-decompositions.md)
- [03-06 다변수 미적분](06-multivariable-calculus.md)
- 03-10 수치 안정성
- 03-11 최적화

[← 03-04 텐서](04-tensors.md) · [03부](README.md) · [03-06 다변수 미적분 →](06-multivariable-calculus.md)
