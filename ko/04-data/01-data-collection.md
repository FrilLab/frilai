# 데이터 수집

**한국어** · [English](../../en/04-data/01-data-collection.md)

← 03-11 최적화 · [04부](README.md) · [04-02 데이터 정제 →](02-data-cleaning.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 수집 계획에서 모집단, 표집틀, 표본을 구별해 말하기
- 단순 무작위 표본과 층화 표본을 뽑고, 각각이 무엇을 바로잡고 무엇을 바로잡지 못하는지 설명하기
- 동의 범위가 목적에 맞는 기록만 남기기
- 데이터를 수집하는 시점에 출처, 방법, 동의, 라이선스 기록하기
- CC BY 4.0 같은 라이선스가 무엇을 요구하며 무엇은 해결해 주지 않는지 설명하기

## 선수 지식

- [02-02 파이썬 자료 구조](../02-programming/02-python-data-structures.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 35분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 Python 설정을 사용하십시오. `mkdir frilai-04-01`과 `cd frilai-04-01`을 차례로 입력해 폴더를 만들고, 각 파일을 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행하십시오. 이 장에 나오는 사람과 수는 모두 지어낸 것입니다.

## 동기와 직관

모델은 여러분이 준 예시에서 배우며, 그 밖의 것에서는 배우지 못합니다. 도서관 회원들이 책을 몇 권 읽는지 알고 싶은데 평일 오전에 안내 데스크에 있는 사람에게만 물었다고 가정하겠습니다. 멀리 사는 사람이나 낮에 일하는 사람은 거기에 거의 없습니다. 그 수는 전체 회원이 아니라 마침 만난 사람들을 설명합니다.

묻지 않은 사람의 답은 나중에 어떤 단계를 거쳐도 되살릴 수 없습니다. 다음과 같은 선택도 되돌리기 어렵습니다.

- **어디에 써도 되는가?** 사람들이 설문에는 동의했지만 모델 학습에는 동의하지 않았다면, 다시 묻지 않고서는 동의를 덧붙일 수 없습니다.
- **어디에서 왔는가?** 출처와 라이선스를 적어 두지 않은 파일은 1년 뒤에는 안전하게 쓰기 어려운 경우가 많습니다.

그래서 계획이 수집보다 먼저입니다.

## 핵심 용어

- 데이터셋(dataset)
- 모집단(population)
- 표본(sample)
- 표집틀(sampling frame)
- 표집 편향(sampling bias)
- 단순 무작위 표본(simple random sample)
- 층화 표본(stratified sample)
- 개인정보(personal data)
- 동의(consent)
- 라이선스(license)

## 개념과 정의

### 데이터의 출처

**데이터셋**(dataset)은 함께 사용하는 기록의 모음입니다. 기록은 보통 다음 출처 중 하나에서 옵니다.

| 출처 | 예 | 먼저 물어야 할 것 |
|---|---|---|
| 사람에게 묻기 | 설문지 | 무엇에 동의했는가? |
| 측정하거나 기록하기 | 센서 값, 내 사이트의 방문 기록 | 당사자가 알고 있는가? 사람에 관한 것이 있는가? |
| 다른 사람이 공개한 것 | 공개 데이터셋 | 어떤 라이선스이며 누가 만들었는가? |
| 웹 페이지에서 복사하기 | 게시물, 후기 | 권리는 누구에게 있으며, 사이트 약관과 법이 허용하는가? |

누구나 읽을 수 있는 페이지는 **공개적으로 보이는** 것입니다. 그렇다고 자유롭게 복사하거나 학습에 써도 된다는 뜻은 아닙니다.

### 모집단, 표집틀, 표본

> **정의 (Definition): 모집단, 표본, 표집틀**
> 모집단(population)은 알고 싶은 대상 전체입니다. 표본(sample)은 그중 실제로 수집한 일부입니다. 표집틀(sampling frame)은 표본을 뽑는 목록이나 절차입니다.

모집단의 모든 구성원에게서 수집하는 일은 대개 비용이 너무 크거나 불가능하므로, 모집단과 같은 특성을 지녀야 하는 표본을 수집합니다(Illowsky & Dean, 2023). 표집틀은 중요합니다. 틀에 없는 사람은 뽑힐 기회가 없기 때문입니다. 표집틀이 휴대전화 애플리케이션을 설치한 사람의 목록이라면, 이름을 아무리 많이 뽑아도 휴대전화가 없는 회원은 빠집니다.

> **정의 (Definition): 표집 편향**
> 표집 편향(sampling bias)은 데이터를 다루는 방식이 가정하는 것보다 모집단의 일부가 뽑힐 가능성이 낮을 때 생깁니다. 그러면 모집단에 대한 결론이 틀릴 수 있습니다(Illowsky & Dean, 2023).

### 뽑는 방법

아래의 처음 두 방법은 우연을 이용합니다. 세 번째는 그렇지 않습니다(Illowsky & Dean, 2023).

- **크기가 $n$인 단순 무작위 표본**(simple random sample): $n$명의 어떤 묶음도 뽑힐 가능성이 같습니다.
- **층화 표본**(stratified sample): 모집단을 층(stratum)이라는 그룹으로 나눈 다음, 각 그룹 안에서 무작위로 뽑습니다.
- **편의 표본**(convenience sample): 닿기 쉬운 사람을 그대로 씁니다. 심하게 치우칠 수 있습니다.

> **단순화 (Simplification):** 군집 표집이나 계통 표집 같은 다른 설계와, 추정값이 얼마나 불확실한지 계산하는 방법은 생략합니다. 불확실성은 03-08에서, 데이터의 편향은 04-05에서 다룹니다.

### 동의와 개인정보

> **정의 (Definition): 개인정보**
> 개인정보(personal data)는 살아 있는 사람을 직접, 또는 다른 정보와 결합해 알아보거나 알아볼 수 있는 정보입니다. 법마다 정확한 문구가 따로 있습니다(European Union, 2016; Republic of Korea, 2026a).

**동의**(consent)는 자기 데이터를 밝혀 둔 용도로 쓰는 데 대한 당사자의 승낙입니다. 모든 것을 덮는 칸 하나가 아닙니다. 유럽연합의 일반 데이터 보호 규정(General Data Protection Regulation, GDPR)은 동의를 자유롭게 이루어지고, 특정되며, 충분한 정보에 근거하고, 모호하지 않은 것으로서 진술이나 명확한 적극적 행위로 나타나는 것으로 정의합니다(European Union, 2016).

> **참고:** 다음 두 항목은 2026-12-22에 확인한 법 조문을 설명합니다. 법률 자문이 아니며 많은 조건과 예외를 생략했습니다. 최신 조문을 확인하고, 실제 사람이 관련되면 자격 있는 사람에게 물으십시오.

- **GDPR:** 동의는 개인정보를 처리할 수 있는 여러 법적 근거 중 하나입니다. 데이터는 목적에 필요한 것으로 제한해야 합니다("데이터 최소화"). 당사자는 언제든 동의를 철회할 수 있으며, 철회는 동의만큼 쉬워야 합니다(European Union, 2016).
- **대한민국 개인정보 보호법(Personal Information Protection Act, PIPA), 2026-09-11 시행본:** 동의는 수집할 수 있는 근거 중 하나입니다. 동의를 받을 때는 목적, 수집 항목, 보유 및 이용 기간, 동의를 거부할 권리와 거부에 따른 불이익을 알려야 합니다. 필요한 최소한만 수집할 수 있습니다. 만 14세 미만 아동은 법정대리인의 동의가 필요합니다. 당사자는 동의를 철회할 수 있습니다(Republic of Korea, 2026a).

자세한 내용은 04-08과 16-08에서 다룹니다.

### 라이선스

**라이선스**(license)는 권리자가 주는 허락과 그 조건입니다. 대한민국에서 저작권은 등록이나 표시 없이 저작물을 창작한 때부터 발생합니다(Republic of Korea, 2026b). 따라서 표시가 없다는 것은 허락이 **아닙니다**.

크리에이티브 커먼즈 저작자표시 4.0 국제(Creative Commons Attribution 4.0 International, CC BY 4.0)는 상업적 이용을 포함해 자료를 복사, 공유, 개작하도록 허락합니다. 공유할 때는 특히 창작자를 표시하고, 라이선스를 링크하고, 변경했는지 밝혀야 합니다(Creative Commons, n.d.-a). 변형인 CC BY-NC 4.0은 비상업적 이용만 허락합니다(Creative Commons, n.d.-b).

라이선스가 모든 것을 해결하지는 않습니다. CC BY 4.0은 개인정보나 초상 관련 권리를 허락하지 않습니다(Creative Commons, n.d.-a). 라이선스가 있는 사진에도, 처리할 권리가 없는 사람의 데이터가 담겨 있을 수 있습니다.

페이지는 바뀌므로 라이선스는 **내려받을 때** 기록합니다. 다음을 적습니다.

| 항목 | 기록 예 |
|---|---|
| 이름과 버전 | CC BY 4.0 |
| 읽은 곳 | 데이터셋 자체 페이지의 주소 |
| 읽은 날짜 | 2026-12-22 |
| 해야 하는 일 | 창작자 표시, 라이선스 링크, 변경 표시 |
| 하면 안 되는 일 | (비상업 라이선스인 경우) 상업적 이용 |

데이터를 어떻게 모았는지도 기록합니다. 각 항목을 어떻게 얻었는지, 어떻게 표집했는지, 사람들이 동의했는지, 동의를 철회할 수 있는지를 적습니다. 데이터셋 문서화를 위해 공개된 질문 목록이 바로 이것을 묻습니다(Gebru et al., 2021). 문서화 전반은 04-06에서 다룹니다.

## 단계별 설명

지어낸 도서관에 회원이 40명 있습니다. 30명은 도시에 살며 한 달에 평균 5권을 빌립니다. 10명은 마을에 살며 평균 2권을 빌립니다. 알고 싶은 것은 전체 회원의 평균입니다.

1. **모집단:** 회원 40명입니다. 참 평균은 $(30 \times 5 + 10 \times 2) / 40 = 4.25$입니다.
2. **편의 표본:** 데스크에서 처음 만난 8명이 모두 도시 회원이라고 가정합니다. 평균은 약 5이며, 8개의 기록 어디에도 마을이 빠졌다는 표시는 없습니다.
3. **층화 표본:** 도시는 모집단의 4분의 3이므로 8명 중 6명은 도시에서, 2명은 마을에서 뽑습니다. 두 그룹의 표본 평균이 정확히 5와 2라면 추정값은 $(6 \times 5 + 2 \times 2) / 8 = 4.25$입니다.

무작위 표본이 정확히 4.25를 내는 일은 드뭅니다. 누가 뽑힐지는 우연이 정합니다. 얼마나 달라지는지는 다음 절에서 봅니다.

## 기본 원리부터 구현하기

### 모집단 만들기

아래 내용을 `sampling.py`로 저장합니다. 40명의 회원을 규칙으로 만들기 때문에 매번 같은 데이터가 나옵니다.

```python
population = []
for number in range(1, 41):
    if number <= 30:
        group = "city"
        books = 4 + number % 3  # 한 달에 4, 5, 6권
    else:
        group = "village"
        books = 1 + number % 3  # 한 달에 1, 2, 3권
    population.append({"id": number, "group": group, "books": books})


def mean_books(rows):
    total = 0
    for row in rows:
        total = total + row["books"]
    return total / len(rows)


city = [row for row in population if row["group"] == "city"]
village = [row for row in population if row["group"] == "village"]
print(len(city), mean_books(city))
print(len(village), mean_books(village))
print(len(population), mean_books(population))
print("first 8:", mean_books(population[:8]))
```

**예상 출력**

```text
30 5.0
10 2.0
40 4.25
first 8: 5.125
```

처음 8명은 모두 도시 회원이어서 평균이 너무 높습니다.

### 우연으로 뽑기

`sampling.py`의 끝에 다음을 덧붙입니다. 모든 회원에게 무작위 번호표를 주고 작은 번호부터 뽑습니다. 추첨과 같습니다.

<!-- ci: continues -->
```python
import random


def draw(rows, k, rng):
    tickets = []
    for row in rows:
        tickets.append((rng.random(), row["id"], row))
    tickets.sort()  # 튜플은 첫 항목으로 순서를 정합니다
    return [row for ticket, number, row in tickets[:k]]


rng = random.Random(1)  # 시드를 고정하면 매번 같은 표본이 뽑힙니다
simple = draw(population, 8, rng)
stratified = draw(city, 6, rng) + draw(village, 2, rng)

for name, sample in [("simple", simple), ("stratified", stratified)]:
    village_count = len([row for row in sample if row["group"] == "village"])
    print(name, village_count, mean_books(sample))
```

**예상 출력**

```text
simple 1 4.375
stratified 2 4.125
```

`random.Random(1)`은 **시드**(seed)를 고정한 난수 생성기입니다. Python은 같은 시드에 대해 `random()`이 같은 순서를 반복한다고 약속합니다(Python Software Foundation, n.d.).

한 번 뽑은 것만으로는 알 수 있는 것이 거의 없습니다. 시드를 바꿔 가며 두 방법을 1000번씩 반복하고 답의 범위를 봅니다.

<!-- ci: continues -->
```python
for name in ["simple", "stratified"]:
    estimates = []
    for seed in range(1000):
        rng = random.Random(seed)
        if name == "simple":
            sample = draw(population, 8, rng)
        else:
            sample = draw(city, 6, rng) + draw(village, 2, rng)
        estimates.append(mean_books(sample))
    average = sum(estimates) / len(estimates)
    print(name, min(estimates), max(estimates), f"{average:.3f}")
```

**예상 출력**

```text
simple 2.75 5.625 4.271
stratified 3.5 5.0 4.262
```

두 방법 모두 참값 4.25 근처에 중심이 있습니다. 층화 표본의 추정값은 더 좁은 범위에 머뭅니다. 모든 표본에 마을 회원이 정확히 2명 들어가고 두 그룹의 차이가 크기 때문입니다. 이것은 이 모집단에서 일어난 일입니다. 층화는 그룹 사이에 측정하는 양의 차이가 있을 때 도움이 됩니다.

### 동의 범위에 맞는 것만 남기기

아래의 각 기록에는 당사자가 동의한 용도가 들어 있습니다. `consent.py`로 저장합니다.

```python
responses = [
    {"id": "p01", "purposes": ["survey", "model"], "withdrawn": False,
     "books": 5, "birth_month": 3},
    {"id": "p02", "purposes": ["survey"], "withdrawn": False,
     "books": 2, "birth_month": 8},
    {"id": "p03", "purposes": ["survey", "model"], "withdrawn": True,
     "books": 6, "birth_month": 1},
    {"id": "p04", "purposes": [], "withdrawn": False,
     "books": 4, "birth_month": 11},
    {"id": "p05", "purposes": ["survey", "model"], "withdrawn": False,
     "books": 1, "birth_month": 6},
]

NEEDED = ["id", "books"]  # birth_month는 필요 없으므로 버립니다


def usable(rows, purpose):
    kept = []
    for row in rows:
        if purpose in row["purposes"] and not row["withdrawn"]:
            kept.append({name: row[name] for name in NEEDED})
    return kept


for purpose in ["survey", "model"]:
    print(purpose, usable(responses, purpose))
```

**예상 출력**

```text
survey [{'id': 'p01', 'books': 5}, {'id': 'p02', 'books': 2}, {'id': 'p05', 'books': 1}]
model [{'id': 'p01', 'books': 5}, {'id': 'p05', 'books': 1}]
```

`p02`는 설문에만 동의했으므로 모델 학습에서 빠집니다. `p03`은 철회했고 `p04`는 아무것에도 동의하지 않았습니다. `birth_month`를 버리는 것이 데이터 최소화입니다. 남겨 두지 않은 항목은 새어 나갈 수 없습니다. 더 좋은 것은 처음부터 묻지 않는 것입니다.

`p01` 같은 ID는 **가명**(pseudonym)입니다. 당사자가 철회하면 그 사람의 기록을 다시 찾을 수 있게 해 줍니다. 어떤 목록이 이것을 그 사람과 연결할 수 있다면 그 데이터는 여전히 개인정보입니다.

### 출처 기록 쓰기

`record.py`로 저장합니다. 기본 사실이 채워지기 전에는 데이터셋이 문서화되었다고 보지 않습니다.

```python
REQUIRED = ["source", "collected", "method", "consent", "license"]


def missing_fields(entry):
    return [name for name in REQUIRED if not entry.get(name)]


ours = {
    "source": "made-up library survey",
    "collected": "2026-12-22",
    "method": "stratified random sample by where members live",
    "consent": "survey and model training",
    "license": "not shared with others",
}
copied = {"source": "a web page", "collected": "2026-12-22"}

print(missing_fields(ours))
print(missing_fields(copied))
```

**예상 출력**

```text
[]
['method', 'consent', 'license']
```

`entry.get(name)`은 키가 없으면 `None`을 돌려주므로, 없는 항목과 비어 있는 항목이 모두 보고됩니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 표본에서는 결과가 좋은데 어떤 그룹에서는 틀림 | 표집틀에서 그 그룹이 빠짐 | 수집 전에 표집틀과 모집단 비교하기 |
| "많이 모았으니 대표성이 있다" | 표본이 커져도 치우친 표집틀은 고쳐지지 않음 | 몇 명을 뽑는지뿐 아니라 어떻게 뽑는지 바꾸기 |
| "공개 웹 페이지에 있었으니 써도 된다" | 보이는 것을 허락으로 받아들임 | 권리자, 약관, 법 확인하기 |
| 누군가 철회해도 데이터를 지우지 못함 | 기록과 동의를 잇는 ID가 없음 | 가명 ID와 동의를 기록마다 함께 보관하기 |
| 1년 뒤 아무도 라이선스를 모름 | 내려받을 때 적지 않음 | 그때 이름, 버전, 주소, 날짜 기록하기 |

## 요약

- 모집단, 표집틀, 표본은 서로 다릅니다. 표집틀 밖의 사람은 뽑힐 수 없습니다.
- 무작위 표본과 층화 표본은 우연의 영향을 제한하지만, 잘못된 표집틀은 고치지 못합니다.
- 동의는 목적에 묶여 있으며 철회할 수 있습니다. 목적에 필요한 것만 수집합니다.
- 공개적으로 보인다고 자유롭게 써도 되는 것은 아닙니다. 라이선스에는 조건이 있으며 개인정보 문제를 해결하지 않습니다.
- 출처, 방법, 동의, 라이선스는 나중이 아니라 수집할 때 적습니다.

## 연습 문제

1. ★ 어느 학교가 학생들의 수면 시간을 알고 싶어 합니다. 교사가 참석이 선택인 아침 자습실에서 학생들에게 설문지를 나눠 줍니다. 모집단, 표집틀, 표본을 말하십시오. 누가 빠지기 쉽습니까?
2. ★★ 모집단의 60%는 A 그룹, 40%는 B 그룹입니다. 비율에 맞춰 20개의 기록을 모읍니다. 각 그룹에서 몇 개씩 모읍니까? A 그룹의 표본 평균이 7이고 B 그룹이 4일 때 전체 모집단의 추정값은 얼마입니까?
3. ★★ `consent.py`의 `responses`와 `usable`을 사용해, `p05`가 이제 철회한 경우 `"model"` 용도로 쓸 수 있는 ID를 출력하십시오.
4. ★★ CC BY 4.0으로 공개된 데이터셋을 정제해 다시 공개하려고 합니다. 무엇을 포함해야 하는지 나열하십시오.
5. ★★★ `sampling.py`에서 표집틀에 도시 회원만 있다고 가정합니다. 시드 0으로 도시에서 크기 8과 30의 표본을 뽑아 평균을 출력하십시오. 결과는 무엇을 보여 줍니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

모집단은 학교의 모든 학생입니다. 표집틀은 자습실에 참석한 학생입니다. 표본은 설문지를 낸 학생입니다. 늦게 오거나 더 오래 자서 자습실을 건너뛰는 학생이 빠지며, 이들의 수면 시간은 다를 가능성이 큽니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

A에서 12개, B에서 8개입니다. 추정값은 $\displaystyle (12 \times 7 + 8 \times 4) / 20 = 5.8$이며, 0.6 × 7 + 0.4 × 4와 같습니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
responses = [
    {"id": "p01", "purposes": ["survey", "model"], "withdrawn": False},
    {"id": "p02", "purposes": ["survey"], "withdrawn": False},
    {"id": "p03", "purposes": ["survey", "model"], "withdrawn": True},
    {"id": "p04", "purposes": [], "withdrawn": False},
    {"id": "p05", "purposes": ["survey", "model"], "withdrawn": False},
]

for row in responses:
    if row["id"] == "p05":
        row["withdrawn"] = True

ids = []
for row in responses:
    if "model" in row["purposes"] and not row["withdrawn"]:
        ids.append(row["id"])
print(ids)
```

**예상 출력**

```text
['p01']
```

다음 데이터셋에서 기록을 빼는 것은 일의 일부일 뿐입니다. 사본과 이미 학습한 모델은 따로 계획이 필요합니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

창작자와 표시하도록 지정된 다른 사람을 밝히고, 함께 제공된 저작권 고지, 라이선스 고지, 보증 부인 고지를 유지하며, 가능하면 원자료를 링크하고, 변경했다고 밝히고, 원본이 CC BY 4.0이라는 것을 라이선스 링크와 함께 적습니다(Creative Commons, n.d.-a). 데이터에 개인정보가 있는지도 따로 확인해야 합니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

```python
import random

city = [4 + number % 3 for number in range(1, 31)]  # 도시 회원의 대출 권수

for size in [8, 30]:
    rng = random.Random(0)
    tickets = sorted((rng.random(), index) for index in range(len(city)))
    chosen = [city[index] for ticket, index in tickets[:size]]
    print(size, sum(chosen) / size)
```

**예상 출력**

```text
8 4.875
30 5.0
```

도시 회원 30명을 모두 써도 평균은 정확히 5.0이며 여전히 4.25와 거리가 멉니다. 잘못된 표집틀에서 표본을 늘리면 틀린 질문에 대한 더 정밀한 답이 나올 뿐입니다.

</details>

## 참고 문헌

- Creative Commons. (n.d.-a). *Attribution 4.0 International: Legal code*. https://creativecommons.org/licenses/by/4.0/legalcode.en (accessed 2026-12-22; [archived](http://web.archive.org/web/20261220050223/https://creativecommons.org/licenses/by/4.0/legalcode.en))
  - Supports: 공유와 개작 허락(2(a)(1)절), 저작자표시 조건(3(a)절), 개인정보와 초상 관련 권리는 허락하지 않음(2(b)(1)절).
- Creative Commons. (n.d.-b). *Attribution-NonCommercial 4.0 International: Legal code*. https://creativecommons.org/licenses/by-nc/4.0/legalcode.en (accessed 2026-12-22; [archived](http://web.archive.org/web/20261220043827/https://creativecommons.org/licenses/by-nc/4.0/legalcode.en))
  - Supports: 비상업적 목적에 한한 권리 허락(2(a)(1)절).
- European Union. (2016). *Regulation (EU) 2016/679 (General Data Protection Regulation)*. Official Journal of the European Union, L 119. https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Supports: 개인정보와 동의의 정의(제4조(1)과 제4조(11)), 데이터 최소화(제5조(1)(c)), 법적 근거(제6조(1)), 철회(제7조(3)).
- Gebru, T., Morgenstern, J., Vecchione, B., Wortman Vaughan, J., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. https://doi.org/10.1145/3458723 · arXiv:1803.09010v8. https://arxiv.org/abs/1803.09010v8
  - Supports: 데이터를 어떻게 얻고 표집했는지, 동의와 동의 철회에 관한 질문(arXiv 판 3.3절).
- Illowsky, B., & Dean, S. (2023). *Introductory statistics 2e*. OpenStax. Section 1.2. https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling (accessed 2026-12-22; [archived](http://web.archive.org/web/20261126075848/https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling))
  - Supports: 표본을 쓰는 이유, 단순 무작위, 층화, 편의 표집, 표집 편향(1.2절).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: random — Generate pseudo-random numbers*. https://docs.python.org/3.14/library/random.html
  - Supports: 같은 시드에 대한 `random()`의 같은 순서("Notes on Reproducibility").
- Republic of Korea. (2026a). *개인정보 보호법* [Personal Information Protection Act] (Act No. 21445, in force 2026-09-11). Korean Law Information Center. https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=283839&efYd=20260911 [ko] (accessed 2026-12-22; [archived](http://web.archive.org/web/20261208235915/https://www.law.go.kr/LSW/lsInfoP.do?efYd=20260911&lsiSeq=283839))
  - Supports: 개인정보의 정의(제2조제1호), 수집 근거와 알려야 할 사항(제15조제1항과 제2항), 최소 수집(제16조제1항), 만 14세 미만 아동(제22조의2제1항), 동의 철회(제37조제1항).
- Republic of Korea. (2026b). *저작권법* [Copyright Act] (Act No. 21595, in force 2026-10-29). Korean Law Information Center. https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=285693&efYd=20261029 [ko] (accessed 2026-12-22; [archived](http://web.archive.org/web/20261215044510/https://www.law.go.kr/%25EB%25B2%2595%25EB%25A0%25B9/%25EC%25A0%2580%25EC%259E%2591%25EA%25B6%258C%25EB%25B2%2595))
  - Supports: 저작권은 창작한 때 발생하며 형식이 필요 없음(제10조제2항).

## 관련 장

- [02-02 파이썬 자료 구조](../02-programming/02-python-data-structures.md)
- [02-07 파일과 문자 인코딩](../02-programming/07-files-and-text-encoding.md)
- [04-02 데이터 정제](02-data-cleaning.md)
- 04-05 편향과 대표성
- 04-06 문서화와 출처 관리
- 04-08 개인정보와 라이선스

← 03-11 최적화 · [04부](README.md) · [04-02 데이터 정제 →](02-data-cleaning.md)
