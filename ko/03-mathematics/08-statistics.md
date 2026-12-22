# 통계

**한국어** · [English](../../en/03-mathematics/08-statistics.md)

[← 03-07 확률](07-probability.md) · [03부](README.md) · 03-09 정보 이론 →

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 평균, 중앙값, 분산, 표준 편차로 데이터 요약하기
- 도함수로 최대 가능도 추정값 유도하기
- 신뢰 구간을 계산하고 95%가 무엇을 가리키는지 정확히 말하기
- 간단한 검정의 p값을 계산하고 그 값이 뜻하는 것과 뜻하지 않는 것 말하기
- 부트스트랩으로 통계량의 불확실성 추정하기

## 선수 지식

- [03-05 도함수와 기울기](05-derivatives-and-gradients.md)
- [03-07 확률](07-probability.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 몇 초 안에 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다.

## 시작하기 전에

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 절차를 따릅니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

모델 A는 시험 문제 100개 중 71개를, 모델 B는 68개를 맞혔습니다. A가 더 낫습니까? 다른 100문제에서는 순서가 뒤바뀔 수도 있습니다. **통계**(statistics)는 한정된 데이터가 더 큰 대상에 대해 무엇을 말해 줄 수 있고 무엇을 말해 줄 수 없는지를 다룹니다.

03-07에서는 확률을 알고 데이터에 대해 물었습니다. 통계는 반대 방향입니다. 데이터를 가지고, 그 뒤에 있는 모르는 확률에 대해 묻습니다.

## 핵심 용어

- 모집단(population)과 표본(sample)
- 추정량(estimator)
- 표준 오차(standard error)
- 가능도(likelihood)와 최대 가능도 추정(maximum likelihood estimation, MLE)
- 신뢰 구간(confidence interval)
- 귀무가설(null hypothesis)
- p값(p-value)
- 부트스트랩(bootstrap)

## 개념과 정의

### 모집단, 표본, 추론

**모집단**(population)은 알고 싶은 대상 전체입니다. 가령 사용자가 물을 수 있는 모든 질문입니다. **표본**(sample)은 그중 우리가 관찰한 부분입니다. 참 정답률 $p$처럼 모집단을 설명하는 수는 모르지만 정해져 있는 값입니다. 표본에서 계산한 수는 **통계량**(statistic)입니다.

표본에서 모집단에 대한 결론을 끌어내는 일이 **통계적 추론**(statistical inference)입니다. 머신러닝에서 "추론"은 흔히 학습된 모델을 실행하는 일을 뜻합니다. 이 장에서는 통계학의 뜻으로 씁니다.

아래의 모든 방법은 표본이 모집단을 대표하도록 뽑혔고 항목들이 서로 독립이라고 가정합니다. 잘못 모은 표본은 어떤 공식으로도 고칠 수 없습니다.

### 요약 통계량

값 $x_1, \ldots, x_n$에 대해 다음을 씁니다.

| 통계량 | 정의 | 뜻 |
|---|---|---|
| 평균 $\bar{x}$ | $\frac{1}{n} \sum_{i=1}^{n} x_i$ | 균형점 |
| 중앙값(median) | 정렬했을 때 가운데 값. $n$이 짝수이면 가운데 두 값의 평균 | 양쪽에 값이 절반씩 있음 |
| 표본 분산 $s^2$ | $\frac{1}{n-1} \sum_{i=1}^{n} (x_i - \bar{x})^2$ | 퍼진 정도 |
| 표본 표준 편차 $s$ | $\sqrt{s^2}$ | 데이터와 같은 단위로 잰 퍼진 정도 |

아주 큰 값 하나는 평균을 크게 옮기지만 중앙값은 거의 옮기지 않습니다. 분산은 $n$이 아니라 $n - 1$로 나눕니다. 편차를 참 평균보다 데이터에 더 가까운 표본 평균에서 재기 때문이며, $n - 1$로 나누면 평균적으로 이를 바로잡습니다(Deisenroth et al., 2020, Sec. 6.4.2).

### 추정량과 표준 오차

> **정의 (Definition): 추정량**
> **추정량**(estimator)은 모르는 양의 짐작값을 표본에서 계산하는 규칙입니다. 특정 표본에서 나온 짐작값을 **추정값**(estimate)이라고 합니다.

표본이 달랐다면 추정값도 달랐을 것입니다. 따라서 추정량은 그 자체의 분포, 곧 **표집 분포**(sampling distribution)를 가집니다. 그 표준 편차가 **표준 오차**(standard error)입니다.

분산이 $\sigma^2$인 독립인 값 $n$개의 평균을 생각합니다. 분산은 더해지고(03-07), $n$으로 나누면 분산은 $n^2$으로 나뉩니다. 따라서 $\mathrm{Var}(\bar{X}) = n \sigma^2 / n^2 = \sigma^2 / n$입니다. 표준 오차는 $\sigma / \sqrt{n}$이며 $s / \sqrt{n}$으로 추정합니다. 이를 절반으로 줄이려면 데이터가 4배 필요합니다.

성공 비율 $\hat{p} = k/n$은 시행마다 분산이 $p(1-p)$이므로, 추정한 표준 오차는 $\sqrt{\hat{p}(1-\hat{p})/n}$입니다.

## 수학적 기초

### 최대 가능도 추정

앞면이 나올 확률 $p$를 모르는 동전을 $n$번 던져 앞면이 $k$번 나왔습니다. **가능도**(likelihood)는 관찰한 데이터의 확률을 $p$의 함수로 본 것입니다. 결과의 순서 하나에 대해 다음과 같습니다.

$$
L(p) = p^k (1 - p)^{n - k}
$$

**최대 가능도 추정**은 $L(p)$가 가장 큰 $p$를 고릅니다. 곧 데이터가 나올 확률이 가장 높았던 값입니다(Deisenroth et al., 2020, Sec. 8.3.1). 로그를 취하면 곱이 합이 되고, 최댓값의 위치는 같습니다.

$$
\ell(p) = k \log p + (n - k) \log (1 - p)
$$

03-05의 규칙으로 미분합니다. 둘째 항에서는 연쇄 법칙 때문에 −1이 곱해집니다.

$$
\ell'(p) = \frac{k}{p} - \frac{n - k}{1 - p}
$$

0으로 두면 $k (1 - p) = (n - k) p$이므로 다음이 나옵니다.

$$
\hat{p} = \frac{k}{n}
$$

$\ell'$의 도함수는 $-k/p^2 - (n-k)/(1-p)^2$이며 $0 < k < n$일 때 음수이므로, 이 점은 최댓점입니다. $k = 0$이나 $k = n$일 때는 가장 큰 값이 끝점 $p = 0$이나 $p = 1$에 있으며, 공식 $k/n$은 그대로 성립합니다.

가능도는 $p$가 참값일 확률이 아닙니다. $p$의 값들이 데이터를 얼마나 잘 예측하는지로 순위를 매길 뿐입니다.

머신러닝의 많은 손실은 음의 로그 가능도이며, 그때의 학습은 최대 가능도 추정입니다.

### 신뢰 구간

수 하나는 그 수가 얼마나 불확실한지를 숨깁니다. **신뢰 구간**(confidence interval)은 범위를 알려 줍니다.

> **정의 (Definition): 신뢰 구간**
> **95% 신뢰 구간**은, 새 표본을 여러 번 뽑아 같은 절차를 반복하면 나오는 구간들의 95%가 참값을 포함하는 절차의 결과입니다. 단, 절차의 가정이 성립해야 합니다(NIST/SEMATECH, n.d.; Greenland et al., 2016).

성공 비율과 큰 표본에는 다음의 간단한 절차를 씁니다.

$$
\hat{p} \pm 1.96 \sqrt{\frac{\hat{p} (1 - \hat{p})}{n}}
$$

말로 하면, 추정값에 표준 오차의 약 2배를 더하고 뺀 범위입니다.

> **단순화 (Simplification):** $n$이 크면 표집 분포가 종 모양의 정규 분포에 가깝고, 정규 분포는 중심에서 표준 편차의 1.96배 안에 확률의 95%가 있다는 사실을 씁니다. 유도는 하지 않습니다. $n$이 작거나 $p$가 0이나 1에 가까우면 이 간단한 공식은 참값을 95%보다 드물게 포함합니다. 윌슨(Wilson) 구간 같은 더 나은 방법은 NIST/SEMATECH (n.d.)에 있습니다. 아래 프로그램이 이 문제를 보여 줍니다.

95%는 **절차**를 설명합니다. 참값 $p$는 정해져 있으며, 계산한 구간 하나, 가령 0.61에서 0.79는 그 값을 포함하거나 포함하지 않습니다.

| 0.61–0.79라는 95% 구간이 뜻하지 **않는** 것 | 이유 |
|---|---|
| "95%의 확률로 $p$가 이 범위에 있다" | 95%는 방법의 장기적인 성공률입니다. $p$ 자체의 확률에는 사전 확률이 필요하며, 그것은 신용 구간(credible interval)이라는 다른 방법입니다. |
| "데이터의 95%가 이 범위에 있다" | 구간은 모르는 비율에 관한 것이지 개별 값에 관한 것이 아닙니다. |
| "반복한 추정값의 95%가 이 범위에 들 것이다" | 95%의 경우에 참값을 포함하는 것은 새로 만드는 **구간들**입니다. |
| "구간 밖의 값은 배제되었다" | 사용한 가정 아래에서 데이터와 덜 맞을 뿐입니다. |
| "두 구간이 겹치면 차이가 없다" | 차이 자체를 검정하면 여전히 차이가 나타날 수 있습니다. |

(Greenland et al., 2016; NIST/SEMATECH, n.d.)

### 가설 검정과 p값

검정은 어떤 특정한 가정이 참일 때 데이터가 놀라운지를 묻습니다. 그 가정이 **귀무가설**(null hypothesis) $H_0$입니다. 가령 "동전은 공정하다", 곧 $p = 0.5$입니다. 결과가 $H_0$의 예측에서 얼마나 먼지를 어떻게 잴지 미리 정합니다. 이 수를 **검정 통계량**(test statistic)이라고 합니다. 여기에서는 앞면 수가 $n/2$에서 떨어진 거리입니다.

> **정의 (Definition): p값**
> **p값**(p-value)은 귀무가설 **그리고 모형의 다른 모든 가정**이 참이라고 가정하고 계산한, 검정 통계량이 관찰한 것 이상으로 극단적일 확률입니다(Greenland et al., 2016; NIST/SEMATECH, n.d.).

100번 던져 앞면이 60번 나왔을 때의 p값은, 공정한 동전을 독립적으로 100번 던져 앞면이 60번 이상이거나 40번 이하일 확률입니다. 약 0.057입니다.

p값이 작으면 데이터가 $H_0$를 포함한 모형과 잘 맞지 않는다는 뜻입니다. 데이터를 보기 **전에** 기준 $\alpha$(흔히 0.05)를 정해 두었다면, $p \le \alpha$일 때 $H_0$를 **기각**(reject)합니다. $H_0$와 다른 가정들이 참일 때, 이 방법이 잘못 기각하는 것은 반복한 연구 중 많아야 $\alpha$의 비율입니다.

| p값이 뜻하지 **않는** 것 | 이유 |
|---|---|
| "데이터를 보았을 때 $H_0$가 참일 확률" | $H_0$가 참이라고 **가정하고** 계산한 값입니다. |
| "우연만으로 결과가 나왔을 확률" | 그것은 가정들이 성립할 확률인데, 그 가정들은 이미 전제한 것입니다. |
| "1 − p는 효과가 진짜일 확률" | 계산 어디에서도 그런 확률은 나오지 않습니다. |
| "p > 0.05이면 효과가 없음이 입증됨" | 데이터가 너무 적어 알 수 없는 것일 수 있습니다. |
| "p가 작으면 효과가 크거나 중요함" | 데이터가 많으면 아주 작은 차이도 작은 p값을 냅니다. |
| "반복 연구가 성공할 확률" | p값은 $H_0$ 아래에서 이번 데이터를 설명할 뿐, 앞으로의 연구를 말하지 않습니다. |

(Greenland et al., 2016; Wasserstein and Lazar, 2016)

p값이 기준을 넘었는지만이 아니라 효과의 크기와 그 구간을 함께 보고합니다(Wasserstein and Lazar, 2016).

여러 가지를 검정하면 우연히 무언가를 찾게 됩니다. 참인 귀무가설 20개를 $\alpha = 0.05$로 서로 독립적으로 검정하면, 하나 이상 기각할 확률은 많아야 $1 - 0.95^{20}$, 약 0.64이며, 각 검정의 기각 확률이 정확히 0.05이면 이 값이 됩니다. 결과를 본 뒤에 무엇을 보고할지 고르면 p값은 사람을 속이게 됩니다.

### 부트스트랩

중앙값처럼 많은 통계량에는 표준 오차의 간단한 공식이 없습니다. **부트스트랩**(bootstrap)은 가진 표본에서 다시 뽑아, 새 표본을 뽑는 일을 흉내 냅니다(Efron, 1979).

1. 표본에서 값 $n$개를 **복원 추출**(with replacement)합니다. 같은 값이 여러 번 뽑힐 수 있습니다.
2. 새 표본의 통계량을 계산합니다.
3. 여러 번 반복합니다. 결과들이 퍼진 정도가 통계량이 퍼진 정도를 추정합니다.

근사 95% 구간을 얻으려면 결과를 정렬해 양 끝에서 2.5%씩 잘라 내는 값을 택합니다. 이것이 **백분위수**(percentile) 방법입니다(NIST/SEMATECH, n.d.).

> **단순화 (Simplification):** 부트스트랩은 표본을 모집단처럼 다룹니다. 표본에 없는 정보를 만들어 낼 수 없으므로, 아주 작은 표본, 최댓값 같은 극단값, 서로 의존하는 데이터에는 잘 맞지 않습니다. 구간은 근사값입니다.

## 단계별 설명

어떤 모델이 서로 독립인 시험 문제 100개 중 70개를 맞혔습니다.

| 단계 | 계산 | 값 |
|---|---|---|
| 추정값 | $\hat{p} = 70/100$ | 0.7 |
| 표준 오차 | $\sqrt{0.7 \times 0.3 / 100}$ | 0.0458 |
| 오차 한계 | $1.96 \times 0.0458$ | 0.0898 |
| 95% 구간 | $0.7 \pm 0.0898$ | 0.610–0.790 |

올바른 읽기: "추정값은 0.70입니다. 문제가 서로 독립이라고 가정하고 정규 근사로 계산한 95% 구간은 0.61–0.79입니다." 68개를 맞힌 둘째 모델은 이 범위의 한참 안쪽에 있습니다. 두 모델을 비교하려면 차이 자체에 대한 방법이 필요합니다(16-03 통계적 평가).

## 기본 원리부터 구현하기

아래 내용을 `statistics_demo.py`로 저장합니다. 데이터는 모두 지어낸 것입니다. 처음 보는 Python 문법이 있습니다.

| 코드 | 뜻 |
|---|---|
| `math.fsum(values)` | 모든 Python 버전에서 같은 결과를 주는 정확한 소수 덧셈 |
| `math.sqrt(x)`, `math.log(x)` | 제곱근과 자연로그 |
| `sorted(data)` | 오름차순으로 정렬한 새 리스트 |
| `n // 2` | 나머지를 버리는 나눗셈 |
| `sum(1 for _ in range(n) if condition)` | 조건이 참인 횟수를 셈 |
| `data[int(random.random() * len(data))]` | 무작위로 고른 항목 하나 |
| `low <= p <= high` | `p`가 두 값 사이에 있으면 참 |
| `f"{value:.2g}"` | `value`를 유효 숫자 2자리로 씀 |
| `bootstrap(times, mean, 10000)` | 함수 `mean`을 넘기면 안에서 `statistic`이라는 이름으로 호출함 |

```python
import math
import random

# 요청 20개의 대기 시간, 단위는 밀리초(지어낸 값)
times = [12, 15, 11, 19, 14, 13, 22, 16, 12, 95, 17, 15, 13, 18, 14, 21, 16, 12, 14, 23]


def mean(data):
    return sum(data) / len(data)


def median(data):
    ordered = sorted(data)
    half = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[half]
    return (ordered[half - 1] + ordered[half]) / 2


def sample_variance(data):
    center = mean(data)
    return math.fsum((x - center) ** 2 for x in data) / (len(data) - 1)


s = math.sqrt(sample_variance(times))
print("mean", mean(times), "median", median(times))
print("sd", round(s, 3), "standard error", round(s / math.sqrt(len(times)), 3))


# 100번 중 70번 성공의 최대 가능도
def log_likelihood(p, k, n):
    return k * math.log(p) + (n - k) * math.log(1 - p)


for p in [0.6, 0.7, 0.8]:
    slope = 70 / p - 30 / (1 - p)
    h = 1e-6
    numerical = (log_likelihood(p + h, 70, 100) - log_likelihood(p - h, 70, 100)) / (2 * h)
    print("p", p, "log-likelihood", round(log_likelihood(p, 70, 100), 3),
          "slope", round(slope, 3) + 0.0,
          "check", math.isclose(slope, numerical, abs_tol=1e-4))


def interval(k, n):
    share = k / n
    margin = 1.96 * math.sqrt(share * (1 - share) / n)
    return share - margin, share + margin


low, high = interval(70, 100)
print("interval", round(low, 3), round(high, 3))


# 이 절차는 참값을 얼마나 자주 포함합니까?
def coverage(true_p, n, repeats):
    hits = 0
    for _ in range(repeats):
        k = sum(1 for _ in range(n) if random.random() < true_p)
        low, high = interval(k, n)
        if low <= true_p <= high:
            hits = hits + 1
    return hits / repeats


random.seed(0)
print("coverage p=0.7 n=100", coverage(0.7, 100, 2000))
print("coverage p=0.95 n=20", coverage(0.95, 20, 2000))


# 공정한 동전의 정확한 양측 p값
def p_value(k, n):
    distance = abs(2 * k - n)
    ways = 1  # 앞면이 0번 나오는 경우의 수
    extreme = 0
    for heads in range(n + 1):
        if abs(2 * heads - n) >= distance:
            extreme = extreme + ways
        ways = ways * (n - heads) // (heads + 1)
    return extreme / 2 ** n


for k, n in [(60, 100), (600, 1000), (5100, 10000)]:
    print("heads", k, "of", n, "share", k / n, "p-value", f"{p_value(k, n):.2g}")


# 부트스트랩
def bootstrap(data, statistic, repeats):
    results = []
    for _ in range(repeats):
        resample = [data[int(random.random() * len(data))] for _ in data]
        results.append(statistic(resample))
    results.sort()
    cut = repeats * 25 // 1000  # 2.5퍼센트
    return results[cut], results[repeats - 1 - cut]


random.seed(1)
print("bootstrap interval of the mean", bootstrap(times, mean, 10000))
```

**예상 출력**

```text
mean 19.6 median 15.0
sd 18.08 standard error 4.043
p 0.6 log-likelihood -63.247 slope 41.667 check True
p 0.7 log-likelihood -61.086 slope 0.0 check True
p 0.8 log-likelihood -63.903 slope -62.5 check True
interval 0.61 0.79
coverage p=0.7 n=100 0.955
coverage p=0.95 n=20 0.632
heads 60 of 100 share 0.6 p-value 0.057
heads 600 of 1000 share 0.6 p-value 2.7e-10
heads 5100 of 10000 share 0.51 p-value 0.047
bootstrap interval of the mean (14.5, 28.35)
```

> **관찰 (Observation):** 이 실행(위의 코드 블록)에서 $p = 0.7$, $n = 100$이면 구간의 약 95%가 참값을 포함하고, $p = 0.95$, $n = 20$이면 95%보다 훨씬 적습니다. 작은 표본에서는 간단한 공식이 약속을 지키지 못합니다.

p값을 출력한 세 줄은 두 가지를 보여 줍니다. 비율 0.60은 100번과 1000번에서 같지만, 데이터가 많을수록 p값은 훨씬 작습니다. 비율 0.51은 0.5와의 차이가 작은데도 10,000번에서는 p값이 0.05보다 작습니다.

평균의 부트스트랩 구간은 넓고 평균을 중심으로 대칭이 아닙니다. 95 ms인 대기 시간 하나 때문입니다.

이 프로그램은 무작위성에 `random.random()`만 씁니다. Python은 같은 시드에서 그 수열을 똑같이 유지합니다(Python Software Foundation, 2026).

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "내 구간에 $p$가 있을 확률이 95%" | 절차의 95%를 결과 하나로 옮김 | 그 방법이 반복의 95%에서 참값을 포함한다고 말합니다 |
| "p = 0.03이니 가설 $H_0$의 확률은 3%" | p값을 거꾸로 읽음 | $H_0$를 가정한 데이터의 확률입니다 |
| "유의하지 않으니 차이가 없음" | 증거의 부재를 부재의 증거로 읽음 | 구간을 봅니다. 어떤 값이 아직 양립하는지 보여 줍니다 |
| $p < 0.05$가 되자마자 멈춤 | 표본 크기가 결과에 좌우됨 | 크기와 검정을 미리 정합니다 |
| 여러 지표 중 하나만 보고함 | 결과를 보고 고름 | 수행한 검정을 모두 보고합니다 |
| 시험 문제를 모델 선택에 다시 씀 | 표본이 선택과 독립이 아니게 됨 | 최종 평가용 데이터를 따로 둡니다 |

## 요약

- 표본에서 계산한 통계량은 표본마다 달라집니다. 표준 오차는 그 정도를 잽니다.
- 최대 가능도는 데이터가 나올 확률이 가장 높은 매개변수를 고릅니다. 비율이면 $k/n$입니다.
- 95% 신뢰 구간은, 가정이 성립하면 반복의 95%에서 참값을 포함하는 방법에서 나옵니다. 구간 하나에 95%의 확률을 주지는 않습니다.
- p값은 귀무가설과 다른 가정을 전제로, 결과가 그만큼 이상 극단적일 확률입니다. 가설이 참일 확률도, 효과의 크기도 아닙니다.
- 부트스트랩은 데이터를 복원 추출해 불확실성을 추정합니다.

## 연습 문제

1. ★ 2, 4, 4, 10의 평균, 중앙값, 표본 분산을 구하십시오.
2. ★ 10번의 시행에서 7번 성공했습니다. $p$의 최대 가능도 추정값과 추정한 표준 오차를 구하십시오.
3. ★★ 참입니까, 거짓입니까? (a) 0.61–0.79라는 95% 구간은 $p$가 0.95의 확률로 그 안에 있다는 뜻입니다. (b) $p = 0.03$은 $H_0$가 참일 확률이 0.03이라는 뜻입니다. (c) $p = 0.4$는 효과가 없음을 보여 줍니다. (d) $H_0$와 모든 가정이 참이면, $\alpha = 0.05$의 검정은 반복의 많아야 5%에서 기각합니다.
4. ★★ 값 100개일 때 평균의 표준 오차가 2입니다. 표준 오차를 1로 만들려면 값이 약 몇 개 필요합니까?
5. ★★ 공정한 동전을 10번 던져 앞면이 9번 나왔을 때의 양측 p값을 손으로 계산하십시오.
6. ★★★ `statistics_demo.py`에서 `random.seed(1)`로 대기 시간의 중앙값의 부트스트랩 구간을 계산하고, 평균의 구간과 비교하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

평균은 5, 중앙값은 4입니다. 편차 제곱의 합은 $9 + 1 + 1 + 25 = 36$이므로 표본 분산은 $36/3 = 12$입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$\hat{p} = 0.7$이고 표준 오차는 $\sqrt{0.7 \times 0.3 / 10}$, 약 0.145입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

(a) 거짓입니다. 0.95는 방법의 것이지 이 구간의 것이 아닙니다. (b) 거짓입니다. p값은 $H_0$를 가정하고 계산합니다. (c) 거짓입니다. 데이터가 너무 적을 수 있습니다. (d) 참입니다. 수준 $\alpha$가 뜻하는 바입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

표준 오차는 $1/\sqrt{n}$에 비례해 줄어드므로, 절반으로 만들려면 값이 4배, 약 400개 필요합니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

5에서 9만큼 이상 떨어진 결과는 앞면 0, 1, 9, 10번입니다. 경우의 수는 $2^{10} = 1024$ 중 $1 + 10 + 10 + 1 = 22$이므로 $p = 22/1024$, 약 0.021입니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

`statistics_demo.py`의 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
random.seed(1)
print("bootstrap interval of the median", bootstrap(times, median, 10000))
```

**예상 출력**

```text
bootstrap interval of the median (13.5, 17.5)
```

중앙값의 구간은 평균의 구간보다 훨씬 좁습니다. 큰 값 하나는 중앙값에 거의 영향을 주지 않습니다. 두 구간은 서로 다른 질문, 곧 전형적인 요청과 요청당 평균 비용에 답합니다.

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 경험 평균과 공분산, 편향 및 불편 형태(Sec. 6.4.2), 최대 가능도 추정량(Sec. 8.3), 최대 가능도와 가능도의 로그(Sec. 8.3.1). 무료 PDF, 2024-01-15 초안.
- Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics*, 7(1), 1–26. https://doi.org/10.1214/aos/1176344552
  - Supports: 부트스트랩, 관찰한 표본에서의 복원 추출, 반복으로 표집 분포를 근사하는 방법(Secs. 1, 2).
- Greenland, S., Senn, S. J., Rothman, K. J., Carlin, J. B., Poole, C., Goodman, S. N., and Altman, D. G. (2016). Statistical tests, P values, confidence intervals, and power: a guide to misinterpretations. *European Journal of Epidemiology*, 31(4), 337–350. https://doi.org/10.1007/s10654-016-0149-3 · https://pmc.ncbi.nlm.nih.gov/articles/PMC4877414/
  - Supports: p값과 신뢰 구간의 뜻과 흔한 오해. 겹치는 구간과 모형의 모든 가정의 역할 포함(단일 p값, p값의 비교와 예측, 신뢰 구간의 오해를 다룬 절).
- NIST/SEMATECH. (n.d.). *e-Handbook of statistical methods*. National Institute of Standards and Technology. https://doi.org/10.18434/M32189 (accessed 2026-12-22)
  - Supports: 신뢰 수준은 여러 표본에 걸친 방법의 성질이라는 점([Sec. 1.3.5.2](https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm), [archived copy](https://web.archive.org/web/20261220141118/https://www.itl.nist.gov/div898/handbook/eda/section3/eda352.htm)), 비율의 윌슨 구간([Sec. 7.2.4.1](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), [archived copy](https://web.archive.org/web/20261218102834/https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm)), 귀무가설, 검정 통계량, 기각([Sec. 7.1.3](https://www.itl.nist.gov/div898/handbook/prc/section1/prc13.htm), [archived copy](https://web.archive.org/web/20261213083345/https://itl.nist.gov/div898/handbook/prc/section1/prc13.htm)), 복원 추출과 정렬한 결과에서 구간의 한계를 얻는 방법([Sec. 1.3.3.4](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), [archived copy](https://web.archive.org/web/20261107003710/https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm)).
- Python Software Foundation. (2026). *random — Generate pseudo-random numbers* (Python 3.14 documentation). https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: 고정한 시드에서 `random.random()`이 재현된다는 점("Notes on Reproducibility" 절).
- Wasserstein, R. L., and Lazar, N. A. (2016). The ASA statement on p-values: context, process, and purpose. *The American Statistician*, 70(2), 129–133. https://doi.org/10.1080/00031305.2016.1154108 · https://www.amstat.org/asa/files/pdfs/p-valuestatement.pdf
  - Supports: p값에 관한 여섯 가지 원칙. 가설의 확률이나 효과의 크기를 재지 않는다는 점과 완전한 보고의 필요 포함.

## 관련 장

- [03-07 확률](07-probability.md)
- 03-09 정보 이론
- 16-03 통계적 평가

[← 03-07 확률](07-probability.md) · [03부](README.md) · 03-09 정보 이론 →
