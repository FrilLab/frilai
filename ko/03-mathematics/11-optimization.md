# 최적화

**한국어** · [English](../../en/03-mathematics/11-optimization.md)

[← 03-10 수치 안정성](10-numerical-stability.md) · [03부](README.md) · 04-01 데이터 수집 →

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 함수가 볼록, 매끄러움(smooth), 강볼록이라는 것이 무엇인지 말하기
- 간단한 이차함수에서 학습률을 보고 경사 하강법이 수렴할지 발산할지 예측하기
- 경사 하강법, 모멘텀, 확률적 경사 하강법(stochastic gradient descent, SGD)을 Python 표준 라이브러리로 구현하기
- 수렴에 관한 주장을 그 가정과 함께 읽기

## 선수 지식

- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)

이 장은 [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)에서 맞춘 직선으로 돌아갑니다. 코드는 [02-01](../02-programming/01-python-basics.md)과 [02-02](../02-programming/02-python-data-structures.md)의 Python을 사용합니다. 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)의 준비 절차를 따릅니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 몇 초 안에 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램은 Python 3.10 이상에서 실행됩니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다. 이 절차는 3.12–3.14 버전을 설치합니다.

## 동기와 직관

**최적화**(optimization)는 함수가 가장 작아지는 입력을 찾는 일입니다. 모델의 학습은 최적화입니다. 입력은 매개변수의 목록이고 함수는 손실입니다.

[00-03](../00-orientation/03-first-learning-algorithm.md)에서는 학습률 0.1의 경사 하강법이 가장 좋은 직선을 찾았습니다. 0.2였다면 더 빨랐겠습니까? 완전히 실패했을 것입니다. 이 장에서는 그 경계가 어디에 있고 무엇에 따라 정해지는지 봅니다.

골짜기에 놓인 공을 떠올려 봅니다. 골짜기가 그릇 하나 모양이면 내리막을 따라가면 바닥에 닿습니다. 움푹한 곳이 여럿이면 어디에서 출발했느냐에 따라 도착하는 곳이 달라집니다. 그릇이 한 방향으로는 아주 좁고 다른 방향으로는 아주 평평하면, 짧은 걸음은 안전하지만 느립니다.

## 핵심 용어

- 볼록 함수(convex function)
- 매끄러움(smoothness)
- 강볼록성(strong convexity)
- 수렴(convergence)
- 확률적 경사 하강법(stochastic gradient descent, SGD)
- 미니배치(minibatch)
- 모멘텀(momentum)

## 개념과 정의

벡터 $\mathbf{x}$의 함수 $f$를 최소화하려고 합니다. $f$가 가장 작은 점을 $\mathbf{x}^{\ast}$라고 씁니다. **경사 하강법**([03-05](05-derivatives-and-gradients.md))은 학습률(보폭) $\gamma > 0$으로 다음을 반복합니다.

$$
\mathbf{x}_{t+1} = \mathbf{x}_t - \gamma \nabla f(\mathbf{x}_t)
$$

말로 하면, 다음 점은 지금 점에서 보폭 곱하기 기울기를 뺀 것입니다. 수 $\gamma$는 00-03의 $\eta$와 같은 역할입니다.

> **정의 (Definition): 수렴**
> 점들의 나열이 $\mathbf{x}^{\ast}$에 **수렴**한다(converge)는 것은 $\mathbf{x}^{\ast}$까지의 거리가 원하는 만큼 작아지고 그대로 유지된다는 뜻입니다. 여기서 **발산**한다(diverge)는 것은 끝없이 멀어진다는 뜻입니다.

> **정의 (Definition): 볼록 함수**
> 모든 점 $\mathbf{x}$, $\mathbf{y}$와 0과 1 사이의 모든 $s$에 대해 $f(s \mathbf{x} + (1 - s) \mathbf{y}) \le s f(\mathbf{x}) + (1 - s) f(\mathbf{y})$이면 $f$는 **볼록**(convex)합니다(Boyd and Vandenberghe, 2004, Sec. 3.1.1; Garrigos and Gower, 2024, Def. 2.7).

