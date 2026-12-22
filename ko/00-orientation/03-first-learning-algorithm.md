# 첫 번째 학습 알고리즘

**한국어** · [English](../../en/00-orientation/03-first-learning-algorithm.md)

[← 00-02](02-how-machines-learn.md) · [목차](README.md) · [00-04 AI의 지형 →](04-ai-landscape.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 직선 $\hat{y} = wx + b$의 예측과 평균 제곱 오차(mean squared error, MSE)를 손으로 계산하기
- 주어진 갱신 규칙(update rule)으로 경사 하강법 한 단계를 손으로 수행하기
- 유한 차분(finite difference)으로 기울기(gradient)를 확인하기
- 직선을 맞추는 경사 하강법을 Python 표준 라이브러리로 작성하고 각 줄을 설명하기
- 맞춘 직선을 00-02의 기준 모델(baseline)과 같은 평가용 데이터(held-out data)에서 비교하고, 어느 쪽이 이기든 결과를 그대로 보고하기

## 선수 지식

- [00-02 기계는 어떻게 학습하는가](02-how-machines-learn.md)

필요한 수학은 사칙연산뿐입니다. 갱신 규칙의 공식은 미적분 유도 없이 그대로 제시합니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분(추정). 프로그램은 1초보다 훨씬 짧은 시간에 실행됨 | 없음. 프로그램은 아무것도 내려받지 않음 |

[00-02](02-how-machines-learn.md#준비-터미널을-열고-python-확인하기)의 준비 과정에서 설정한 Python을 사용합니다. 같은 방법으로 `mkdir frilai-00-03`과 `cd frilai-00-03`을 차례로 입력해 이 장에서 쓸 폴더를 만듭니다.

## 동기와 직관

00-02의 모델은 입력을 무시했고, "학습"은 숫자 세 개를 시험해 보는 일이었습니다. 직선은 입력을 사용합니다.

$$
\hat{y} = wx + b
$$

말로 풀면, 입력에 $w$를 곱한 다음 $b$를 더합니다. $w$는 $x$가 커질 때 예측이 얼마나 가파르게 올라가는지를 나타냅니다. $b$는 $x = 0$일 때의 예측입니다.

이제 골라야 할 숫자가 두 개이고, 각 숫자가 가질 수 있는 값이 아주 많아서 모두 시험할 수는 없습니다. 그래서 처음 값을 하나 정하고 조금씩 고쳐 나갑니다. 단계마다 이렇게 묻습니다. $w$가 조금 더 컸다면 손실이 늘었을까, 줄었을까? $b$에 대해서도 똑같이 묻습니다. 그런 다음 두 숫자를 손실이 줄어드는 방향으로 옮깁니다.

짙은 안개 속에서 산을 내려가는 것과 비슷합니다. 골짜기 바닥은 보이지 않지만, 발밑의 땅이 어느 쪽으로 기울었는지는 느낄 수 있습니다.

## 핵심 용어

- 매개변수(parameter)
- 가중치(weight)
- 편향(bias)
- 기울기(gradient)
- 경사 하강법(gradient descent, GD)
- 학습률(learning rate)
- 갱신 규칙(update rule)
- 유한 차분(finite difference)

## 개념과 정의

> **정의 (Definition): 매개변수, 가중치, 편향**
> 매개변수는 모델 안에 있는 숫자 가운데 학습이 조절하는 것입니다. 모델 $\hat{y} = wx + b$에서 입력에 곱하는 매개변수 $w$가 가중치이고, 더하는 매개변수 $b$가 편향입니다. 여기서 "편향"은 숫자의 이름일 뿐이며, 사회적 불공정을 뜻하지 않습니다.

> **정의 (Definition): 기울기**
> 손실의 기울기는 매개변수마다 하나씩 구한 변화율의 목록입니다. 각 값은 그 매개변수 하나만 조금 바꿀 때 손실이 얼마나 빠르게 변하는지를 나타냅니다(Goodfellow et al., 2016). 이 장에서는 $w$에 대한 값과 $b$에 대한 값, 두 개입니다.

> **정의 (Definition): 경사 하강법과 학습률**
> 경사 하강법(GD)은 매개변수를 기울기의 반대 방향으로 조금씩 옮기는 일을 되풀이합니다. 학습률은 $\eta$("에타")로 쓰는 양수이며, 한 번에 옮기는 크기를 정합니다(Goodfellow et al., 2016; James et al., 2023).

> **정의 (Definition): 유한 차분**
> 유한 차분은 어떤 숫자를 작은 양 $h$만큼 바꾸고 결과가 얼마나 달라지는지 재어 변화율을 추정하는 방법입니다(Goodfellow et al., 2016).

### 데이터와 기준 모델

데이터, 평가용 예시, 기준 모델은 [00-02](02-how-machines-learn.md#이-장의-데이터)와 정확히 같습니다. 학습용으로 지어낸 데이터입니다.

| 구분 | 예시 | 입력 $x$ | 레이블 $y$ |
|---|---|---|---|
| 학습 | 1 | 1.0 | 0.0 |
| 학습 | 2 | 3.0 | 2.0 |
| 평가용 | 1 | 1.5 | 0.0 |
| 평가용 | 2 | 2.5 | 0.0 |

프로그램을 실행하기 전에 규칙을 정해 둡니다.

- **모델:** $\hat{y} = wx + b$. $w = 0$, $b = 0$에서 시작합니다.
- **학습:** 학습 데이터만으로, 학습률 0.1의 경사 하강법을 500단계 수행합니다.
- **기준 모델:** 항상 0.0을 예측합니다.
- **평가:** 맞춘 직선과 기준 모델을 같은 평가용 예시 두 개에서 채점합니다.

## 수학적 기초

### 손실

손실은 00-02의 MSE입니다(James et al., 2023). 이제 $i$번째 예시의 예측은 $\hat{y}^{(i)} = w x^{(i)} + b$이므로 손실은 $w$와 $b$에 따라 달라집니다.

$$
\mathcal{L}(w, b) = \frac{1}{n} \sum_{i=1}^{n} \left( w x^{(i)} + b - y^{(i)} \right)^2
$$

말로 풀면, 예시마다 직선의 예측에서 레이블을 빼서 제곱한 다음 평균을 냅니다.

### 갱신 규칙

> **단순화 (Simplification):** 두 변화율의 공식을 그대로 제시합니다. 이 공식이 왜 맞는지(미적분이 필요합니다), 학습률을 어떻게 고르는지, 어떤 조건에서 가장 좋은 값에 가까워지는 것이 보장되는지는 생략합니다. 전체 유도는 05-02장(선형 회귀)에서 다룹니다.

$$
\frac{\partial \mathcal{L}}{\partial w} = \frac{2}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right) x^{(i)}
\qquad
\frac{\partial \mathcal{L}}{\partial b} = \frac{2}{n} \sum_{i=1}^{n} \left( \hat{y}^{(i)} - y^{(i)} \right)
$$

말로 풀면, $\partial \mathcal{L} / \partial w$는 $w$에 대한 손실의 변화율을 뜻합니다. $w$의 값은 각 오차에 그 입력을 곱해 모두 더한 다음, 2를 예시의 개수로 나눈 수를 곱해 구합니다. $b$의 값은 입력을 곱하지 않고 같은 방법으로 구합니다.

그런 다음 한 단계에서 두 매개변수를 갱신합니다(James et al., 2023).

$$
w \leftarrow w - \eta \frac{\partial \mathcal{L}}{\partial w}
\qquad
b \leftarrow b - \eta \frac{\partial \mathcal{L}}{\partial b}
$$

말로 풀면, 화살표는 "~로 바꾼다"는 뜻입니다. 각 매개변수에서 학습률과 변화율의 곱을 뺍니다. 변화율이 양수이면 매개변수가 커질 때 손실이 늘어난다는 뜻이므로 매개변수를 줄입니다. 음수이면 늘립니다. 두 변화율은 어느 매개변수도 바꾸기 전의 값으로 모두 계산합니다.

한 걸음이 충분히 작으면 손실이 늘지 않지만, 너무 크면 늘 수 있습니다(Goodfellow et al., 2016; James et al., 2023).

### 유한 차분 확인

공식이 틀려도 알아차리기 어려울 수 있으므로, 손실만 사용하는 두 번째 계산과 비교합니다. 가중치의 경우는 다음과 같습니다.

$$
\frac{\partial \mathcal{L}}{\partial w} \approx \frac{\mathcal{L}(w + h, b) - \mathcal{L}(w - h, b)}{2h}
$$

말로 풀면, $w$를 조금 크게 한 손실과 조금 작게 한 손실을 구해 뺀 다음, 두 $w$ 값 사이의 거리로 나눕니다. $b$도 똑같이 합니다. 이렇게 양쪽을 쓰는 "중앙" 차분은 $w$를 한쪽으로만 바꾸는 것보다 정확합니다(Goodfellow et al., 2016).

이 손실에는 덧붙일 점이 있습니다. $\mathcal{L}$은 $w$의 제곱식이므로 $\mathcal{L}(w \pm h, b) = \mathcal{L}(w, b) \pm h s + h^2 a$입니다. 여기서 $s$는 변화율이고 $a$는 입력 제곱의 평균입니다. 두 식을 빼면 $2hs$만 남고 나머지는 모두 사라집니다. 따라서 오차 없는 계산에서 중앙 차분은 변화율과 정확히 같습니다. 컴퓨터에서는 작은 반올림 오차가 남는데, $h$가 너무 작아 반올림에 묻혀서는 안 되기 때문입니다(Goodfellow et al., 2016). 그래서 프로그램은 0.000001보다 작은 차이는 허용합니다.

## 단계별 설명

**1. 시작.** $w = 0$, $b = 0$이면 모든 예측이 0입니다. 학습 데이터의 오차(예측 − 레이블)는 0과 −2입니다.

| $x$ | $y$ | 예측 | 오차 | 오차 × $x$ |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | −2 | −6 |

학습 MSE는 (0 + 4) / 2 = 2입니다.

**2. 변화율.** 예시가 $n = 2$개이므로 2 / $n$ = 1입니다.

- $w$에 대한 변화율: 1 × (0 + (−6)) = −6
- $b$에 대한 변화율: 1 × (0 + (−2)) = −2

**3. 갱신.** $\eta = 0.1$이면 다음과 같습니다.

- $w$ = 0 − 0.1 × (−6) = 0.6
- $b$ = 0 − 0.1 × (−2) = 0.2

**4. 새 손실.** 예측은 0.8과 2.0, 오차는 0.8과 0이고, 학습 MSE는 (0.64 + 0) / 2 = 0.32입니다. 2에서 줄었습니다.

**5. 반복.** 다음 단계부터는 새 $w$와 $b$로 똑같이 합니다. 프로그램은 이 일을 500번 합니다.

**6. 단계가 향하는 곳.** 입력이 다른 두 점을 지나는 직선은 정확히 하나입니다. (1, 0)과 (3, 2)를 지나는 직선은 $w = 1$, $b = -1$이고 학습 MSE는 0입니다. 직선의 최소제곱 공식도 같은 값을 줍니다(James et al., 2023; 연습 문제 5 참고).

**7. 평가용 데이터에서 비교.** 직선 $\hat{y} = x - 1$은 평가용 입력 1.5와 2.5에 대해 0.5와 1.5를 예측합니다. 두 레이블은 모두 0입니다.

| 예측기 | 학습 MSE | 평가용 MSE |
|---|---|---|
| 직선 $\hat{y} = x - 1$ | 0 | (0.25 + 2.25) / 2 = 1.25 |
| 기준 모델, 항상 0 | 2 | 0 |
| 참고: 00-02에서 고른 상수 1 | 1 | 1 |

**8. 결론.** 직선은 학습 데이터에 정확히 맞는데도 평가용 데이터에서는 기준 모델보다 못합니다. 학습 MSE가 낮다고 처음 보는 예시의 MSE가 낮다는 보장은 없습니다(James et al., 2023). 경사 하강법은 할 일을 했습니다. 학습 손실을 낮췄습니다. 경사 하강법은 평가용 데이터를 본 적이 없으며, 그 데이터를 맞히는 것은 하는 일에 들어 있지 않았습니다.

00-02에서처럼 평가용 예시 두 개는 여전히 아주 약한 근거입니다. 두 레이블이 0.5와 1.5였다면 직선의 평가용 MSE는 0이고 기준 모델은 1.25였을 것입니다. 또한 평가용 결과를 좋게 하려고 학습률, 단계 수, 모델을 바꾸지 않습니다. 그렇게 하면 평가용 데이터로 고르는 것이 됩니다.

## 기본 원리부터 구현하기

아래 내용을 `frilai-00-03` 폴더에 `gradient_descent.py`로 저장합니다.

```python
# 데이터: 00-02장과 같은 (입력 x, 레이블 y) 쌍
train_examples = [(1.0, 0.0), (3.0, 2.0)]
heldout_examples = [(1.5, 0.0), (2.5, 0.0)]  # 고를 때는 쓰지 않습니다

# 프로그램을 실행하기 전에 정합니다
baseline = 0.0
learning_rate = 0.1
steps = 500
h = 0.000001  # 유한 차분 확인에 쓰는 작은 변화량
tolerance = 0.000001  # 두 변화율 사이에 허용하는 가장 큰 차이


def mean_squared_error(w, b, examples):
    total = 0.0
    for x, y in examples:
        error = w * x + b - y  # 예측 − 레이블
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


def finite_difference(w, b, examples):
    up = mean_squared_error(w + h, b, examples)
    down = mean_squared_error(w - h, b, examples)
    slope_w = (up - down) / (2.0 * h)
    up = mean_squared_error(w, b + h, examples)
    down = mean_squared_error(w, b - h, examples)
    slope_b = (up - down) / (2.0 * h)
    return slope_w, slope_b


# 확인 1: 두 지점에서 기울기 공식을 유한 차분과 비교합니다
for w, b in [(0.0, 0.0), (0.6, 0.2)]:
    grad_w, grad_b = gradient(w, b, train_examples)
    slope_w, slope_b = finite_difference(w, b, train_examples)
    print("at w", w, "b", b)
    print("  gradient", round(grad_w, 4), round(grad_b, 4))
    print("  finite difference", round(slope_w, 4), round(slope_b, 4))
    assert abs(grad_w - slope_w) < tolerance
    assert abs(grad_b - slope_b) < tolerance
print("check 1 passed: gradient matches finite difference")

# 학습: 학습 데이터만 사용합니다
w = 0.0
b = 0.0
loss = mean_squared_error(w, b, train_examples)
print("step 0 w", w, "b", b, "training MSE", loss)
for step in range(1, steps + 1):
    grad_w, grad_b = gradient(w, b, train_examples)
    w = w - learning_rate * grad_w  # 갱신 규칙
    b = b - learning_rate * grad_b
    new_loss = mean_squared_error(w, b, train_examples)
    assert new_loss < loss  # 확인 2: 손실이 줄었는지 봅니다
    loss = new_loss
    if step in [1, 2, 10, 100, 500]:
        print("step", step, "w", round(w, 4), "b", round(b, 4),
              "training MSE", round(loss, 6))
print("check 2 passed: training loss decreased at every step")

# 평가용 비교: 두 쪽 모두 같은 예시를 씁니다
line_loss = mean_squared_error(w, b, heldout_examples)
baseline_loss = mean_squared_error(0.0, baseline, heldout_examples)  # w = 0
print("held-out MSE of fitted line", round(line_loss, 4))
print("held-out MSE of baseline", baseline_loss)

# 확인 3: 손으로 계산해 예상한 값
assert abs(w - 1.0) < 0.001
assert abs(b - (-1.0)) < 0.001
assert abs(line_loss - 1.25) < 0.001
assert baseline_loss == 0.0
print("check 3 passed: fitted line and held-out comparison")
```

**예상 출력**

```text
at w 0.0 b 0.0
  gradient -6.0 -2.0
  finite difference -6.0 -2.0
at w 0.6 b 0.2
  gradient 0.8 0.8
  finite difference 0.8 0.8
check 1 passed: gradient matches finite difference
step 0 w 0.0 b 0.0 training MSE 2.0
step 1 w 0.6 b 0.2 training MSE 0.32
step 2 w 0.52 b 0.12 training MSE 0.256
step 10 w 0.6474 b -0.1487 training MSE 0.145688
step 100 w 0.9848 b -0.9632 training MSE 0.000272
step 500 w 1.0 b -1.0 training MSE 0.0
check 2 passed: training loss decreased at every step
held-out MSE of fitted line 1.25
held-out MSE of baseline 0.0
check 3 passed: fitted line and held-out comparison
```

### 프로그램 한 줄씩 보기

00-02처럼 `#`로 시작하는 줄은 주석입니다.

| 코드 | 뜻 |
|---|---|
| `train_examples = ...`, `heldout_examples = ...` | 00-02의 데이터. (입력, 레이블) 쌍의 리스트 |
| `baseline = 0.0` | 결과를 보기 전에 정한 기준 모델의 예측 |
| `learning_rate = 0.1`, `steps = 500` | $\eta$와 갱신 횟수 |
| `h`, `tolerance` | 유한 차분에 쓰는 작은 변화량과 허용하는 가장 큰 차이 |
| `def mean_squared_error(w, b, examples):` | 예시 리스트에 대한 손실 $\mathcal{L}(w, b)$ |
| `total = 0.0`, `for x, y in examples:` | 예시를 하나씩 꺼내 더함 |
| `error = w * x + b - y` | 예시 하나의 $\hat{y} - y$ |
| `return total / len(examples)` | $n$으로 나눔 |
| `def gradient(w, b, examples):` | 두 변화율의 공식 |
| `total_w = total_w + 2.0 * error * x` | 인수 2를 포함한 $w$의 합 |
| `total_b = total_b + 2.0 * error` | $x$를 곱하지 않은 $b$의 합 |
| `return total_w / len(examples), total_b / len(examples)` | 쉼표로 구분해 두 값을 한 번에 돌려줌(Python Software Foundation, n.d.-b) |
| `def finite_difference(w, b, examples):` | 손실만으로 두 변화율을 추정 |
| `up = ...`, `down = ...`, `slope_w = (up - down) / (2.0 * h)` | $w$의 중앙 차분. 다음 세 줄은 $b$에 대해 같은 일을 함 |
| `for w, b in [(0.0, 0.0), (0.6, 0.2)]:` | 두 지점에서 확인: 시작점과, 위에서 계산한 1단계 뒤의 점 |
| `grad_w, grad_b = gradient(...)` | 돌려받은 두 값에 이름을 붙임 |
| `round(grad_w, 4)` | 소수점 아래 4자리로 반올림. 출력할 때만 사용(Python Software Foundation, n.d.-a) |
| `assert abs(grad_w - slope_w) < tolerance` | 공식과 유한 차분이 다르면 오류를 내고 멈춤 |
| `w = 0.0`, `b = 0.0` | 처음 값 |
| `for step in range(1, steps + 1):` | `range`는 1부터 500까지의 정수를 만듦. 끝값 자체는 포함하지 않음(Python Software Foundation, n.d.-b) |
| `grad_w, grad_b = gradient(...)` | 바꾸기 전의 $w$, $b$로 두 변화율을 계산 |
| `w = w - learning_rate * grad_w` | $w$의 갱신 규칙. 다음 줄은 $b$ |
| `assert new_loss < loss` | 어떤 단계가 학습 손실을 낮추지 못하면 멈춤 |
| `if step in [1, 2, 10, 100, 500]:` | 이 단계에서만 출력 |
| `line_loss = ...` | 맞춘 직선의 평가용 MSE. 평가용 데이터는 여기서 처음 사용 |
| `mean_squared_error(0.0, baseline, heldout_examples)` | 기준 모델을 가중치 0, 편향 0.0인 직선으로 써서 같은 함수를 사용 |
| 마지막 `assert` 네 줄 | 손 계산과 비교: $w$는 1 근처, $b$는 −1 근처, 평가용 MSE는 각각 1.25 근처와 0 |

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 단계가 지날수록 손실이 커짐 | 학습률이 너무 크거나, 갱신에서 기울기를 더함 | 기울기를 빼고, 더 작은 학습률을 시도 |
| 유한 차분 확인이 $w$에서만 실패 | $w$의 변화율에서 인수 `x`를 빠뜨림 | 공식과 비교 |
| 두 확인이 모두 2배 차이로 실패 | 인수 2를 빠뜨림 | 두 합에 모두 `2.0 *`를 유지 |
| $b$가 새 $w$로 계산됨 | $w$를 바꾼 뒤에 $b$의 변화율을 다시 계산함 | 두 변화율을 먼저 계산한 다음 둘 다 갱신 |
| 평가용 MSE가 낮아질 때까지 학습률이나 단계 수를 바꿈 | 평가용 데이터로 고르고 있음 | 설정은 학습 데이터만으로 고름 |
| 데이터나 설정을 바꾼 뒤 `AssertionError` 발생 | 확인 코드는 원래 값을 전제로 함 | 실험하는 동안 `assert` 줄과 "passed"를 출력하는 `print` 줄을 삭제 |

## 요약

- 직선 $\hat{y} = wx + b$의 매개변수는 가중치와 편향 두 개입니다.
- 경사 하강법은 매개변수에서 학습률과 기울기의 곱을 빼는 일을 되풀이합니다.
- 유한 차분은 손실만으로 기울기 공식을 확인합니다.
- 이 데이터에서 학습 데이터에 가장 잘 맞는 직선은 $\hat{y} = x - 1$이며 학습 MSE는 0입니다.
- 평가용 데이터에서 이 직선의 MSE는 1.25이고 기준 모델의 MSE는 0입니다. 기준 모델이 이깁니다.
- 학습 손실이 낮다고 평가용 손실이 낮다는 보장은 없으며, 평가용 예시 두 개는 아주 약한 근거입니다.

## 연습 문제

1. ★ $w$, $b$, 학습률은 각각 무엇을 뜻합니까? $w$와 $b$를 바꾸는 데에는 어느 데이터를 사용합니까?
2. ★★ 2단계를 손으로 수행하십시오. $w = 0.6$, $b = 0.2$에서 $\eta = 0.1$로 시작합니다. 새 매개변수와 학습 MSE를 구하십시오.
3. ★★ $w = 0$, $b = 0$에서 $h = 0.01$로 두 변화율을 추정하십시오. 먼저 한쪽 차분 $(\mathcal{L}(w + h, b) - \mathcal{L}(w, b)) / h$를, 다음에 중앙 차분을 계산하십시오. −6, −2와 비교하십시오.
4. ★★ $w = 0$, $b = 0$에서 $\eta = 0.2$로 한 단계를 수행하십시오. 학습 MSE는 어떻게 됩니까?
5. ★★★ 직선의 최소제곱 값은 $w = \sum (x^{(i)} - \bar{x})(y^{(i)} - \bar{y}) / \sum (x^{(i)} - \bar{x})^2$와 $b = \bar{y} - w\bar{x}$이며, $\bar{x}$와 $\bar{y}$는 평균입니다(James et al., 2023). 이 식을 학습 데이터에 적용하십시오. 제곱 오차의 합을 최소화하는 이 공식이 MSE를 최소화할 때와 같은 직선을 주는 이유를 설명하십시오.
6. ★★★ 새 데이터입니다. 학습 점은 (0, 1), (1, 3), (2, 4), (3, 6)이고 평가용 점은 (1.5, 4), (2.5, 5)입니다. 결과를 보기 전에 정한 기준 모델은 항상 학습 레이블의 평균인 3.5를 예측합니다. 프로그램의 학습 반복문을 실행하고 $w$와 $b$를 돌려주는 함수 `gradient_descent(examples, learning_rate, steps)`를 작성하십시오. 새 학습 데이터에 직선을 맞춘 뒤, 평가용 점에서 기준 모델과 비교하십시오.

## 풀이

<details>
<summary>풀이 1</summary>

$w$는 $x$가 1 커질 때 예측이 늘어나는 양입니다. $b$는 $x = 0$일 때의 예측입니다. 학습률은 한 단계의 크기를 정합니다. $w$와 $b$는 학습 데이터만으로 바꿉니다.

</details>

<details>
<summary>풀이 2</summary>

예측은 0.8과 2.0이고, 오차는 0.8과 0입니다. $w$에 대한 변화율은 0.8 × 1 + 0 × 3 = 0.8이고, $b$에 대한 변화율은 0.8 + 0 = 0.8입니다. 따라서 $w$ = 0.6 − 0.08 = 0.52, $b$ = 0.2 − 0.08 = 0.12입니다. 새 오차는 0.64와 −0.32이므로 학습 MSE는 (0.4096 + 0.1024) / 2 = 0.256입니다.

</details>

<details>
<summary>풀이 3</summary>

$w = 0.01$이면 오차는 0.01과 −1.97이므로 손실은 1.9405입니다. $w$의 한쪽 차분은 (1.9405 − 2) / 0.01 = −5.95입니다. $w = -0.01$이면 손실은 2.0605이므로 중앙 차분은 (1.9405 − 2.0605) / 0.02 = −6입니다.

$b = 0.01$이면 손실은 1.9801이고 $b = -0.01$이면 2.0201입니다. $b$의 한쪽 차분은 (1.9801 − 2) / 0.01 = −1.99입니다. 중앙 차분은 (1.9801 − 2.0201) / 0.02 = −2입니다.

한쪽 차분은 $h$를 줄일수록 작아지는 오차를 가집니다. 이 손실에서는 중앙 차분이 정확합니다.

</details>

<details>
<summary>풀이 4</summary>

$w$ = 0 − 0.2 × (−6) = 1.2, $b$ = 0 − 0.2 × (−2) = 0.4입니다. 오차는 1.6과 2.0이므로 학습 MSE는 (2.56 + 4) / 2 = 3.28입니다. 처음 값 2보다 큽니다. 한 걸음이 가장 낮은 지점을 지나 반대쪽으로 너무 높이 올라갔습니다.

</details>

<details>
<summary>풀이 5</summary>

$\bar{x}$ = 2, $\bar{y}$ = 1입니다. 분자의 합은 (−1)(−1) + (1)(1) = 2이고 분모의 합은 1 + 1 = 2이므로 $w = 1$, $b$ = 1 − 1 × 2 = −1입니다. MSE는 제곱 오차의 합을 $n$으로 나눈 값입니다. 정해진 수 $n$으로 나누어도 가장 작은 값을 주는 $w$와 $b$는 달라지지 않습니다.

</details>

<details>
<summary>풀이 6</summary>

아래 줄을 `gradient_descent.py`의 끝에 추가합니다. 이 함수는 `gradient`와 `mean_squared_error`를 다시 사용합니다. `learning_rate`와 `steps`의 값은 그대로 0.1과 500입니다.

<!-- ci: continues -->
```python
def gradient_descent(examples, learning_rate, steps):
    w = 0.0
    b = 0.0
    for step in range(steps):
        grad_w, grad_b = gradient(w, b, examples)  # 앞에서와 같은 변화율
        w = w - learning_rate * grad_w
        b = b - learning_rate * grad_b
    return w, b


# 새 데이터: 학습 점과 평가용 점이 같은 증가 추세를 따릅니다
more_train = [(0.0, 1.0), (1.0, 3.0), (2.0, 4.0), (3.0, 6.0)]
more_heldout = [(1.5, 4.0), (2.5, 5.0)]
more_baseline = 3.5  # 미리 정한 값: 학습 레이블의 평균

w, b = gradient_descent(more_train, learning_rate, steps)
print("new data w", round(w, 4), "b", round(b, 4))
print("training MSE", round(mean_squared_error(w, b, more_train), 4))
line_loss = mean_squared_error(w, b, more_heldout)
baseline_loss = mean_squared_error(0.0, more_baseline, more_heldout)
print("held-out MSE of fitted line", round(line_loss, 4))
print("held-out MSE of baseline", baseline_loss)
assert line_loss < baseline_loss
```

추가한 줄은 앞의 출력 뒤에 다음을 출력합니다.

**예상 출력**

```text
new data w 1.6 b 1.1
training MSE 0.05
held-out MSE of fitted line 0.13
held-out MSE of baseline 1.25
```

맞춘 직선은 $\hat{y} = 1.6x + 1.1$입니다. 평가용 입력에 대해 3.5와 5.1을 예측하므로 평가용 MSE는 (0.25 + 0.01) / 2 = 0.13이며, 기준 모델의 (0.25 + 2.25) / 2 = 1.25보다 낮습니다. 여기서는 평가용 점이 학습 점과 같은 증가 추세를 따르므로, 직선이 학습한 내용이 평가용 점에도 통합니다. 평가용 예시 두 개는 여전히 약한 근거입니다.

</details>

## 참고 문헌

- Goodfellow, I., Bengio, Y., and Courville, A. (2016). *Deep learning*. MIT Press. https://www.deeplearningbook.org/contents/numerical.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261123091413/https://www.deeplearningbook.org/contents/numerical.html)) · https://www.deeplearningbook.org/contents/guidelines.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261120134710/https://www.deeplearningbook.org/contents/guidelines.html))
  - Supports: 기울기, 경사 하강법, 학습률(4.3절, 식 4.5). 너무 큰 걸음은 값을 오히려 높일 수 있다는 점(4.3.1절, 식 4.9 뒤). 유한 차분, 중앙 차분이 더 정확하다는 점, 섭동이 반올림에 묻히지 않아야 한다는 점(11.5절, 식 11.5–11.7. 책의 중앙 차분은 $\pm h/2$ 형태).
  - Verified: 2026-12-22, drafting AI agent, against the authors' web edition; the published-edition errata list showed no entry for these passages. The archived copies were not compared. A separate agent review (Sentinel) verified it.
- James, G., Witten, D., Hastie, T., Tibshirani, R., and Taylor, J. (2023). *An introduction to statistical learning with applications in Python*. Springer. https://doi.org/10.1007/978-3-031-38747-0 · https://www.statlearning.com/
  - Supports: 평균 제곱 오차와, 학습 MSE가 가장 낮다고 테스트 MSE가 가장 낮다는 보장은 없다는 점(2.2.1절, 식 2.5와 2.6). 직선의 최소제곱 계수(3.1.1절, 식 3.4). 경사 하강법의 갱신과, 학습률이 충분히 작으면 목적 함수가 늘지 않는다는 점(10.7.1절, 식 10.26과 10.27). 저자 무료 PDF, 초판 1쇄, 2023-07-05.
  - Verified: 2026-12-22, drafting AI agent, against the authors' PDF; Crossref showed no update notice for the DOI. A separate agent review (Sentinel) verified it.
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/library/functions.html#round
  - Supports: 소수점 아래 자릿수를 지정하는 `round`(`round` 항목).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) verified it.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python tutorial*. https://docs.python.org/3.14/tutorial/controlflow.html · https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: `range`(4.3절)와, 쉼표로 구분한 여러 값이 튜플이 되고 이름 여러 개로 풀어 받을 수 있다는 점(5.3절).
  - Verified: 2026-12-22, drafting AI agent, against the 3.14.11 documentation. A separate agent review (Sentinel) verified it.

## 관련 장

- [00-02 기계는 어떻게 학습하는가](02-how-machines-learn.md)
- 05-02 선형 회귀(갱신 규칙의 전체 유도)

[← 00-02](02-how-machines-learn.md) · [목차](README.md) · [00-04 AI의 지형 →](04-ai-landscape.md)
