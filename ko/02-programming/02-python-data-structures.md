# 파이썬 자료 구조

**한국어** · [English](../../en/02-programming/02-python-data-structures.md)

[← 02-01 파이썬 기초](01-python-basics.md) · [02부](README.md) · [02-03 모듈과 실행 환경 →](03-modules-and-environments.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 리스트를 읽고, 바꾸고, 잘라 내기
- 값을 튜플로 묶고, 여러 이름으로 풀어 받기
- 딕셔너리로 값을 찾고, 추가하고, 개수 세기
- 집합으로 중복을 없애고 두 묶음 비교하기
- 리스트, 딕셔너리, 집합 컴프리헨션 작성하기
- 한 이름으로 바꾼 내용이 다른 이름으로도 보이는 때 예측하기

## 선수 지식

- [02-01 파이썬 기초](01-python-basics.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 Python 설정을 사용하십시오. `mkdir frilai-02-02`와 `cd frilai-02-02`를 차례로 입력해 폴더를 만들고, 각 파일을 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행하십시오.

## 동기와 직관

변수 하나에는 값 하나가 담깁니다. 실제 작업에는 값이 아주 많습니다. 점수 수천 개, 단어 목록, 레이블별 개수 같은 것들입니다. **자료 구조**(data structure)는 여러 값을 함께 보관하고 다시 꺼내 쓸 수 있게 하는 방법입니다.

묻는 내용에 따라 알맞은 구조가 다릅니다.

| 질문 | 구조 | 비유 |
|---|---|---|
| 세 번째 항목은 무엇인가? | 리스트 | 번호를 붙인 상자 한 줄 |
| 어떤 값들이 하나의 기록으로 묶이는가? | 튜플 | 봉인한 봉투 |
| 이 이름에 해당하는 값은 무엇인가? | 딕셔너리 | 전화번호부 |
| 전에 본 적이 있는가? | 집합 | 같은 것은 하나만 담는 주머니 |

## 핵심 용어

- 리스트(list)
- 인덱스(index)
- 슬라이스(slice)
- 튜플(tuple)
- 딕셔너리(dictionary)
- 키(key)
- 집합(set)
- 컴프리헨션(comprehension)
- 가변성(mutability)
- 얕은 복사(shallow copy)

## 개념과 정의

> **정의 (Definition): 가변과 불변**
> 가변(mutable) 객체는 만든 뒤에 바꿀 수 있습니다. 불변(immutable) 객체는 바꿀 수 없습니다(Python Software Foundation, n.d.-a). 리스트, 딕셔너리, 집합은 가변입니다. 숫자, 문자열, 튜플은 불변입니다.

가변성(mutability)은 이 장에서 만나는 뜻밖의 결과 대부분을 설명하는 개념이므로 기억해 두십시오.

### 리스트

> **정의 (Definition): 리스트와 인덱스**
> 리스트(list)는 값을 순서대로 담는 가변 모음입니다. 인덱스(index)는 항목의 위치이며 0부터 셉니다(Python Software Foundation, n.d.-b).

아래 내용을 `lists.py`로 저장합니다.

```python
colors = ["red", "green", "blue"]
print(colors[0])  # 첫 번째 항목의 인덱스는 0입니다
print(colors[-1])  # -1은 끝에서부터 셉니다
print(len(colors))

colors[1] = "yellow"  # 항목 바꾸기
colors.append("black")  # 끝에 추가하기
print(colors)

print(colors[1:3])  # 슬라이스: 인덱스 1부터 3 앞까지
print(colors[:2])  # 처음부터
print(colors[2:])  # 끝까지
print(colors[::2])  # 하나 건너 하나씩
print(colors[::-1])  # 간격 -1은 거꾸로 갑니다

last = colors.pop()  # 마지막 항목을 꺼내서 돌려줍니다
print(last, colors)
print("red" in colors)

numbers = [3, 1, 2]
print(sorted(numbers))  # 정렬한 새 리스트
print(numbers)  # 원본은 그대로입니다
numbers.sort()  # 이 리스트 자체를 정렬하고 None을 반환합니다
print(numbers)
```

**예상 출력**

```text
red
blue
3
['red', 'yellow', 'blue', 'black']
['yellow', 'blue']
['red', 'yellow']
['blue', 'black']
['red', 'blue']
['black', 'blue', 'yellow', 'red']
black ['red', 'yellow', 'blue']
True
[1, 2, 3]
[3, 1, 2]
[1, 2, 3]
```

슬라이스는 `[start:stop:step]` 모양으로 씁니다. `start` 위치는 포함하고 `stop` 위치는 포함하지 않으며, `step`은 한 번에 몇 칸씩 옮길지를 정합니다(Python Software Foundation, n.d.-d). 셋 중 어느 것이든 생략할 수 있습니다. 따라서 `colors[::2]`는 하나 건너 하나씩 가져오고, `colors[::-1]`은 끝에서 처음으로 가면서 순서를 뒤집은 복사본을 만듭니다.

슬라이스는 새 리스트를 만듭니다. `colors[10]`처럼 없는 인덱스를 사용하면 `IndexError`가 나며 프로그램이 멈춥니다.

### 튜플

> **정의 (Definition): 튜플**
> 튜플(tuple)은 값을 순서대로 담는 불변 모음입니다(Python Software Foundation, n.d.-c).

(입력, 레이블) 쌍처럼 함께 묶여 있고 바뀌면 안 되는 값에 튜플을 씁니다. 아래 내용을 `tuples.py`로 저장합니다.

```python
point = (3, 5)
print(point[0])

x, y = point  # 풀어 받기: 항목마다 이름 하나
print(x + y)

single = (7,)  # 쉼표가 있어야 항목 하나짜리 튜플이 됩니다
not_a_tuple = (7)  # 이것은 그냥 숫자 7입니다
print(type(single))
print(type(not_a_tuple))

examples = [("cat", 1), ("dog", 0)]
for word, label in examples:  # 반복문에서 풀어 받기
    print(word, label)


def smallest_and_largest(values):
    # min과 max는 가장 작은 값과 가장 큰 값을 찾습니다
    return min(values), max(values)  # 튜플을 반환합니다


low, high = smallest_and_largest([4, 9, 1])
print(low, high)
```

**예상 출력**

```text
3
8
<class 'tuple'>
<class 'int'>
cat 1
dog 0
1 9
```

### 딕셔너리

> **정의 (Definition): 딕셔너리와 키**
> 딕셔너리(dictionary)는 키(key)마다 값 하나를 대응시킵니다. 한 딕셔너리 안에서 키는 중복되지 않습니다(Python Software Foundation, n.d.-c).

값은 위치가 아니라 키로 찾습니다. 아래 내용을 `dicts.py`로 저장합니다.

```python
ages = {"Mina": 31, "Jun": 25}
print(ages["Mina"])  # 키로 찾기

ages["Sora"] = 40  # 새 키 추가
ages["Jun"] = 26  # 있는 키의 값 바꾸기
print(ages)
print("Jun" in ages)  # "in"은 키를 검사합니다
print(ages.get("Tae"))  # 없는 키: 오류 대신 None
print(ages.get("Tae", 0))  # 또는 직접 고른 값

for name, age in ages.items():  # 키와 값을 함께
    print(name, age)

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
print(counts)
```

**예상 출력**

```text
31
{'Mina': 31, 'Jun': 26, 'Sora': 40}
True
None
0
Mina 31
Jun 26
Sora 40
{'b': 1, 'a': 3, 'n': 2}
```

`ages["Tae"]`를 실행하면 `KeyError`가 나며 프로그램이 멈춥니다. 딕셔너리는 키를 처음 추가한 순서대로 보관합니다(Python Software Foundation, n.d.-d).

키는 해시 가능(hashable)해야 합니다. 지금은 숫자, 문자열, 또는 이것들로 이루어진 튜플을 쓰면 된다고 이해하면 됩니다. 리스트는 바뀔 수 있으므로 키가 될 수 없습니다(Python Software Foundation, n.d.-c).

마지막 반복문은 개수를 세는 관용적인 방법입니다. "지금 개수를 가져오되 없으면 0으로 하고, 1을 더한다"는 뜻입니다.

### 집합

> **정의 (Definition): 집합**
> 집합(set)은 중복 항목이 없고 순서도 없는 모음입니다(Python Software Foundation, n.d.-c).

아래 내용을 `sets.py`로 저장합니다.

```python
words = ["to", "be", "or", "not", "to", "be"]
unique = set(words)  # 중복이 사라집니다
print(len(words), len(unique))
print(sorted(unique))  # 집합에는 정해진 순서가 없으므로 정렬한 뒤 출력합니다

train_words = {"cat", "dog", "bird"}
new_words = {"dog", "fish"}
print(sorted(train_words & new_words))  # 양쪽에 모두 있는 것
print(sorted(train_words | new_words))  # 어느 한쪽에라도 있는 것
print(sorted(new_words - train_words))  # 학습에서 본 적 없는 새 것

empty_set = set()  # {}는 빈 딕셔너리를 만듭니다
print(type(empty_set), type({}))
```

**예상 출력**

```text
6 4
['be', 'not', 'or', 'to']
['dog']
['bird', 'cat', 'dog', 'fish']
['fish']
<class 'set'> <class 'dict'>
```

집합에는 순서가 없으므로 `unique[0]`처럼 쓸 수 없습니다. "이것이 안에 있는가?"를 물을 때와 중복을 없앨 때 집합을 씁니다.

### 컴프리헨션

> **정의 (Definition): 컴프리헨션**
> 컴프리헨션(comprehension)은 다른 모음의 항목으로부터 새 리스트, 집합, 딕셔너리를 표현식 하나로 만듭니다(Python Software Foundation, n.d.-e).

이미 아는 반복문부터 살펴보겠습니다.

```python
squares = []
for n in range(5):
    squares.append(n * n)
print(squares)
```

**예상 출력**

```text
[0, 1, 4, 9, 16]
```

컴프리헨션은 같은 일을 한 줄로 씁니다. 모양은 `[항목마다 남길 값 for 항목 in 모음]`입니다. 아래 내용을 `comprehensions.py`로 저장합니다.

```python
squares = [n * n for n in range(5)]
print(squares)

even_squares = [n * n for n in range(10) if n % 2 == 0]  # 조건으로 거르기
print(even_squares)

words = ["Apple", "Banana", "Cherry"]
lengths = {word: len(word) for word in words}  # 딕셔너리
print(lengths)

initials = {word[0] for word in ["ant", "bee", "ape"]}  # 집합
print(sorted(initials))
```

**예상 출력**

```text
[0, 1, 4, 9, 16]
[0, 4, 16, 36, 64]
{'Apple': 5, 'Banana': 6, 'Cherry': 6}
['a', 'b']
```

컴프리헨션이 읽기 어려워지면 반복문으로 쓰십시오.

### 가변성: 이름 둘, 객체 하나

대입은 객체를 복사하지 않습니다. 객체에 이름을 하나 더 붙일 뿐입니다(Python Software Foundation, n.d.-f). 아래 내용을 `aliasing.py`로 저장합니다.

```python
a = [1, 2, 3]
b = a  # b는 같은 리스트의 또 다른 이름입니다
c = a.copy()  # c는 항목이 같은 새 리스트입니다

a.append(4)
print(a)
print(b)  # 함께 바뀝니다
print(c)  # 그대로입니다
print(a is b, a is c)  # "is"는 같은 객체인지 묻습니다
print(a == c)  # "=="는 내용이 같은지 묻습니다
```

**예상 출력**

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
[1, 2, 3]
True False
False
```

`b = a`를 실행하면 리스트 하나에 이름이 두 개가 됩니다.

```mermaid
flowchart LR
  a["이름 a"] --> L1["리스트: 1, 2, 3, 4"]
  b["이름 b"] --> L1
  c["이름 c"] --> L2["리스트: 1, 2, 3"]
```

**그림 설명:** 이름 `a`와 `b`는 1, 2, 3, 4를 담은 리스트 하나를 함께 가리킵니다. 이름 `c`는 1, 2, 3을 담은 별도의 리스트를 가리킵니다.

리스트를 함수에 넘길 때도 마찬가지입니다. 함수는 복사본이 아니라 같은 객체를 받습니다(Python Software Foundation, n.d.-g). 아래 내용을 `function_change.py`로 저장합니다.

```python
def add_end(items):
    items.append("end")  # 호출한 쪽의 리스트가 바뀝니다


def with_end(items):
    return items + ["end"]  # 새 리스트를 만듭니다


first = ["start"]
add_end(first)
print(first)

second = ["start"]
result = with_end(second)
print(second, result)
```

**예상 출력**

```text
['start', 'end']
['start'] ['start', 'end']
```

인자를 바꾸는 것이 함수의 목적이 아니라면 두 번째 방식을 권합니다.

### 중첩 리스트의 복사

> **정의 (Definition): 얕은 복사와 깊은 복사**
> 얕은 복사(shallow copy)는 안쪽 객체는 그대로 둔 채 담는 그릇만 새로 만듭니다. 깊은 복사(deep copy)는 안쪽 객체까지 끝까지 복사합니다(Python Software Foundation, n.d.-f).

리스트의 리스트는 흔히 행으로 이루어진 표로 씁니다. 아래 내용을 `nested.py`로 저장합니다.

```python
import copy  # 표준 라이브러리 모듈

grid = [[0, 0], [0, 0]]
shallow = grid.copy()  # 바깥 리스트만 새로 만들고, 안쪽 리스트는 같습니다
deep = copy.deepcopy(grid)  # 안쪽 리스트까지 복사합니다

grid[0][0] = 9
print(shallow)
print(deep)

wrong = [[0] * 2] * 3  # 안쪽 리스트 하나를 세 번 반복합니다
wrong[0][0] = 9
print(wrong)

right = [[0] * 2 for row in range(3)]  # 서로 다른 안쪽 리스트 세 개
right[0][0] = 9
print(right)
```

**예상 출력**

```text
[[9, 0], [0, 0]]
[[0, 0], [0, 0]]
[[9, 0], [9, 0], [9, 0]]
[[9, 0], [0, 0], [0, 0]]
```

세 번째 결과는 많은 사람을 놀라게 합니다. `* 3`은 안쪽 리스트 하나를 가리키는 참조를 반복하므로, 바꾼 내용이 모든 행에 나타납니다(Python Software Foundation, n.d.-h). `import` 문은 02-03장에서 설명합니다.

## 단계별 설명

답을 보기 전에 다음 프로그램을 손으로 따라가 보십시오.

```python
x = [10, 20]
y = x
x = x + [30]
y.append(40)
print(x)
print(y)
```

**예상 출력**

```text
[10, 20, 30]
[10, 20, 40]
```

| 줄 | 일어나는 일 | `x` | `y` |
|---|---|---|---|
| `x = [10, 20]` | 리스트 생성 | [10, 20] | — |
| `y = x` | 같은 리스트에 두 번째 이름 | [10, 20] | 같은 리스트 |
| `x = x + [30]` | `+`가 **새** 리스트를 만들고, `x`가 이제 그것을 가리킴 | [10, 20, 30] (새 리스트) | [10, 20] |
| `y.append(40)` | 원래 리스트를 변경 | [10, 20, 30] | [10, 20, 40] |

여기에는 서로 다른 두 가지 동작이 있습니다. 이름에 **대입**하면 그 이름이 다른 것을 가리키게 되고, 다른 이름은 그대로입니다. `append`처럼 객체를 **변경**하면, 그 객체를 가리키는 모든 이름에서 바뀐 것이 보입니다.

## 기본 원리부터 구현하기

텍스트를 다루는 프로그램은 흔히 **어휘 목록**(vocabulary)을 만드는 것으로 시작합니다. 텍스트에 나오는 서로 다른 단어에 번호를 붙인 목록입니다. 다음 프로그램은 네 가지 구조를 모두 사용합니다. 문장은 지어낸 것입니다.

```python
sentences = [
    "the cat sat",
    "the dog sat",
    "the cat ran",
]

counts = {}  # 단어 -> 나온 횟수
for sentence in sentences:
    for word in sentence.split():  # split()은 공백에서 자릅니다
        counts[word] = counts.get(word, 0) + 1

vocabulary = sorted(counts)  # 딕셔너리를 정렬하면 키를 정렬합니다
word_to_id = {word: i for i, word in enumerate(vocabulary)}

print(counts)
print(vocabulary)
print(word_to_id)

encoded = [[word_to_id[word] for word in s.split()] for s in sentences]
print(encoded)

first_words = set(sentences[0].split())
second_words = set(sentences[1].split())
print(sorted(first_words & second_words))

pairs = sorted((-n, word) for word, n in counts.items())  # 튜플
for negative_count, word in pairs[:3]:  # 가장 자주 나온 세 개
    print(word, -negative_count)
```

**예상 출력**

```text
{'the': 3, 'cat': 2, 'sat': 2, 'dog': 1, 'ran': 1}
['cat', 'dog', 'ran', 'sat', 'the']
{'cat': 0, 'dog': 1, 'ran': 2, 'sat': 3, 'the': 4}
[[4, 0, 3], [4, 1, 3], [4, 0, 2]]
['sat', 'the']
the 3
cat 2
sat 2
```

새 도구가 세 가지 나옵니다. `enumerate`는 항목을 위치와 함께 줍니다. 튜플은 항목을 차례로 비교하므로, `(-n, word)`를 정렬하면 개수가 가장 많은 것이 앞에 오고 개수가 같으면 알파벳 순서가 됩니다(Python Software Foundation, n.d.-c). `sorted(...)` 안의 표현식은 대괄호가 없는 컴프리헨션과 비슷합니다.

> **단순화 (Simplification):** 여기서는 텍스트를 공백에서 자릅니다. 실제 텍스트에는 문장 부호가 있고, 한국어에서는 단어에 조사가 붙는 경우가 많습니다. 토큰화는 08-02장에서 다룹니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| `IndexError` | 인덱스가 끝을 넘음. 마지막 인덱스는 `len(x) - 1` | 길이를 확인하거나, 마지막 항목에는 `x[-1]` 사용 |
| `KeyError` | 딕셔너리에 없는 키 | `in`으로 확인하거나 `get` 사용 |
| 리스트가 "저절로 바뀜" | 이름 두 개가 리스트 하나를 가리킴 | 별도의 리스트가 필요하면 `.copy()`로 복사 |
| 한 행을 바꾸면 모든 행이 바뀜 | `[[0] * n] * m`으로 표를 만듦 | 컴프리헨션으로 만들기 |
| 정렬한 뒤 변수가 `None`이 됨 | `x = x.sort()`가 `sort`의 반환값을 저장함 | `x.sort()`만 쓰거나 `x = sorted(x)` |
| 리스트를 키나 집합 항목으로 쓸 때 `TypeError` | 리스트는 가변이라 해시할 수 없음 | 튜플 사용 |
| 함수의 기본값 리스트가 호출할 때마다 늘어남 | 기본값은 함수를 정의할 때 한 번만 만들어짐 | 기본값을 `None`으로 하고 안에서 리스트 만들기(연습 문제 5) |

## 요약

- 리스트는 순서가 있는 가변 모음이며, 인덱스는 0부터 시작하고 슬라이스는 새 리스트를 만듭니다.
- 튜플은 값을 묶은 불변 모음이며, 여러 이름으로 풀어 받을 수 있습니다.
- 딕셔너리는 중복 없는 키에 값을 대응시키며 추가한 순서를 유지합니다.
- 집합은 중복 없는 항목을 순서 없이 담습니다.
- 컴프리헨션은 표현식 하나로 다른 모음에서 새 모음을 만듭니다.
- 대입과 함수 호출은 객체를 공유합니다. 독립된 것이 필요하면 복사하고, 중첩된 데이터에는 깊은 복사를 사용합니다.

## 연습 문제

1. ★ 다음에는 리스트, 튜플, 딕셔너리, 집합 중 무엇을 쓰겠습니까? 한 주의 일별 기온, 상품 이름별 가격, 사이트를 방문한 서로 다른 사람들, 바뀌지 않는 (위도, 경도) 쌍
2. ★★ `letters = ["a", "b", "c", "d", "e"]`일 때, 앞의 두 항목, 뒤의 두 항목, 거꾸로 된 리스트를 만드는 표현식을 쓰십시오.
3. ★★ `marks = {"Mina": 92, "Jun": 67, "Sora": 80}`에서 컴프리헨션을 사용해 점수가 80 이상인 이름을 이름순 리스트로 만드십시오.
4. ★★ 실행하지 않고 답하십시오. `p = [1, 2]`, `q = [p, p]`, `p.append(3)`, `print(q)`를 차례로 실행하면 무엇이 출력됩니까?
5. ★★★ 아래 함수는 호출할 때마다 빈 바구니로 시작하도록 만들려던 것입니다. `def add(item, basket=[]): basket.append(item); return basket`을 `print(add("apple"))`, `print(add("pear"))` 순서로 호출합니다. 출력을 예측하고, 그 이유를 설명한 다음, 고치십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

리스트(순서가 중요하고 같은 값이 반복될 수 있음), 딕셔너리(이름에서 가격으로), 집합(중복 없음), 튜플(함께 묶이고 바뀌지 않는 두 값)입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

```python
letters = ["a", "b", "c", "d", "e"]
print(letters[:2])
print(letters[-2:])
print(letters[::-1])  # 간격 -1은 거꾸로 갑니다
```

**예상 출력**

```text
['a', 'b']
['d', 'e']
['e', 'd', 'c', 'b', 'a']
```

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
marks = {"Mina": 92, "Jun": 67, "Sora": 80}
passed = sorted([name for name, mark in marks.items() if mark >= 80])
print(passed)
```

**예상 출력**

```text
['Mina', 'Sora']
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

`[[1, 2, 3], [1, 2, 3]]`이 출력됩니다. `q`의 두 항목은 모두 `p`와 같은 리스트이므로, 추가한 3이 양쪽에서 보입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

기본값 리스트는 함수를 정의할 때 한 번만 만들어지며, `basket` 인자를 주지 않은 모든 호출이 그 리스트를 함께 씁니다(Python Software Foundation, n.d.-g).

```python
def add(item, basket=[]):
    basket.append(item)
    return basket


print(add("apple"))
print(add("pear"))


def add_fixed(item, basket=None):
    if basket is None:
        basket = []  # 호출할 때마다 새 리스트
    basket.append(item)
    return basket


print(add_fixed("apple"))
print(add_fixed("pear"))
```

**예상 출력**

```text
['apple']
['apple', 'pear']
['apple']
['pear']
```

</details>

## 참고 문헌

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Data model*. https://docs.python.org/3.14/reference/datamodel.html
  - Supports: 가변 객체와 불변 객체(3.1절).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: An informal introduction to Python*. https://docs.python.org/3.14/tutorial/introduction.html
  - Supports: 리스트, 0부터 세는 인덱스, 슬라이스(3.1.2절, 3.1.3절).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Data structures*. https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: 리스트 메서드(5.1절), 튜플과 풀어 받기(5.3절), 집합(5.4절), 딕셔너리와 키로 쓸 수 있는 값(5.5절), `items`와 `enumerate`(5.6절), 순서 있는 모음의 항목별 비교(5.8절).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: 간격을 지정하는 슬라이스("Common Sequence Operations" 절), 딕셔너리가 삽입 순서를 유지한다는 점("Mapping Types — dict" 절).
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Expressions*. https://docs.python.org/3.14/reference/expressions.html
  - Supports: 리스트, 집합, 딕셔너리 컴프리헨션("Displays for lists, sets and dictionaries" 절).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: copy — shallow and deep copy operations*. https://docs.python.org/3.14/library/copy.html
  - Supports: 대입은 객체를 복사하지 않는다는 점, 얕은 복사와 깊은 복사(모듈 도입부).
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: More control flow tools*. https://docs.python.org/3.14/tutorial/controlflow.html
  - Supports: 인자는 객체 참조로 전달된다는 점(4.8절), 기본값은 한 번만 평가된다는 점(4.9.1절).
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: Programming FAQ*. https://docs.python.org/3.14/faq/programming.html
  - Supports: `*`로 리스트를 반복하면 안쪽 리스트가 아니라 참조를 복사한다는 점("How do I create a multidimensional list?" 항목).

## 관련 장

- [02-01 파이썬 기초](01-python-basics.md)
- [02-03 모듈과 실행 환경](03-modules-and-environments.md)
- [02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md)
- [02-05 NumPy 배열](05-numpy-arrays.md)
- [02-07 파일과 문자 인코딩](07-files-and-text-encoding.md)

[← 02-01 파이썬 기초](01-python-basics.md) · [02부](README.md) · [02-03 모듈과 실행 환경 →](03-modules-and-environments.md)