말로 하면, 그래프 위의 두 점을 잇는 직선은 그래프 아래로 내려가지 않습니다. 볼록 문제에서는 모든 극솟점이 전체의 최솟점입니다(Boyd and Vandenberghe, 2004, Sec. 4.2.2). 볼록 함수라도 최솟점이 여럿이거나 없을 수 있습니다.

> **정의 (Definition): 매끄러움과 강볼록성**
> 미분 가능한 $f$가 모든 $\mathbf{x}$, $\mathbf{y}$에 대해 $\lVert \nabla f(\mathbf{x}) - \nabla f(\mathbf{y}) \rVert \le L \lVert \mathbf{x} - \mathbf{y} \rVert$를 만족하면 **$L$-매끄럽다**($L$-smooth)고 합니다. $\mu > 0$에 대해 $f(\mathbf{x}) - \frac{\mu}{2} \lVert \mathbf{x} \rVert^2$이 볼록하면 **$\mu$-강볼록**($\mu$-strongly convex)입니다(Garrigos and Gower, 2024, Def. 2.24, Lemma 2.12).

말로 하면, 매끄럽다는 것은 기울기가 $L$보다 빠르게 변할 수 없다는 뜻이고, 강볼록하다는 것은 함수가 곡률 $\mu$인 그릇만큼은 위로 휜다는 뜻입니다. 이계도함수가 있는 일변수 함수라면 $\mu \le f''(x) \le L$입니다. 변수가 여럿이면 이계 편도함수가 행렬을 이루는데 이를 **헤세 행렬**(Hessian)이라고 하며, 그 고윳값([03-03](03-matrix-decompositions.md))이 $\mu$와 $L$ 사이에 있습니다(Boyd and Vandenberghe, 2004, Sec. 9.1.2; Garrigos and Gower, 2024, Lemmas 2.15, 2.26).

> **단순화 (Simplification):** 헤세 행렬은 곡률을 모은 표로만 사용합니다. 자세한 내용은 03-06 다변수 미적분에서 다룹니다.

비 $L / \mu$는 문제의 **조건수**([03-10](10-numerical-stability.md))입니다. 비가 크면 길고 좁은 골짜기입니다(Goodfellow et al., 2016, Sec. 4.3.1).

## 수학적 기초

### 변수 하나: 보폭에 한계가 있는 이유

$a > 0$인 $f(x) = \frac{a}{2} x^2$을 생각합니다. 기울기는 $a x$이므로 한 걸음은 다음과 같습니다.

$$
x_{t+1} = x_t - \gamma a x_t = (1 - \gamma a) x_t
$$

말로 하면, 걸음마다 최솟점까지의 거리에 같은 인수가 곱해집니다. 어느 곳에서 출발하든 점들이 0에 수렴하는 것은 정확히 $\lvert 1 - \gamma a \rvert < 1$, 곧 $0 < \gamma < 2 / a$일 때입니다.

| 보폭 | 인수 $1 - \gamma a$ | 움직임 |
|---|---|---|
| $\gamma < 1 / a$ | 0과 1 사이 | 한쪽에서 다가감 |
| $\gamma = 1 / a$ | 0 | 한 걸음에 도착 |
| $1 / a < \gamma < 2 / a$ | −1과 0 사이 | 최솟점을 넘어 오가지만 가까워짐 |
| $\gamma = 2 / a$ | −1 | 끝없이 오감 |
| $\gamma > 2 / a$ | −1 미만 | 발산 |

헤세 행렬이 양수 곡률인 여러 변수의 이차함수는 이런 방향들로 나뉘며, 고윳값마다 방향이 하나씩 있습니다. 모든 방향이 수렴해야 하므로 가장 큰 고윳값 $L$이 한계 $\gamma < 2 / L$을 정합니다. 가장 작은 고윳값 $\mu$의 방향이 가장 느립니다. 이 정확한 규칙은 **이차**함수에 대한 것입니다.

### 경사 하강법의 두 수렴 정리

더 일반적인 함수에도 명시한 가정 아래에서 보장이 있습니다. 둘 다 $f$가 $L$-매끄럽고, 최솟점 $\mathbf{x}^{\ast}$가 존재하며, $0 < \gamma \le 1 / L$이어야 합니다(Garrigos and Gower, 2024, Theorems 3.4, 3.6).

