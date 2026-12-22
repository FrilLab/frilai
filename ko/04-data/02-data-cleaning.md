# 데이터 정제

**한국어** · [English](../../en/04-data/02-data-cleaning.md)

[← 04-01 데이터 수집](01-data-collection.md) · [04부](README.md) · 04-03 데이터 분할과 누수 →

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 미리 정한 규칙으로 자료형, 형식, 범위 검사하기
- 비교하기 전에 한글을 포함한 유니코드 텍스트 정규화하기
- 결측값, 잘못된 값, 의심스러운 값 구별하기
- 정보를 몰래 지우지 않고 중복 기록 묶기
- 원본 데이터를 그대로 두고 모든 변경 보고하기

## 선수 지식

- [02-07 파일과 문자 인코딩](../02-programming/07-files-and-text-encoding.md)
- [04-01 데이터 수집](01-data-collection.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 35분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 Python 설정을 사용하십시오. `mkdir frilai-04-02`와 `cd frilai-04-02`를 차례로 입력하십시오. 주 프로그램은 `clean.py` 파일 하나이며, 코드 블록을 차례로 덧붙인 뒤 `python3 clean.py`(Windows에서는 `py clean.py`)로 실행합니다. 프로그램은 그 폴더에 작은 파일을 만들며, 같은 이름의 파일이 있으면 덮어씁니다. 모든 기록은 지어낸 것입니다.

## 동기와 직관

실제 기록은 깔끔하지 않습니다. 날짜가 `2026/03/05`로 적혀 있거나, 나이가 비어 있거나 `230`이라고 되어 있고, 같은 후기가 두 번 나옵니다. 검사 없이 읽는 프로그램은 멈추거나, 더 나쁘게는 틀린 수를 가지고 계속 실행됩니다.

**데이터 정제**(data cleaning)는 잘못된 데이터를 찾아내고, 무엇이 잘못인지 알아낸 다음, 고치거나 표시하는 일입니다. 의심스러운 문제를 선별하고 진단하고 편집하는 주기를 반복하며, 오류, 결측값, 극단값을 처리하는 규칙을 미리 정해 두는 방식으로 계획할 수 있습니다(Van den Broeck et al., 2005).

이 장에서는 데이터에서 어떤 수도 학습하지 않고, 같은 입력에 항상 같은 답을 내는 규칙만 사용합니다. 빈칸을 평균으로 채우거나 데이터 자체에서 한계를 정하는 것은 **적합**(fitted)이 필요한 단계입니다. 이런 단계는 데이터를 학습용과 테스트용으로 나눈 뒤(04-03), 04-04에서 합니다.

## 핵심 용어

- 데이터 정제(data cleaning)
- 결측값(missing value)
- 이상값(outlier)
- 중복 그룹(duplicate group)

## 개념과 정의

변수마다 열 하나, 관측마다 행 하나, 관측 단위의 종류마다 표 하나를 두면 검사하기가 가장 쉽습니다. 이런 배치를 타이디 데이터(tidy data)라고 합니다(Wickham, 2014).

> **정의 (Definition): 결측값**
> 결측값(missing value)은 쓸 수 있는 값이 기록되지 않은 칸입니다.

> **정의 (Definition): 이상값**
> 이상값(outlier)은 그 변수에 대해 예상하는 것과 맞지 않는 값입니다. 실수일 수도 있고, 참이지만 드문 값일 수도 있습니다.

세 종류의 문제에는 서로 다른 대응이 필요합니다.

| 종류 | 예 | 처리 |
|---|---|---|
| 결측 | 빈 나이 | 비워 둠. 값을 지어내지 않음 |
| 잘못됨 | 나이 `230`, 날짜 `2026-02-30` | 참일 수 없음. 따로 빼고 이유를 기록 |
| 의심 | 나이 `92` | 참일 수 있음. 남기고 사람이 확인하도록 표시 |

"참일 수 없는" 범위와 "살펴봐야 하는" 범위는 주제에 대한 지식에서 나오며, 정제하기 전에 적어 둡니다. 미리 정한 한계로 선별하면서 명백한 오류와 의심스러운 값의 한계를 따로 두는 방법은 알려진 실천 방식입니다(Van den Broeck et al., 2005).

원본 파일은 그대로 둡니다. 정제한 데이터는 새 파일에 쓰고, 발견한 문제를 모두 목록으로 남깁니다.

> **단순화 (Simplification):** 여기서는 간단한 정규화 뒤에 똑같아지는 중복만 찾습니다. 표현은 다르지만 뜻이 같은 기록은 다루지 않습니다. 그런 기록을 찾으려면 뜻을 비교하는 방법이 필요하며, 15-01(임베딩과 유사도)에서 다룹니다.

## 단계별 설명

원본의 한 행은 `r02,2026-03-02," 41 ",4,재미있어요`입니다. 규칙을 손으로 적용해 보십시오.

1. **텍스트:** 값 앞뒤의 공백을 없앱니다. 나이는 `41`이 됩니다.
2. **자료형:** `41`은 0부터 9까지의 숫자로만 이루어져 있으므로 정수입니다. 0부터 120 안이므로 유효합니다. 10부터 90 안이므로 의심 대상이 아닙니다.
3. **날짜:** `2026-03-02`는 연, 월, 일 형식이며 그런 날이 있습니다.
4. **평점:** `4`는 1부터 5 안입니다.
5. **후기:** 텍스트가 NFC 형식이므로 바뀌지 않습니다.

## 기본 원리부터 구현하기

### 원본 파일을 만들고 읽기

아래 내용을 `clean.py`로 저장합니다. 일부러 문제를 넣은 작은 원본 파일을 쓰고 다시 읽습니다.

```python
import csv
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")  # 어느 시스템에서나 한글을 UTF-8로 출력

rows = [
    ["id", "date", "age", "rating", "review"],
    ["r01", "2026-03-02", "34", "5", "Loved it"],
    ["r02", "2026-03-02", " 41 ", "4", "재미있어요"],
    ["r03", "2026/03/05", "29", "five", "Too long"],
    ["r04", "2026-03-07", "", "3", "Fine"],
    ["r05", "2026-02-30", "230", "2", "Boring"],
    ["r06", "2026-03-09", "N/A", "6", unicodedata.normalize("NFD", "재미있어요")],
    ["r07", "2026-03-09", "３４", "4", "LOVED  it!"],
    ["r08", "2026-03-11", "92", "1", "Not for me"],
    ["r01", "2026-03-02", "34", "5", "Loved it"],
]
with open("raw.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(rows)

with open("raw.csv", "r", encoding="utf-8", newline="") as f:
    records = list(csv.DictReader(f))

print(len(records))
print(records[1])
```

**예상 출력**

```text
9
{'id': 'r02', 'date': '2026-03-02', 'age': ' 41 ', 'rating': '4', 'review': '재미있어요'}
```

[02-07](../02-programming/07-files-and-text-encoding.md#csv)에서 본 것처럼 CSV 파일의 값은 모두 문자열입니다.

### `int()`만으로는 검사가 아닌 이유

`clean.py`의 끝에 다음을 덧붙입니다.

<!-- ci: continues -->
```python
for text in ["34", " 41 ", "３４", "1_000", "-5"]:
    print(repr(text), int(text))
```

**예상 출력**

```text
'34' 34
' 41 ' 41
'３４' 34
'1_000' 1000
'-5' -5
```

`int`는 앞뒤 공백, 숫자 사이의 밑줄, 부호, 그리고 전각 문자 `３４`처럼 모든 문자 체계의 10진 숫자를 받아들입니다(Python Software Foundation, n.d.-a). 편리하지만, 검사는 무엇을 허용하는지 정확히 말해야 합니다. 여기서는 텍스트의 패턴을 나타내는 **정규 표현식**(regular expression)으로 `0`부터 `9`까지만 허용합니다. 패턴 `[0-9]+`는 "0부터 9까지의 문자가 하나 이상"이라는 뜻이며, `re.fullmatch`는 문자열 전체가 일치해야 합니다(Python Software Foundation, n.d.-b).

### 규칙 작성하기

각 규칙은 두 가지를 돌려줍니다. 값 또는 `None`, 그리고 문제가 있을 때의 짧은 이유입니다.

<!-- ci: continues -->
```python
import re
from datetime import date

MISSING = ["", "N/A"]
LIMITS = {"age": (0, 120), "rating": (1, 5)}  # 벗어나면 참일 수 없는 값
SOFT_AGE = (10, 90)  # 벗어나면 가능하지만 살펴볼 값


def clean_text(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split())  # 앞뒤 공백을 없애고 연속 공백을 하나로


def parse_int(text, name):
    text = clean_text(text)
    if text in MISSING:
        return None, "missing"
    if not re.fullmatch("[0-9]+", text):
        return None, "bad format"
    low, high = LIMITS[name]
    value = int(text)
    if not low <= value <= high:
        return None, "out of range"
    return value, ""


def parse_date(text):
    text = clean_text(text)
    if text in MISSING:
        return None, "missing"
    if not re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}", text):
        return None, "bad format"
    try:
        date.fromisoformat(text)
    except ValueError:
        return None, "impossible date"
    return text, ""


print(parse_int(" 41 ", "age"))
print(parse_date("2026-02-30"))
```

**예상 출력**

```text
(41, '')
(None, 'impossible date')
```

`date.fromisoformat`은 Python 3.11부터 3.10보다 더 많은 형식을 받아들입니다(Python Software Foundation, n.d.-c). 패턴을 먼저 검사하면 지원하는 모든 버전에서 규칙이 같아집니다.

패턴만으로는 존재하지 않는 날짜인 `2026-02-30`도 통과합니다. `try:` 아래의 줄이 먼저 실행되고, `date.fromisoformat`이 `ValueError`를 일으키면 프로그램이 멈추는 대신 `except ValueError:` 아래의 줄이 실행됩니다. 오류는 [02-06](../02-programming/06-debugging-and-testing.md)에서 자세히 다룹니다.

### 규칙을 적용하고 보고하기

<!-- ci: continues -->
```python
cleaned = []
problems = []
for number, record in enumerate(records, start=1):
    row = {"row": number, "id": clean_text(record["id"])}
    for name in ["date", "age", "rating"]:
        if name == "date":
            value, problem = parse_date(record[name])
        else:
            value, problem = parse_int(record[name], name)
        row[name] = value
        if problem:
            problems.append((number, row["id"], name, problem, record[name]))
    row["review"] = clean_text(record["review"])
    if row["age"] is not None:
        if not SOFT_AGE[0] <= row["age"] <= SOFT_AGE[1]:
            problems.append((number, row["id"], "age", "suspect", record["age"]))
    cleaned.append(row)

for problem in problems:
    print(problem)
```

**예상 출력**

```text
(3, 'r03', 'date', 'bad format', '2026/03/05')
(3, 'r03', 'rating', 'bad format', 'five')
(4, 'r04', 'age', 'missing', '')
(5, 'r05', 'date', 'impossible date', '2026-02-30')
(5, 'r05', 'age', 'out of range', '230')
(6, 'r06', 'age', 'missing', 'N/A')
(6, 'r06', 'rating', 'out of range', '6')
(7, 'r07', 'age', 'bad format', '３４')
(8, 'r08', 'age', 'suspect', '92')
```

각 줄은 행 번호, ID, 열, 이유, 원래 텍스트입니다. 사람이 이 목록을 읽고 출처에서 고칠 수 있는지 판단합니다. 잘못된 값은 `None`이 되며, 그 자리에 아무것도 추측해 넣지 않습니다.

### 한글 정규화

[02-07](../02-programming/07-files-and-text-encoding.md#한글-정규화)에서 같은 음절을 조합형(NFC)이나 분해형(NFD)으로 저장할 수 있다는 것을 배웠습니다. `r02`와 `r06`의 후기가 바로 그런 쌍입니다.

<!-- ci: continues -->
```python
second = records[1]["review"]
sixth = records[5]["review"]
print(second == sixth, len(second), len(sixth))
print(cleaned[1]["review"] == cleaned[5]["review"], len(cleaned[5]["review"]))

for form in ["NFC", "NFKC"]:
    result = unicodedata.normalize(form, "ㅋㅋ")
    print(form, [f"U+{ord(c):04X}" for c in result])
print(unicodedata.normalize("NFKC", "３４"))
```

**예상 출력**

```text
False 5 11
True 5
NFC ['U+314B', 'U+314B']
NFKC ['U+110F', 'U+110F']
34
```

정제 전에는 두 후기가 똑같아 보이지만 다릅니다. `clean_text`를 거치면 같아집니다.

NFC는 홀로 쓰는 글자 `ㅋ`이나 전각 숫자 같은 호환용 문자를 바꾸지 않습니다. NFKC는 바꿉니다(Unicode Consortium, 2026). NFKC는 원하는 것보다 많이 바꾸므로, 그런 차이가 중요하지 않다고 정한 열에만 적용하십시오. 여기서 전각 나이는 사람이 무엇이 입력되었는지 볼 수 있도록 "bad format"으로 남습니다.

### 중복 묶기

반복에는 두 종류가 있으며 처리 방식이 다릅니다.

- **완전히 같은 사본:** ID와 값이 모두 같습니다. 여기서는 두 번째 `r01` 행이 그것입니다. 제거하고 그 사실을 기록합니다.
- **비슷한 텍스트:** 사본일 수도 있고, 두 사람이 같은 짧은 문장을 쓴 것일 수도 있습니다. 같은 **그룹 번호**를 주고 모든 행을 남깁니다.

<!-- ci: continues -->
```python
unique = []
seen = set()
for row in cleaned:
    content = (row["id"], row["date"], row["age"], row["rating"], row["review"])
    if content in seen:
        problems.append((row["row"], row["id"], "row", "exact copy removed", ""))
    else:
        seen.add(content)
        unique.append(row)


def duplicate_key(review):
    return "".join(c for c in review.casefold() if c.isalnum())


group_of_key = {}
members = {}
for row in unique:
    key = duplicate_key(row["review"])
    if key not in group_of_key:
        group_of_key[key] = len(group_of_key) + 1
    row["group"] = group_of_key[key]
    members.setdefault(row["group"], []).append(row["id"])

print(len(records), len(unique))
for group, ids in members.items():
    if len(ids) > 1:
        print(group, ids)
```

**예상 출력**

```text
9 8
1 ['r01', 'r07']
2 ['r02', 'r06']
```

`casefold`는 대문자와 소문자의 차이를 없애고, `isalnum`은 글자와 숫자만 남깁니다. 그래서 `LOVED  it!`과 `Loved it`은 같은 키를 갖습니다(Python Software Foundation, n.d.-d). `setdefault`는 그룹의 리스트를 돌려주며, 없으면 먼저 빈 리스트를 만듭니다.

왜 비슷한 행을 남깁니까? 04-03에서 한 그룹의 행은 학습용과 테스트용 중 같은 쪽으로 가야 합니다. 그렇지 않으면 모델이 학습에 쓴 텍스트로 시험받을 수 있습니다.

### 결과를 쓰고 확인하기

<!-- ci: continues -->
```python
columns = ["id", "date", "age", "rating", "review", "group"]
with open("cleaned.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore",
                            lineterminator="\n")
    writer.writeheader()
    writer.writerows(unique)

with open("problems.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["row", "id", "column", "problem", "original"])
    writer.writerows(problems)

for row in unique:
    assert clean_text(row["review"]) == row["review"]  # 두 번 정제해도 바뀌지 않음

with open("cleaned.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read(), end="")
print(len(problems))
```

**예상 출력**

```text
id,date,age,rating,review,group
r01,2026-03-02,34,5,Loved it,1
r02,2026-03-02,41,4,재미있어요,2
r03,,29,,Too long,3
r04,2026-03-07,,3,Fine,4
r05,,,2,Boring,5
r06,2026-03-09,,,재미있어요,2
r07,2026-03-09,,4,LOVED it!,1
r08,2026-03-11,92,1,Not for me,6
10
```

`assert`는 조건이 거짓이면 오류를 내고 프로그램을 멈춥니다. 여기서는 텍스트를 한 번 더 정제해도 바뀌지 않는지 확인합니다.

`csv` 모듈은 `None`을 빈 필드로 씁니다(Python Software Foundation, n.d.-e). 따라서 `cleaned.csv`의 빈칸은 "쓸 수 있는 값이 없음"을 뜻하며, 이유는 `problems.csv`에 있습니다. `extrasaction="ignore"`는 열에 없는 `row` 키를 빼고 씁니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 똑같아 보이는 단어가 따로 세어짐 | 하나는 조합형, 하나는 분해형 | 비교하기 전에 NFC로 정규화 |
| `1_000` 같은 이상한 수가 받아들여짐 | `int()`를 검사로 사용 | 패턴을 먼저 검사 |
| 잘못된 값이 사라지고 이유를 아무도 모름 | 삭제하거나 덮어씀 | 원본 파일을 보존하고 문제를 기록 |
| 참이지만 드문 값이 삭제됨 | 의심을 잘못으로 취급 | 표시하고 사람이 판단 |
| 테스트 점수가 지나치게 좋음 | 같은 기록의 사본이 학습용과 테스트용에 모두 들어감 | 지금 중복을 묶고 그룹 단위로 분할 |
| 빈칸을 전체 행의 평균으로 채움 | 분할 전에 적합이 필요한 단계를 함 | 빈칸으로 두고 분할 뒤에 채우기(04-04) |

## 요약

- 정제하기 전에 규칙을 쓰고, 매번 같은 결과가 나오게 합니다.
- 문자열을 변환하기 전에 패턴을 검사합니다.
- 결측, 잘못됨, 의심을 다르게 처리하고, 아무것도 지어내지 않습니다.
- 비교하기 전에 텍스트를 NFC로 정규화합니다. NFKC는 목적이 있을 때만 씁니다.
- 완전한 사본은 기록을 남기고 제거하며, 비슷한 행은 지우지 않고 묶습니다.
- 원본을 보존하고, 새 파일을 쓰고, 모든 문제를 보고합니다.

## 연습 문제

1. ★ `int("３４")`는 성공합니다. 그런데도 `parse_int`가 거절하는 이유는 무엇입니까?
2. ★★ 대문자 `A`부터 `Z` 중 정확히 한 글자 뒤에 숫자 세 자리가 오는 값만 받아들이고, 다른 규칙처럼 두 값을 돌려주는 `parse_member_code(text)`를 작성하십시오. `A123`, `a123`, `A12`, 빈 문자열로 시험하십시오.
3. ★★ NFD 형식의 `"가나다"`와 `" 가나다!"`가 정제한 뒤 같은 중복 키를 갖는 것을 보이십시오.
4. ★★★ 대출 기록에 `YYYY-MM-DD` 형식의 `borrowed`와 `returned` 날짜가 있습니다. 빌리기 전에 반납한 경우를 표시하는 검사를 작성하십시오. 이 문자열들을 그대로 비교해도 되는 이유는 무엇입니까?
5. ★★★ 동료가 데이터를 나누기 전에 빈 나이를 모든 나이의 평균으로 채웁니다. 무엇이 문제입니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

`clean_text`는 NFC를 적용하며, NFC는 전각 숫자를 그대로 둡니다. 패턴 `[0-9]+`에는 ASCII 숫자 열 개만 들어 있습니다. 그래서 "bad format"으로 보고됩니다. 이것은 선택입니다. 전각 입력을 받아야 한다면 먼저 NFKC를 적용할 수 있습니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

```python
import re


def parse_member_code(text):
    text = text.strip()
    if text == "":
        return None, "missing"
    if not re.fullmatch("[A-Z][0-9]{3}", text):
        return None, "bad format"
    return text, ""


for text in ["A123", "a123", "A12", ""]:
    print(parse_member_code(text))
```

**예상 출력**

```text
('A123', '')
(None, 'bad format')
(None, 'bad format')
(None, 'missing')
```

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
import unicodedata


def clean_text(text):
    text = unicodedata.normalize("NFC", text)
    return " ".join(text.split())


def duplicate_key(review):
    return "".join(c for c in review.casefold() if c.isalnum())


first = unicodedata.normalize("NFD", "가나다")
second = " 가나다!"
print(first == second)
print(duplicate_key(clean_text(first)) == duplicate_key(clean_text(second)))
```

**예상 출력**

```text
False
True
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

```python
loans = [
    {"id": "n1", "borrowed": "2026-03-02", "returned": "2026-03-10"},
    {"id": "n2", "borrowed": "2026-03-05", "returned": "2026-03-01"},
]

for loan in loans:
    if loan["returned"] < loan["borrowed"]:
        print(loan["id"], "returned before borrowed")
```

**예상 출력**

```text
n2 returned before borrowed
```

앞에 0을 채운 `YYYY-MM-DD` 형식은 큰 단위가 앞에 오므로, 문자열의 순서가 곧 날짜의 순서입니다. 먼저 두 날짜의 형식을 검사해야 합니다. 이것은 **필드 간 검사**(cross-field check)입니다. 값 하나하나는 유효해도 쌍은 불가능할 수 있습니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

평균은 나중에 테스트에 쓸 행을 포함해 모든 행에서 계산됩니다. 따라서 테스트 행의 정보가 학습 데이터로 들어가는데, 이것을 누수(leakage)라고 합니다(04-03). 또한 채우면 어떤 값이 관측되지 않았는지 숨겨집니다. 정제할 때는 비워 두고, 채우는 규칙은 학습용 행에서만 적합하십시오(04-04).

</details>

## 참고 문헌

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: 공백, 밑줄, 유니코드 10진 숫자를 포함해 `int`가 받아들이는 것("int" 항목).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: re — Regular expression operations*. https://docs.python.org/3.14/library/re.html
  - Supports: 패턴 문법과 `re.fullmatch`.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: datetime — Basic date and time types*. https://docs.python.org/3.14/library/datetime.html
  - Supports: Python 3.11에서 `date.fromisoformat`이 바뀐 점.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: `str.casefold`와 `str.isalnum`("String Methods").
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: csv — CSV file reading and writing*. https://docs.python.org/3.14/library/csv.html
  - Supports: `None`은 빈 문자열로 쓴다는 점(`writer` 항목), `DictWriter`의 `extrasaction`.
- Unicode Consortium. (2026). *Unicode normalization forms* (Unicode Standard Annex 15, Revision 58). https://www.unicode.org/reports/tr15/tr15-58.html
  - Supports: 정준 동치와 호환 동치, 네 가지 정규화 형식(1.1절, 1.2절).
- Van den Broeck, J., Argeseanu Cunningham, S., Eeckels, R., & Herbst, K. (2005). Data cleaning: Detecting, diagnosing, and editing data abnormalities. *PLoS Medicine, 2*(10), e267. https://doi.org/10.1371/journal.pmed.0020267
  - Supports: 선별, 진단, 편집의 주기, 미리 정한 규칙, 의심값과 명백한 오류의 한계(Box 1, "Data Cleaning as a Process", "Screening Phase", "Diagnostic Phase" 절).
- Wickham, H. (2014). Tidy data. *Journal of Statistical Software, 59*(10), 1–23. https://doi.org/10.18637/jss.v059.i10
  - Supports: 변수, 관측, 단위의 타이디 배치(2절).

## 관련 장

- [02-07 파일과 문자 인코딩](../02-programming/07-files-and-text-encoding.md)
- [04-01 데이터 수집](01-data-collection.md)
- 04-03 데이터 분할과 누수
- 04-04 특성 공학

[← 04-01 데이터 수집](01-data-collection.md) · [04부](README.md) · 04-03 데이터 분할과 누수 →
