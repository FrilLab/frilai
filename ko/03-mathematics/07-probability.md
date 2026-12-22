# 확률

**한국어** · [English](../../en/03-mathematics/07-probability.md)

[← 03-06 다변수 미적분](06-multivariable-calculus.md) · [03부](README.md) · [03-08 통계 →](08-statistics.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 결과, 사건, 확률로 무작위 실험 설명하기
- 결합 표를 읽고 주변 확률과 조건부 확률 계산하기
- 두 사건이 독립인지 판정하기
- 베이즈 정리를 쓰고 기저율이 왜 중요한지 설명하기
- 확률 변수의 기댓값과 분산을 계산하고 모의실험으로 확인하기

## 선수 지식

- [02-02 파이썬 자료 구조](../02-programming/02-python-data-structures.md)
- [03-01 표기법과 함수](01-notation-and-functions.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 몇 초 안에 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다.

## 시작하기 전에

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 절차를 따릅니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

메시지 거르개는 어떤 메시지가 스팸인지 확신할 수 없습니다. 다음 단어를 내놓는 모델도 어떤 단어가 올지 확신할 수 없습니다. **확률**(probability)은 얼마나 확신하는지를 분명한 규칙을 따르는 수로 말하는 언어입니다.

이 장에는 놀라운 사실 하나가 흐릅니다. 불량품의 90%를 잡아내고 거짓 경보를 드물게 내는 검출기도, 경보를 낼 때 대부분 틀릴 수 있습니다. 불량품이 드물기 때문입니다. 얼마나 드문지를 무시하는 것은 흔하고 값비싼 실수입니다.

## 핵심 용어

- 확률 변수(random variable)
- 확률 분포(probability distribution)
- 조건부 확률(conditional probability)
- 독립(independence)
- 베이즈 정리(Bayes' rule)
- 기저율(base rate)
- 기댓값(expected value)
- 분산(variance)

## 개념과 정의

### 결과와 사건

**무작위 실험**(random experiment)은 주사위 던지기처럼 결과를 미리 알 수 없는 일입니다. 가능한 결과 하나를 **결과**(outcome)라고 하고, 모든 결과의 집합을 **표본 공간**(sample space) $\Omega$라고 합니다. **사건**(event)은 "눈이 짝수", 곧 $\lbrace 2, 4, 6 \rbrace$처럼 결과들의 집합입니다.

확률 $P$는 각 사건에 0에서 1 사이의 수를 주며, $P(\Omega) = 1$입니다. 두 사건이 함께 일어날 수 없으면, 둘 중 하나가 일어날 확률은 두 확률의 합입니다. 따라서 $P(\text{not } A) = 1 - P(A)$입니다. 어떤 두 사건에도 다음이 성립합니다.

$$
P(A \text{ or } B) = P(A) + P(B) - P(A \text{ and } B)
$$

말로 하면, $P(A)$와 $P(B)$를 더하면 겹치는 결과를 두 번 세므로 한 번 빼 줍니다.

모든 결과가 똑같이 일어날 만하면 $P(A)$는 $A$의 결과 수를 $\Omega$의 결과 수로 나눈 것입니다. 공정한 주사위에서 $P(\text{even}) = 3/6$입니다.

### 확률 변수와 분포

> **정의 (Definition): 확률 변수**
> **확률 변수**는 각 결과에 수(또는 레이블)를 주는 함수입니다. 그 **확률 분포**는 각 값이 얼마나 일어날 만한지를 말합니다(Deisenroth et al., 2020, Sec. 6.1.2, 6.2).

주사위 두 개의 합 $S$는 확률 변수입니다. $P(S = 2) = 1/36$이고 $P(S = 7) = 6/36$입니다. 값이 띄엄띄엄한 변수는 값과 확률의 목록으로 분포가 완전히 정해지며, 확률의 합은 1입니다.

> **단순화 (Simplification):** 값이 띄엄띄엄한(**이산**) 변수를 다룹니다. 시간처럼 구간의 어떤 값이든 가질 수 있는 **연속** 변수는 값 하나가 정확히 나올 확률이 0이므로 구간의 확률을 묻고, 그 확률은 **밀도**(density)를 적분해 구합니다(Deisenroth et al., 2020, Sec. 6.2.2). 아래 프로그램은 연속 변수 하나를 씁니다. `random.random()`은 0 이상 1 미만의 수를 돌려주며, 길이가 같은 구간은 모두 똑같이 나올 만합니다. 따라서 0.3보다 작을 확률은 0.3입니다.

### 결합 확률, 주변 확률, 조건부 확률

메시지 20개를 지어낸 표입니다. 각 메시지가 스팸인지, "free"라는 단어가 있는지를 셌습니다.

| | "free" 있음 | "free" 없음 | 합계 |
|---|---|---|---|
| 스팸 | 6 | 2 | 8 |
| 스팸 아님 | 3 | 9 | 12 |
| 합계 | 9 | 11 | 20 |

메시지 하나를 무작위로 고릅니다. 두 가지가 동시에 성립할 확률이 **결합 확률**(joint probability)입니다. $P(\text{spam and free}) = 6/20$입니다. 가장자리의 합계는 **주변 확률**(marginal probability)을 줍니다. $P(\text{spam}) = 8/20$입니다. 다른 변수에 대해 더한 것이며, 이를 **합의 규칙**(sum rule)이라고 합니다.

> **정의 (Definition): 조건부 확률**
> $B$가 일어났을 때 $A$의 확률은
> $P(A \mid B) = P(A \text{ and } B) / P(B)$이며, $P(B) > 0$이어야 합니다(Deisenroth et al., 2020, Sec. 6.2, 6.3).

말로 하면, $B$가 참인 경우만 남기고 그중 $A$도 참인 비율을 묻습니다. "free"가 있는 메시지 9개 중 6개가 스팸이므로 $P(\text{spam} \mid \text{free}) = 6/9 = 2/3$입니다.

순서가 중요합니다. $P(\text{free} \mid \text{spam}) = 6/8 = 3/4$는 다른 질문에 답하는 다른 수입니다.

정의를 뒤집으면 **곱의 규칙**(product rule) $P(A \text{ and } B) = P(A \mid B) P(B)$가 됩니다.

### 독립

> **정의 (Definition): 독립**
> $P(A \text{ and } B) = P(A) P(B)$이면 사건 $A$와 $B$는 **독립**입니다(Deisenroth et al., 2020, Sec. 6.4.5).

$P(B) > 0$이면 이는 $P(A \mid B) = P(A)$라는 말입니다. $B$를 알아도 $A$에 대해 달라지는 것이 없습니다. 위 표에서 $P(\text{spam}) P(\text{free}) = 0.4 \times 0.45 = 0.18$인데 $P(\text{spam and free}) = 0.3$입니다. 따라서 독립이 아닙니다. 그 단어는 스팸에 대해 무언가를 알려 줍니다.

## 수학적 기초

### 베이즈 정리

곱의 규칙은 두 가지로 쓸 수 있습니다. $P(H \mid E) P(E) = P(E \mid H) P(H)$입니다. 0보다 커야 하는 $P(E)$로 나눕니다.

$$
P(H \mid E) = \frac{P(E \mid H) P(H)}{P(E)}
$$

여기에서 $H$는 가설이고 $E$는 증거입니다. 각 부분의 이름은 다음과 같습니다(Deisenroth et al., 2020, Sec. 6.3).

| 부분 | 이름 | 뜻 |
|---|---|---|
| $P(H)$ | 사전 확률(prior) | 증거를 보기 전에 $H$가 일어날 만한 정도. 집단 안의 어떤 상태라면 **기저율** |
| $P(E \mid H)$ | 가능도(likelihood) | $H$가 증거를 얼마나 잘 설명하는가 |
| $P(E)$ | 증거(evidence) | 그 증거가 나올 전체 확률 |
| $P(H \mid E)$ | 사후 확률(posterior) | 증거를 본 뒤에 $H$가 일어날 만한 정도 |

경우가 $H$와 $H$가 아닌 것 둘뿐이면, 합과 곱의 규칙에서 다음이 나옵니다.

$$
P(E) = P(E \mid H) P(H) + P(E \mid \text{not } H) P(\text{not } H)
$$

### 기댓값과 분산

> **정의 (Definition): 기댓값과 분산**
> 이산 확률 변수 $X$의 **기댓값**은 $\mathbb{E}[X] = \sum_x x P(X = x)$이고, **분산**은 $\mathrm{Var}(X) = \mathbb{E}[(X - \mathbb{E}[X])^2]$입니다(Deisenroth et al., 2020, Sec. 6.4.1).

말로 하면, 기댓값은 확률을 가중치로 한 값의 평균입니다. 분산은 기댓값에서 떨어진 거리의 제곱의 평균이므로 퍼진 정도를 잽니다. 분산의 제곱근인 **표준 편차**(standard deviation)는 $X$와 단위가 같습니다.

공정한 주사위에서 $\mathbb{E}[X] = (1 + 2 + 3 + 4 + 5 + 6)/6 = 3.5$입니다. 주사위에는 3.5가 나오지 않습니다. 기댓값은 가능한 값이 아닐 수 있습니다.

기댓값은 $X$와 $Y$가 독립이든 아니든 $\mathbb{E}[X + Y] = \mathbb{E}[X] + \mathbb{E}[Y]$로 더해집니다. $X$와 $Y$가 **독립**이면 분산도 더해집니다(Deisenroth et al., 2020, Sec. 6.4).

확률 $p$로 1이고 그 밖에는 0인 변수는 $\mathbb{E}[X] = p$, $\mathrm{Var}(X) = p(1 - p)$입니다.

## 단계별 설명

한 공장에 불량 부품 검출기가 있습니다. 수는 지어낸 것입니다.

- 부품의 1%가 불량입니다: $P(F) = 0.01$. 이것이 기저율입니다.
- 불량 부품의 90%에 경보를 냅니다: $P(\text{flag} \mid F) = 0.9$.
- 정상 부품의 5%에도 경보를 냅니다: $P(\text{flag} \mid \text{not } F) = 0.05$.

어떤 부품에 경보가 울렸습니다. 그 부품이 불량일 확률은 얼마입니까? 부품 10,000개를 상상해 봅니다.

| | 부품 수 | 경보 |
|---|---|---|
| 불량 | 100 | 90 |
| 정상 | 9900 | 495 |
| 합계 | 10000 | 585 |

경보가 울린 585개 중 불량은 90개뿐입니다. $90/585 = 2/13$, 약 15%입니다. 베이즈 정리도 같은 답을 줍니다.

$$
P(F \mid \text{flag}) = \frac{0.9 \times 0.01}{0.9 \times 0.01 + 0.05 \times 0.99} = \frac{0.009}{0.0585} = \frac{2}{13}
$$

거짓 경보는 수가 많은 정상 부품에서 옵니다. 부품의 절반이 불량이었다면 같은 검출기의 경보 중 약 95%가 맞았을 것입니다. 답은 검출기만이 아니라 기저율에도 달려 있습니다.

## 기본 원리부터 구현하기

아래 내용을 `probability.py`로 저장합니다. 먼저 분수로 정확히 계산하고, 다음에 모의실험을 합니다. 처음 보는 Python 문법이 있습니다.

| 코드 | 뜻 |
|---|---|
| `from fractions import Fraction` | 모듈에서 도구 하나를 가져옴. `Fraction(1, 100)`은 정확한 수 1/100 |
| `sum(x * p for x, p in table.items())` | `sum` 안의 리스트 컴프리헨션과 같지만 리스트를 만들지 않음 |
| `random.seed(0)` | 난수열을 정해진 곳에서 시작하므로 실행할 때마다 같은 수가 나옴 |
| `random.random()` | 0 이상 1 미만의 다음 수 |
| `int(number)` | 양수의 소수점 아래를 버림 |
| `for _ in range(n)` | `n`번 반복함. `_`는 세는 변수를 쓰지 않는다는 표시 |
| `wanted_class=None`, `is not None` | `None`은 "값을 주지 않음"이며, `is not None`은 값을 주었는지 묻음 |
| `continue` | 이번 반복의 나머지를 건너뜀 |
| `0.9 if faulty else 0.05` | 조건에 따라 고른 두 값 중 하나 |

```python
import random
from fractions import Fraction

# (분류, 단어 포함 여부)의 결합 빈도
counts = {
    ("spam", True): 6, ("spam", False): 2,
    ("ham", True): 3, ("ham", False): 9,
}
total = sum(counts.values())


def probability(wanted_class=None, wanted_word=None):
    matching = 0
    for (kind, has_word), count in counts.items():
        if wanted_class is not None and kind != wanted_class:
            continue
        if wanted_word is not None and has_word != wanted_word:
            continue
        matching = matching + count
    return Fraction(matching, total)


p_spam = probability(wanted_class="spam")
p_word = probability(wanted_word=True)
p_both = probability("spam", True)
print("P(spam)", p_spam)
print("P(free)", p_word)
print("P(spam and free)", p_both)
print("P(spam | free)", p_both / p_word)
print("P(free | spam)", p_both / p_spam)
print("independent", p_both == p_spam * p_word)


def posterior(prior, p_flag_if_true, p_flag_if_false):
    evidence = p_flag_if_true * prior + p_flag_if_false * (1 - prior)
    return p_flag_if_true * prior / evidence


hit = Fraction(9, 10)
false_alarm = Fraction(1, 20)
for base_rate in [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)]:
    answer = posterior(base_rate, hit, false_alarm)
    print("base rate", base_rate, "posterior", answer, round(float(answer), 4))

# 공정한 주사위 하나의 기댓값과 분산
die = {face: Fraction(1, 6) for face in range(1, 7)}
mean = sum(face * p for face, p in die.items())
variance = sum((face - mean) ** 2 * p for face, p in die.items())
print("mean", mean, "variance", variance)

# 모의실험: 주사위를 여러 번 던집니다
random.seed(0)
for n in [100, 10000, 100000]:
    rolls = [int(random.random() * 6) + 1 for _ in range(n)]
    average = sum(rolls) / n
    spread = sum((r - average) * (r - average) for r in rolls) / n
    print("rolls", n, "average", round(average, 3), "variance", round(spread, 3))

# 검출기의 모의실험
random.seed(1)
flagged = 0
flagged_and_faulty = 0
for _ in range(100000):
    faulty = random.random() < 0.01
    limit = 0.9 if faulty else 0.05
    if random.random() < limit:
        flagged = flagged + 1
        if faulty:
            flagged_and_faulty = flagged_and_faulty + 1
print("flagged", flagged, "of which faulty", flagged_and_faulty)
print("share", round(flagged_and_faulty / flagged, 4))
```

**예상 출력**

```text
P(spam) 2/5
P(free) 9/20
P(spam and free) 3/10
P(spam | free) 2/3
P(free | spam) 3/4
independent False
base rate 1/100 posterior 2/13 0.1538
base rate 1/10 posterior 2/3 0.6667
base rate 1/2 posterior 18/19 0.9474
mean 7/2 variance 35/12
rolls 100 average 3.99 variance 2.51
rolls 10000 average 3.5 variance 2.888
rolls 100000 average 3.497 variance 2.925
flagged 5810 of which faulty 900
share 0.1549
```

> **관찰 (Observation):** 이 실행(위의 코드 블록)에서 주사위 눈의 평균은 100번보다 100,000번 던졌을 때 3.5에 더 가깝고, 경보가 울린 부품 중 불량의 비율은 $2/13 \approx 0.1538$에 가깝습니다. 모의실험은 정확한 확률이 아니라 추정값을 주며, 시드를 바꾸면 조금 다른 값이 나옵니다.

Python은 같은 시드에서 `random.random()`이 같은 수열을 낸다고 보장합니다. `random` 모듈의 다른 함수는 버전에 따라 달라질 수 있습니다(Python Software Foundation, 2026). 그래서 이 프로그램은 주사위 눈을 `random.random()`으로 만듭니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 경보를 "불량일 확률 90%"로 읽음 | $P(\text{flag} \mid F)$를 $P(F \mid \text{flag})$로 착각함 | 기저율과 함께 베이즈 정리를 씁니다 |
| "A 또는 B"의 확률이 1을 넘음 | 겹치는 부분을 두 번 셈 | $P(A \text{ and } B)$를 뺍니다 |
| 관련 있는 두 사건의 확률을 그냥 곱함 | 독립이라고 가정함 | $P(A \mid B) P(B)$를 씁니다 |
| "함께 일어날 수 없음"을 "독립"으로 읽음 | 두 개념을 혼동함 | $A$와 $B$가 서로 배타적이고 확률이 모두 양수이면 **종속**입니다 |
| 앞면이 여러 번 나온 뒤 "뒷면이 나올 차례"라고 함 | 독립인 던지기는 기억이 없음 | 공정한 동전의 다음 던지기는 여전히 1/2입니다 |
| 한 곳의 기저율을 다른 곳에 씀 | 대상 집단이 달라짐 | 적용할 대상의 기저율을 씁니다 |

## 요약

- 확률은 사건에 주는 0에서 1 사이의 수입니다. 확률 변수는 결과에 수를 주며 분포를 가집니다.
- $P(A \mid B) = P(A \text{ and } B) / P(B)$이며, 이는 $P(B \mid A)$가 아닙니다.
- 독립인 사건은 $P(A \text{ and } B) = P(A) P(B)$를 만족합니다.
- 베이즈 정리는 사전 확률과 가능도로 사후 확률을 만듭니다. 드문 상태는 불완전한 검사 한 번 뒤에도 꽤 가능성이 낮을 수 있습니다.
- 기댓값은 가중 평균이고 분산은 퍼진 정도입니다. 모의실험으로 둘을 근사적으로 확인할 수 있습니다.

## 연습 문제

1. ★ 공정한 동전 두 개를 던집니다. 앞면이 하나 이상 나올 확률은 얼마입니까?
2. ★ $X$는 확률 0.5로 0, 확률 0.3으로 1, 확률 0.2로 5입니다. $\mathbb{E}[X]$와 $\mathrm{Var}(X)$를 구하십시오.
3. ★★ 메시지 표에서 $P(\text{spam} \mid \text{no free})$와 $P(\text{no free} \mid \text{spam})$을 구하십시오.
4. ★★ 위의 검출기에서 기저율이 10%일 때 $P(F \mid \text{flag})$를 계산하십시오. 이어서 기저율이 1%일 때 경보가 **울리지 않은** 부품이 불량일 확률을 구하십시오.
5. ★★ 공정한 주사위 두 개를 던집니다. "첫째 주사위가 3"은 "합이 7"과 독립입니까? "합이 8"과는 독립입니까?
6. ★★★ 같은 비율을 가진 둘째 검출기도 그 부품에 경보를 냈습니다. 부품의 불량 여부를 알 때 두 검출기의 오류가 서로 독립이라고 가정하십시오. `probability.py`에서 첫째 사후 확률을 새 사전 확률로 써서 기저율 1%의 사후 확률을 계산하십시오. 이 가정은 언제 깨질 수 있습니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

반대 사건은 "둘 다 뒷면"이며 확률은 $1/4$입니다. 따라서 답은 $1 - 1/4 = 3/4$입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$\mathbb{E}[X] = 0.3 + 1.0 = 1.3$입니다. $\mathbb{E}[X^2] = 0.3 + 5 = 5.3$입니다. 분산은 $\mathbb{E}[X^2] - \mathbb{E}[X]^2 = 5.3 - 1.69 = 3.61$로도 계산할 수 있습니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

"free"가 없는 메시지 11개 중 2개가 스팸이므로 $2/11$입니다. 스팸 8개 중 2개에 그 단어가 없으므로 $1/4$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

10%일 때 $0.09 / (0.09 + 0.045) = 2/3$입니다. 1%일 때 경보가 없는 부품은 $P(\text{no flag and } F) = 0.01 \times 0.1 = 0.001$, $P(\text{no flag and not } F) = 0.99 \times 0.95 = 0.9405$입니다. 따라서 확률은 $0.001 / 0.9415$, 약 0.11%입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

$P(\text{first is 3 and sum is 7}) = 1/36 = 1/6 \times 1/6$이므로 독립입니다. $P(\text{sum is 8}) = 5/36$이고 $P(\text{first is 3 and sum is 8}) = 1/36$인데, 이는 $1/6 \times 5/36 = 5/216$이 아니므로 독립이 아닙니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

`probability.py`의 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
once = posterior(Fraction(1, 100), hit, false_alarm)
twice = posterior(once, hit, false_alarm)
print(once, twice, round(float(twice), 4))
```

**예상 출력**

```text
2/13 36/47 0.766
```

두 검출기의 경보가 일치하면 확률은 약 15%에서 약 77%로 올라갑니다. 두 검출기가 같은 것에 속으면, 가령 둘 다에게 불량처럼 보이는 얼룩이 있으면 가정이 깨집니다. 그러면 둘째 경보가 더해 주는 것이 적으며, 이 계산은 지나치게 확신합니다.

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 표본 공간, 사건, 확률 변수(Sec. 6.1.2), 이산 분포와 연속 분포(Sec. 6.2), 합의 규칙, 곱의 규칙, 베이즈 정리와 각 부분의 이름(Sec. 6.3), 기댓값, 분산, 확률 변수의 합, 독립(Sec. 6.4). 무료 PDF, 2024-01-15 초안.
- Python Software Foundation. (2026). *random — Generate pseudo-random numbers* (Python 3.14 documentation). https://docs.python.org/3.14/library/random.html (accessed 2026-12-22; [archived copy](https://web.archive.org/web/20261217211621/https://docs.python.org/3.14/library/random.html))
  - Supports: `random.random()`의 범위와, 고정한 시드에서 그 수열이 재현된다는 점("Real-valued distributions" 절과 "Notes on Reproducibility" 절).

## 관련 장

- [03-01 표기법과 함수](01-notation-and-functions.md)
- [03-08 통계](08-statistics.md)
- 03-09 정보 이론

[← 03-06 다변수 미적분](06-multivariable-calculus.md) · [03부](README.md) · [03-08 통계 →](08-statistics.md)