$f$가 **볼록**하면 다음이 성립합니다.

$$
f(\mathbf{x}_t) - f(\mathbf{x}^{\ast}) \le \frac{\lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2}{2 \gamma t}
$$

말로 하면, 최솟값을 넘는 부분은 적어도 $1 / t$만큼 빠르게 줄어듭니다.

$f$가 **$\mu$-강볼록**이기도 하면 다음이 성립합니다.

$$
\lVert \mathbf{x}_t - \mathbf{x}^{\ast} \rVert^2 \le (1 - \gamma \mu)^t \lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2
$$

말로 하면, 거리의 제곱은 걸음마다 적어도 같은 비율로 줄어듭니다.

이것들은 **충분** 조건입니다. 이차함수에서 $2 / L$까지 되는 것처럼, $1 / L$보다 큰 보폭도 동작할 수 있습니다. 볼록성이 없으면 경사 하강법은 극솟점이나 다른 평평한 점에서 멈출 수 있고, 이 두 한계는 적용되지 않습니다.

### 00-03의 손실

학습 데이터는 $(1, 0)$과 $(3, 2)$입니다. 손실은 $\hat{y} = wx + b$의 평균 제곱 오차입니다. 이는 $(w, b)$의 이차함수이며 헤세 행렬이 상수입니다.

$$
\mathbf{H} = \begin{bmatrix}
10 & 4 \\
4 & 2
\end{bmatrix}
$$

말로 하면, 손실은 한 방향으로는 크게 휘고 다른 방향으로는 약하게 휩니다. 고윳값은 $L \approx 11.66$, $\mu \approx 0.343$이고 조건수는 약 34입니다. 따라서 경계는 $2 / L \approx 0.172$입니다. 00-03의 학습률 0.1은 $1 / L \approx 0.086$보다 크지만 경계 안에 있습니다. 0.2는 밖에 있습니다.

### 확률적 경사 하강법

학습 손실은 예시 $n$개의 평균 $f = \frac{1}{n} \sum_{i=1}^{n} f_i$입니다. 전체 기울기는 한 걸음마다 $n$개를 모두 읽습니다. **확률적 경사 하강법**은 예시 $i$를 무작위로 골라 그 기울기만 사용합니다.

$$
\mathbf{x}_{t+1} = \mathbf{x}_t - \gamma_t \nabla f_i(\mathbf{x}_t)
$$

말로 하면, 무작위로 고른 예시 하나의 기울기 반대 방향으로 걷습니다. $i$의 선택에 대해 평균을 내면 이 기울기는 전체 기울기와 같지만, 한 걸음은 다른 곳을 향할 수 있습니다. 한 번에 예시 몇 개, 곧 **미니배치**(minibatch)를 사용하면 잡음이 줄어듭니다(Goodfellow et al., 2016, Sec. 8.3.1).

보장도 그에 맞게 달라집니다. 각 $f_i$가 볼록하고 $L_i$-매끄러우며, $L_{\max}$가 가장 큰 $L_i$이고, $f$가 $\mu$-강볼록이며, 걸음마다 $i$를 균등하고 독립적으로 고르고, 보폭이 $0 < \gamma < 1 / (2 L_{\max})$인 상수라고 가정합니다. 그러면 다음이 성립합니다(Garrigos and Gower, 2024, Theorem 5.8).

$$
\mathbb{E} \lVert \mathbf{x}_t - \mathbf{x}^{\ast} \rVert^2 \le (1 - \gamma \mu)^t \lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2 + \frac{2 \gamma}{\mu} \sigma^2
$$

여기서 $\sigma^2$은 $\lVert \nabla f_i(\mathbf{x}^{\ast}) \rVert^2$의 평균입니다. 말로 하면, 무작위 선택에 대해 평균을 내면 오차는 걸음을 늘려도 없어지지 않는 바닥값까지 줄어듭니다. $\gamma$가 작을수록 바닥값이 낮아지지만 다가가는 속도는 느려집니다. 모든 예시가 $\mathbf{x}^{\ast}$에서 정확히 맞으면 $\sigma = 0$이고 바닥값이 없습니다.

잡음이 있는 데이터에서 더 나아가려면 보폭을 시간에 따라 줄일 수 있습니다. $f$에 대한 추가 가정 아래의 고전적인 충분 조건은, 보폭 $\gamma_t$의 합은 무한대이고 제곱의 합은 유한한 것입니다(Goodfellow et al., 2016, Eqs. 8.12, 8.13).

### 모멘텀

**모멘텀**(momentum)은 지난 기울기를 모으는 속도 $\mathbf{v}$를 유지합니다(Goodfellow et al., 2016, Sec. 8.3.2, Eqs. 8.15, 8.16).

$$
\mathbf{v} \leftarrow \beta \mathbf{v} - \gamma \nabla f(\mathbf{x})
\qquad
\mathbf{x} \leftarrow \mathbf{x} + \mathbf{v}
$$

말로 하면, 지난 움직임의 비율 $\beta$(0 이상 1 미만)를 유지하고 새 기울기 걸음을 더합니다. $\beta = 0$이면 경사 하강법입니다. 좁은 골짜기에서는 이어지는 기울기의 오가는 성분은 일부 상쇄되고 골짜기를 따르는 성분은 쌓입니다.

> **단순화 (Simplification):** 모멘텀의 수렴 정리는 다루지 않습니다. 위의 정리들은 모멘텀에 적용되지 않으며, 자체 가정과 매개변수 규칙을 갖춘 결과는 Garrigos and Gower(2024, Ch. 7)에 있습니다.

## 단계별 설명

$\gamma = 0.1$일 때 00-03 손실의 가장 빠른 방향과 가장 느린 방향을 따라갑니다.

**1. 인수.** $1 - 0.1 \times 11.66 = -0.166$이고 $1 - 0.1 \times 0.343 = 0.966$입니다.

**2. 빠른 방향.** 거리에 −0.166이 곱해집니다. 부호가 바뀌며 몇 걸음 안에 거의 사라집니다.

**3. 느린 방향.** 거리에 0.966이 곱해집니다. 50걸음 뒤에도 약 $0.966^{50} \approx 0.18$이 남습니다.

**4. 의미.** 학습에 걸리는 시간은 느린 방향이 정합니다.

**5. $\gamma = 0.2$이면** 빠른 인수가 $1 - 0.2 \times 11.66 = -1.33$입니다. 그 방향의 거리가 걸음마다 3분의 1씩 커집니다.

## 기본 원리부터 구현하기

아래 네 블록을 순서대로 `optimization.py` 한 파일에 저장합니다. 첫 블록은 00-03 데이터에서 여러 학습률로 경사 하강법을 실행하고, 한 실행을 강볼록성의 한계와 비교합니다.

```python
import math

# 00-03장의 두 점
train = [(1.0, 0.0), (3.0, 2.0)]


def loss(w, b, examples):
    total = 0.0
    for x, y in examples:
        error = w * x + b - y
        total = total + error * error
    return total / len(examples)


def gradient(w, b, examples):
    total_w = 0.0
    total_b = 0.0
    for x, y in examples:
        error = w * x + b - y
        total_w = total_w + 2.0 * error * x
        total_b = total_b + 2.0 * error
    return total_w / len(examples), total_b / len(examples)


def curvatures(examples):
    n = len(examples)
    a = 0.0  # w에 대한 이계도함수
    c = 0.0  # 혼합 이계도함수
    for x, y in examples:
        a = a + 2.0 * x * x / n
        c = c + 2.0 * x / n
    d = 2.0  # b에 대한 이계도함수
    middle = (a + d) / 2
    half = math.sqrt((a - d) * (a - d) / 4 + c * c)
    return middle - half, middle + half


def gradient_descent(examples, rate, steps, beta=0.0):
    w = 0.0
    b = 0.0
    vw = 0.0  # 모멘텀이 쓰는 속도
    vb = 0.0
    history = [loss(w, b, examples)]
    for step in range(steps):
        gw, gb = gradient(w, b, examples)
        vw = beta * vw - rate * gw
        vb = beta * vb - rate * gb
        w = w + vw
        b = b + vb
        history.append(loss(w, b, examples))
    return w, b, history


mu, smoothness = curvatures(train)
print("mu", round(mu, 4), "L", round(smoothness, 4))
print("condition number", round(smoothness / mu, 2))
print("1/L", round(1 / smoothness, 4), "2/L", round(2 / smoothness, 4))

for rate in [0.01, 0.08, 0.1, 0.17, 0.2]:
    w, b, history = gradient_descent(train, rate, 50)
    print(f"rate {rate}: loss after 1, 10, 50 steps:",
          f"{history[1]:.2e} {history[10]:.2e} {history[50]:.2e}")

# 강볼록이고 매끄러운 함수의 한계와 비교합니다. 학습률 <= 1/L
for steps in [10, 50, 500]:
    w, b, history = gradient_descent(train, 0.08, steps)
    squared = (w - 1.0) * (w - 1.0) + (b + 1.0) * (b + 1.0)
    bound = (1 - 0.08 * mu) ** steps * 2.0  # 2.0: 출발점에서의 거리의 제곱
    print(f"steps {steps}: squared distance {squared:.2e} bound {bound:.2e}")
```

**예상 출력**

```text
mu 0.3431 L 11.6569
condition number 33.97
1/L 0.0858 2/L 0.1716
rate 0.01: loss after 1, 10, 50 steps: 1.62e+00 4.17e-01 2.08e-01
rate 0.08: loss after 1, 10, 50 steps: 2.85e-01 1.68e-01 1.81e-02
rate 0.1: loss after 1, 10, 50 steps: 3.20e-01 1.46e-01 8.92e-03
rate 0.17: loss after 1, 10, 50 steps: 1.90e+00 1.27e+00 2.69e-01
rate 0.2: loss after 1, 10, 50 steps: 3.28e+00 5.23e+02 4.59e+12
steps 10: squared distance 9.78e-01 bound 1.51e+00
steps 50: squared distance 1.06e-01 bound 4.97e-01
steps 500: squared distance 1.39e-12 bound 1.81e-06
```

- 0.17까지는 손실이 줄어듭니다. 0.17에서는 빠른 인수가 −1에 가까워 천천히 줄어듭니다.
- 0.2에서는 손실이 커집니다. 첫 값 3.28은 00-03의 연습 문제 4에서 구한 값입니다. 반복을 충분히 오래 계속하면 수가 오버플로가 납니다([03-10](10-numerical-stability.md)).
- $1 / L$ 이하인 학습률 0.08에서는 거리의 제곱이 한계 아래에 있습니다. 한계는 흔히 실제 값과 크게 차이 납니다.

둘째 블록은 볼록하지 않은 함수 $x^4 - 3x^2 + x$를 보여 줍니다.

<!-- ci: continues -->
```python
# 볼록하지 않은 함수: 출발점이 도착점을 정합니다
def wavy(x):
    return x * x * x * x - 3 * x * x + x


def wavy_slope(x):
    return 4 * x * x * x - 6 * x + 1


for start in [-2.0, 2.0]:
    x = start
    for step in range(200):
        x = x - 0.02 * wavy_slope(x)
    print("start", start, "end", round(x, 4), "value", round(wavy(x), 4))
```

**예상 출력**

```text
start -2.0 end -1.3008 value -3.5139
start 2.0 end 1.1309 value -1.0702
```

두 실행 모두 기울어진 정도가 0인 곳에서 멈추지만 점이 다릅니다. 첫 번째만 더 낮은 값을 가집니다. 두 번째는 극솟점입니다.

셋째 블록은 모멘텀을 더합니다.

<!-- ci: continues -->
```python
# 같은 학습률에서 모멘텀과 경사 하강법 비교
for beta in [0.0, 0.5, 0.7]:
    w, b, history = gradient_descent(train, 0.08, 500, beta)
    first = None
    for step, value in enumerate(history):
        if value < 1e-6:
            first = step
            break
    print("beta", beta, "first step with loss below 1e-6:", first)
```

**예상 출력**

```text
beta 0.0 first step with loss below 1e-6: 227
beta 0.5 first step with loss below 1e-6: 106
beta 0.7 first step with loss below 1e-6: 46
```

여기서는 모멘텀이 더 적은 걸음을 필요로 합니다. 이는 이 함수와 이 $\beta$ 값에 대한 관찰이며 일반적인 약속이 아닙니다. $\beta$나 보폭이 나쁘면 모멘텀이 더 느리거나 불안정해질 수 있습니다.

마지막 블록은 SGD를 실행합니다. `random.seed`로 순서를 고정하고, 예시를 고를 때 `random.random()`만 사용합니다. Python은 이후 버전에서도 같은 seed에 대해 `random()`이 같은 순서를 내는 것을 보장합니다(Python Software Foundation, n.d.). 둘째 데이터는 00-03 연습 문제 6의 학습 점 네 개이며 한 직선 위에 있지 않습니다.

<!-- ci: continues -->
```python
import random

noisy = [(0.0, 1.0), (1.0, 3.0), (2.0, 4.0), (3.0, 6.0)]  # 한 직선 위에 있지 않습니다
best_w, best_b = 1.6, 1.1  # 네 점의 최소제곱 직선


def sgd(examples, rate, steps, decay=0.0, seed=0):
    random.seed(seed)
    w = 0.0
    b = 0.0
    for t in range(steps):
        i = int(random.random() * len(examples))  # 무작위로 예시 하나
        gw, gb = gradient(w, b, [examples[i]])
        step_size = rate / (1 + decay * t)
        w = w - step_size * gw
        b = b - step_size * gb
    return w, b


def distance(w, b, target_w, target_b):
    return math.sqrt((w - target_w) * (w - target_w) + (b - target_b) * (b - target_b))


print("first five indices", end="")
random.seed(0)
for k in range(5):
    print("", int(random.random() * 4), end="")
print()

for name, examples, target in [("exact fit", train, (1.0, -1.0)),
                               ("noisy", noisy, (best_w, best_b))]:
    for steps in [200, 2000, 20000]:
        w, b = sgd(examples, 0.02, steps)
        print(name, "steps", steps, f"distance {distance(w, b, *target):.1e}")

for steps in [200, 2000, 20000]:
    w, b = sgd(noisy, 0.02, steps, decay=0.01)
    print("noisy, decaying rate, steps", steps,
          f"distance {distance(w, b, best_w, best_b):.1e}")
```

**예상 출력**

```text
first five indices 3 3 1 1 2
exact fit steps 200 distance 3.5e-01
exact fit steps 2000 distance 1.3e-06
exact fit steps 20000 distance 2.4e-15
noisy steps 200 distance 3.4e-02
noisy steps 2000 distance 6.7e-03
noisy steps 20000 distance 6.0e-02
noisy, decaying rate, steps 200 distance 1.3e-01
noisy, decaying rate, steps 2000 distance 1.2e-02
noisy, decaying rate, steps 20000 distance 4.4e-03
```

- 정확히 맞는 데이터는 $\sigma = 0$이므로 상수 학습률의 SGD가 답에 계속 다가갑니다.
- 잡음이 있는 데이터에서 상수 학습률로는 걸음을 늘려도 점이 확실히 더 가까워지지 않습니다. 답 주변의 영역 안에서 계속 움직입니다.
- 학습률을 줄여 가면, 이 실행에서는 걸음이 늘수록 거리가 줄어듭니다.

이는 seed 하나로 한 번씩 실행한 것입니다. 정리는 모든 무작위 선택에 대한 평균에 관한 것이므로, 한 번의 실행은 그보다 크거나 작을 수 있습니다.

이 프로그램에는 처음 보는 Python 문법이 있을 수 있습니다.

| 코드 | 뜻 |
|---|---|
| `beta=0.0` | 호출할 때 값을 주지 않으면 쓰는 값 |
| `history.append(...)` | 리스트 끝에 항목 추가 |
| `enumerate(history)` | 항목을 위치와 함께 차례로 훑기 |
| `random.random()` | 0 이상 1 미만의 수 |
| `int(... * len(examples))` | 소수 부분을 버려 인덱스 만들기 |
| `*target` | `target`의 항목을 각각의 인자로 넘기기 |
| `end=""` | `print`가 줄을 바꾸지 않음 |

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 손실이 커지거나 `inf`, `nan`이 됨 | 보폭이 너무 큼 | 줄이기. 10배 작은 값 시험 |
| 학습이 매우 느림 | 보폭이 너무 작거나 나쁜 조건의 문제 | 더 큰 보폭, 입력의 크기 조정, 모멘텀 시험 |
| SGD 손실이 더 줄지 않고 흔들림 | 상수 보폭의 잡음 바닥값 | 보폭을 점점 줄이거나 미니배치를 키우기 |
| 두 실행의 결과가 다름 | seed를 고정하지 않았거나 출발점이 다름 | seed를 정하고 기록 |
| "경사 하강법은 전체 최솟값을 찾는다"는 생각 | 볼록성을 말없이 가정함 | 함수가 볼록한지 밝히기 |
| 정리가 어긋난 것처럼 보임 | 가정이 성립하지 않거나, 평균의 한계를 한 번의 실행과 비교 | 가정을 하나씩 확인 |

## 요약

- 볼록하면 모든 극솟점이 전체 최솟점입니다. 매끄러움은 기울기의 변화 속도를 제한하고, 강볼록성은 최소한의 곡률을 보장합니다.
- 이차함수에서 경사 하강법은 (모든 곡률이 양수일 때) 정확히 $0 < \gamma < 2 / L$이면 수렴합니다.
- 조건수 $L / \mu$는 진행이 느린 이유를 설명합니다.
- SGD는 무작위 예시를 사용합니다. 상수 보폭과 잡음 있는 데이터에서는 최솟점 근처까지만 갑니다.
- 모멘텀은 지난 걸음을 다시 사용하며, 이 예에서는 도움이 되었습니다.
- 수렴 주장의 가치는 그 가정에 달려 있습니다.

## 연습 문제

1. ★ 다음 일변수 함수 중 볼록한 것은 무엇입니까? $x^2$, $\lvert x \rvert$, $-x^2$, $x^4 - 3x^2 + x$
2. ★★ $f(x) = 2x^2$에서 $\gamma$가 0.1, 0.25, 0.5, 0.6일 때 경사 하강법은 각각 어떻게 움직입니까?
3. ★★ 학습 점 $(0, 1)$, $(1, 3)$, $(2, 4)$, $(3, 6)$에서 평균 제곱 오차의 헤세 행렬은 행이 $(7, 3)$과 $(3, 2)$입니다. $L$, $\mu$, 그리고 경사 하강법이 수렴하는 학습률의 상한을 구하십시오.
4. ★★ 00-03 데이터에서 $(w, b) = (0, 0)$부터 $\gamma = 0.08$, $\beta = 0.5$로 모멘텀 두 걸음을 손으로 계산하십시오. 속도는 0에서 시작합니다.
5. ★★ 볼록하고 $L$-매끄러운 함수에서 $\lVert \mathbf{x}_0 - \mathbf{x}^{\ast} \rVert^2 = 2$입니다. $\gamma = 0.08 \le 1 / L$일 때, 정리로 초과분이 0.01 이하임을 보장하려면 몇 걸음이 필요합니까?
6. ★★★ 잡음 있는 데이터에서 seed 0–19로 SGD를 실행해 $(1.6, 1.1)$까지 거리의 제곱의 평균을 돌려주는 함수를 `optimization.py`에 추가하십시오. 학습률 0.02와 0.005를 2000걸음과 8000걸음에서 비교하십시오. 무엇이 보입니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

$x^2$과 $\lvert x \rvert$는 볼록합니다($\lvert x \rvert$는 0에서 매끄럽지 않습니다). $-x^2$은 아래로 휩니다. $x^4 - 3x^2 + x$의 이계도함수는 $12x^2 - 6$이고 0 근처에서 음수이므로 볼록하지 않습니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

기울기가 $4x$이므로 걸음마다 $x$에 $1 - 4\gamma$가 곱해집니다. 0.6(수렴), 0(한 걸음에 도착), −1(두 점을 오감), −1.4(발산)입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

고윳값 $\lambda$는 $\lambda^2 - 9 \lambda + 5 = 0$의 해이므로 $\lambda = (9 \pm \sqrt{61}) / 2$입니다. 따라서 $L \approx 8.41$, $\mu \approx 0.59$이고 상한은 $2 / L \approx 0.24$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$(0, 0)$에서 기울기는 $(-6, -2)$이므로 $\mathbf{v} = (0.48, 0.16)$이고 점은 $(0.48, 0.16)$입니다. 여기에서 오차는 0.64와 −0.4이므로 기울기는 $(-0.56, 0.24)$입니다. 따라서 $\mathbf{v} = 0.5 (0.48, 0.16) - 0.08 (-0.56, 0.24) = (0.2848, 0.0608)$이고 점은 $(0.7648, 0.2208)$입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

한계는 $2 / (2 \times 0.08 \times t) \le 0.01$이므로 $t \ge 1250$입니다. 이는 보장이며 실제로 필요한 걸음 수는 훨씬 적을 수 있습니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

`optimization.py` 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
def mean_squared_distance(rate, steps, seeds):
    total = 0.0
    for seed in range(seeds):
        w, b = sgd(noisy, rate, steps, seed=seed)
        total = total + distance(w, b, best_w, best_b) * distance(w, b, best_w, best_b)
    return total / seeds


for rate in [0.02, 0.005]:
    for steps in [2000, 8000]:
        value = mean_squared_distance(rate, steps, 20)
        print("rate", rate, "steps", steps, f"mean squared distance {value:.1e}")
```

**예상 출력**

```text
rate 0.02 steps 2000 mean squared distance 1.2e-03
rate 0.02 steps 8000 mean squared distance 1.1e-03
rate 0.005 steps 2000 mean squared distance 4.0e-04
rate 0.005 steps 8000 mean squared distance 2.6e-04
```

학습률 0.02에서는 2000걸음에서 8000걸음으로 늘려도 거의 변하지 않습니다. 바닥값에 닿은 것입니다. 작은 학습률은 정리의 인수 $\gamma$가 시사하듯 더 낮은 오차에 이릅니다.

</details>

## 참고 문헌

- Boyd, S., and Vandenberghe, L. (2004). *Convex optimization*. Cambridge University Press. https://doi.org/10.1017/CBO9780511804441 · https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf
  - Supports: 볼록 함수의 정의와 이계 조건(Secs. 3.1.1, 3.1.4), 볼록 문제의 극솟점이 전체 최솟점이라는 것(Sec. 4.2.2), 강볼록성(Sec. 9.1.2).
- Garrigos, G., and Gower, R. M. (2024). Handbook of convergence theorems for (stochastic) gradient methods (preprint). arXiv:2301.11235v3. https://arxiv.org/abs/2301.11235v3
  - Supports: 볼록성, 강볼록성, 매끄러움(Def. 2.7, Lemmas 2.12, 2.15, 2.26, Def. 2.24), 경사 하강법 정리(Theorems 3.4, 3.6), 상수 보폭의 SGD(Theorem 5.8), 모멘텀 결과(Ch. 7).
- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html)) · https://www.deeplearningbook.org/contents/optimization.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261121041640/https://www.deeplearningbook.org/contents/optimization.html))
  - Supports: 헤세 행렬의 조건수와 느린 경사 하강법(Sec. 4.3.1), SGD, 미니배치, 줄어드는 보폭(Sec. 8.3.1), 모멘텀(Sec. 8.3.2).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: random — Generate pseudo-random numbers*. https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: 같은 seed에 대해 `random()`이 같은 순서를 계속 낸다는 것("Notes on Reproducibility" 절).

## 관련 장

- [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)
- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)
- [03-10 수치 안정성](10-numerical-stability.md)
- 05-02 선형 회귀
- 06-05 옵티마이저

[← 03-10 수치 안정성](10-numerical-stability.md) · [03부](README.md) · 04-01 데이터 수집 →
