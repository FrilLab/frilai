# 파이썬 기초

**한국어** · [English](../../en/02-programming/01-python-basics.md)

[← 00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md) · [02부](README.md) · [02-02 파이썬 자료 구조 →](02-python-data-structures.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 스크립트를 실행하고, 어떤 순서로 줄이 실행되는지 예측하기
- 기본 자료형을 구별하고, 간단한 산술과 비교의 결과를 예측하기
- 변수로 값에 이름을 붙이고, f-문자열로 읽기 좋은 출력 만들기
- `if`, `elif`, `else`로 할 일 고르기
- `for`와 `while` 반복문으로 일을 되풀이하기
- 매개변수와 반환값이 있는 함수를 작성하고, `return`과 `print`의 차이 설명하기

## 선수 지식

- [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)

00부에서 이미 프로그램을 실행해 보았습니다. 이 장에서는 속도를 늦추고, 그 프로그램을 이루던 조각들을 하나씩 설명합니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.12–3.14를 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

Python이 아직 없다면 [00-02](../00-orientation/02-how-machines-learn.md#준비-터미널을-열고-python-확인하기)의 준비 과정을 따라 Python 3.14.11을 설치하십시오. `mkdir frilai-02-01`과 `cd frilai-02-01`을 차례로 입력해 이 장에서 쓸 폴더를 만드십시오. 아래의 각 프로그램을 그 폴더에 파일로 저장한 다음 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행합니다.

## 동기와 직관

프로그램은 컴퓨터에게 내리는 명령을 적은 목록입니다. Python은 파일을 위에서 아래로 읽으며 명령을 하나씩 실행합니다.

이것만으로는 아주 짧은 프로그램밖에 만들 수 없습니다. 다음 세 가지 도구가 실행 순서를 바꿉니다.

- **선택**: 어떤 것이 참일 때만 일부 줄 실행
- **반복**: 같은 줄을 여러 번 실행
- **호출**: 이름 붙인 줄의 묶음으로 건너갔다가 돌아오기

이 세 가지 도구와 몇 가지 값만 있으면 00부의 모든 프로그램과 이 책의 대부분의 프로그램을 작성할 수 있습니다.

## 핵심 용어

- 값(value)
- 자료형(type)
- 변수(variable)
- 표현식(expression)
- 문(statement)
- 조건(condition)
- 인자(argument)
- 반환값(return value)

인터프리터, 스크립트, 반복문, 함수는 [00-02](../00-orientation/02-how-machines-learn.md)에서 소개했습니다.

## 개념과 정의

> **정의 (Definition): 값과 자료형**
> 값(value)은 `3`, `0.5`, `"cat"` 같은 데이터 하나입니다. 자료형(type)은 그 데이터가 어떤 종류이고 어떤 연산을 할 수 있는지를 정합니다(Python Software Foundation, n.d.-a).

> **정의 (Definition): 표현식과 문**
> 표현식(expression)은 `2 + 3`처럼 값을 만들어 내는 코드 조각입니다. 문(statement)은 대입, `if`, `for`처럼 Python이 실행하는 명령입니다.

### 스크립트 실행

인터프리터에 파일 이름을 주면 스크립트가 실행됩니다(Python Software Foundation, n.d.-b). 아래 내용을 `order.py`로 저장합니다.

```python
# 줄은 위에서 아래로 하나씩 실행됩니다
print("first")
print("second")
print(2 + 3)  # 표현식을 먼저 계산한 다음 출력합니다
```

**예상 출력**

```text
first
second
5
```

`#`부터는 주석입니다. Python은 그 줄의 나머지를 무시합니다. Python이 어떤 줄을 실행할 수 없으면, 멈추고 오류 보고를 출력합니다. 보고의 마지막 줄을 먼저 읽으십시오. 그 줄에 오류의 종류가 적혀 있습니다(Python Software Foundation, n.d.-c). 오류 보고는 02-06장에서 자세히 다룹니다.

### 값과 자료형

아래 내용을 `values.py`로 저장합니다.

```python
# type()은 값의 자료형을 알려 줍니다
print(type(7))  # int: 정수
print(type(7.0))  # float: 소수점이 있는 수
print(type("7"))  # str: 텍스트(문자열)
print(type(True))  # bool: True 또는 False
print(type(None))  # None: "값이 없음"

print(7 / 2)  # 나눗셈의 결과는 항상 float입니다
print(7 // 2)  # 몫 나눗셈: 정수로 내림합니다
print(7 % 2)  # 나머지
print(2 ** 10)  # 거듭제곱
print(2 + 3 * 4)  # *를 +보다 먼저 계산합니다
print((2 + 3) * 4)
print(0.1 + 0.2)
```

**예상 출력**

```text
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'NoneType'>
3.5
3
1
1024
14
20
0.30000000000000004
```

마지막 줄은 프로그램의 버그가 아닙니다. 컴퓨터는 `float`를 이진수로 저장하는데, 0.1 같은 대부분의 십진 소수는 근삿값으로만 저장할 수 있습니다(Python Software Foundation, n.d.-d). 그러므로 계산한 두 float를 `==`로 비교하지 마십시오. 00-03장에서 허용 오차를 사용했듯이, 두 값이 충분히 가까운지 확인합니다. 수가 어떻게 저장되는지는 01-02장에서 설명합니다.

### 변수와 대입

> **정의 (Definition): 변수**
> 변수(variable)는 값을 가리키는 이름입니다. `=`로 쓰는 대입문은 이름이 어떤 값을 가리키게 합니다.

`=`는 "같다"가 아니라 "이제 ~를 가리킨다"로 읽습니다. Python은 오른쪽을 먼저 계산한 다음, 그 결과에 왼쪽의 이름을 붙입니다. 아래 내용을 `variables.py`로 저장합니다.

```python
count = 3
price = 2.5
total = count * price  # 오른쪽을 먼저 계산합니다
print(total)

count = count + 1  # 오른쪽에서는 count의 이전 값을 사용합니다
print(count)
print(total)  # total은 저절로 바뀌지 않습니다

a, b = 1, 2
a, b = b, a  # 맞바꾸기: 오른쪽 값 두 개를 먼저 읽습니다
print(a, b)
```

**예상 출력**

```text
7.5
4
7.5
2 1
```

`count`가 바뀐 뒤에도 `total`은 7.5 그대로입니다. 대입은 계산식이 아니라 계산 결과를 저장합니다.

이름에는 글자, 숫자, `_`를 쓸 수 있고, 숫자로 시작할 수는 없습니다. 대문자와 소문자는 다릅니다. `Total`과 `total`은 서로 다른 이름입니다(Python Software Foundation, n.d.-e). 값의 뜻을 알 수 있는 이름을 고르십시오.

### 텍스트

텍스트 값은 문자열(string)이라고 하며 따옴표 안에 씁니다(Python Software Foundation, n.d.-f). 아래 내용을 `text.py`로 저장합니다.

```python
name = "Mina"
score = 87.456
print("Hello, " + name)  # +는 두 문자열을 이어 붙입니다
print("-" * 10)  # *는 문자열을 반복합니다
print(len(name))  # 글자 수
print(f"{name} scored {score:.1f}")  # f-문자열: {} 안에 표현식을 씁니다

typed = "42"  # 숫자처럼 보이는 텍스트
print(typed + "1")
print(int(typed) + 1)  # int()는 텍스트를 정수로 바꿉니다
print(float("2.5") * 2)
```

**예상 출력**

```text
Hello, Mina
----------
4
Mina scored 87.5
421
43
5.0
```

f-문자열은 따옴표 앞에 `f`를 붙인 문자열입니다. `{...}`는 그 안에 있는 표현식의 값으로 바뀌고, `:.1f`는 소수점 아래 한 자리까지 표시하라는 뜻입니다(Python Software Foundation, n.d.-g).

`typed + "1"` 줄은 자료형이 중요한 이유를 보여 줍니다. `+`는 문자열은 이어 붙이고 숫자는 더합니다.

### 조건

> **정의 (Definition): 조건**
> 조건(condition)은 참인지 거짓인지에 따라 프로그램이 다음에 할 일이 정해지는 표현식입니다.

비교 연산자는 `==`(같다), `!=`(다르다), `<`, `<=`, `>`, `>=`입니다. 조건은 `and`, `or`, `not`으로 결합합니다(Python Software Foundation, n.d.-h). 아래 내용을 `branch.py`로 저장합니다.

```python
temperature = 23

if temperature >= 30:
    print("hot")
elif temperature >= 15:  # 위의 검사가 False일 때만 검사합니다
    print("mild")
else:
    print("cold")

print(temperature == 23)
print(10 <= temperature < 20)  # 비교는 이어 쓸 수 있습니다
print(temperature > 0 and temperature % 2 == 1)

name = ""
if not name:  # 빈 문자열은 False로 취급합니다
    print("no name given")
```

**예상 출력**

```text
mild
True
False
True
no name given
```

세 가지 규칙을 기억하십시오.

1. `if` 줄은 콜론 `:`으로 끝나고, 아래의 들여 쓴 줄이 그 `if`에 속합니다. 공백 네 칸을 사용합니다.
2. Python은 검사를 위에서부터 확인하고, 처음으로 참이 된 갈래 하나만 실행합니다(Python Software Foundation, n.d.-i).
3. `=`는 값을 대입합니다. `==`는 두 값을 비교합니다.

`False`가 아니어도 조건에서 거짓으로 취급하는 값이 있습니다. `0`, `0.0`, `""`, `None`, 그리고 `[]` 같은 빈 모음입니다(Python Software Foundation, n.d.-a).

### 반복문

`for` 반복문은 순서가 있는 모음의 항목을 하나씩 처리합니다. `range(n)`은 0부터 `n - 1`까지의 정수를 만듭니다. 끝값은 포함하지 않습니다(Python Software Foundation, n.d.-i). `while` 반복문은 조건이 참인 동안 되풀이합니다(Python Software Foundation, n.d.-f). 아래 내용을 `loops.py`로 저장합니다.

```python
for i in range(3):  # 0, 1, 2
    print("i is", i)

print(list(range(2, 11, 3)))  # 시작, 끝(포함하지 않음), 간격

value = 100
steps = 0
while value > 1:  # 조건이 True인 동안 반복합니다
    value = value // 2
    steps = steps + 1
print("halved", steps, "times")

for number in [4, 7, -1, 9]:
    if number < 0:
        break  # 반복문을 바로 빠져나갑니다
    if number % 2 == 0:
        continue  # 다음 항목으로 넘어갑니다
    print("odd", number)
```

**예상 출력**

```text
i is 0
i is 1
i is 2
[2, 5, 8]
halved 6 times
odd 7
```

무엇을 하나씩 처리할지 알 때는 `for`를 씁니다. 멈출 조건만 알 때는 `while`을 씁니다. `while` 반복문에서는 반복문 안의 무언가가 언젠가 조건을 거짓으로 만들어야 합니다. 프로그램이 끝나지 않으면 터미널에서 Ctrl+C를 눌러 멈춥니다.

### 함수

> **정의 (Definition): 매개변수, 인자, 반환값**
> 매개변수(parameter)는 함수 정의에 적은 이름입니다. 인자(argument)는 함수를 호출할 때 넘기는 값입니다. 반환값(return value)은 호출이 돌려주는 값입니다.

[00-03](../00-orientation/03-first-learning-algorithm.md)에서 "매개변수"는 $w$ 같은, 학습으로 조절하는 숫자를 뜻하기도 했습니다. 두 쓰임은 서로 다르며, 어느 뜻인지는 문맥으로 알 수 있습니다.

아래 내용을 `functions.py`로 저장합니다.

```python
def rectangle_area(width, height):  # width와 height는 매개변수입니다
    area = width * height  # area는 함수 안에서만 존재합니다
    return area


def greet(name, greeting="Hello"):  # greeting에는 기본값이 있습니다
    print(f"{greeting}, {name}")


result = rectangle_area(3, 4)  # 3과 4는 인자입니다
print(result + 1)

greet("Mina")
greet("Jun", greeting="Welcome")  # 키워드 인자

nothing = greet("Sora")  # greet에는 return 문이 없습니다
print(nothing)
```

**예상 출력**

```text
13
Hello, Mina
Welcome, Jun
Hello, Sora
None
```

`print`는 사람에게 보여 줍니다. `return`은 값을 프로그램에 돌려주어 다른 코드가 사용할 수 있게 합니다. `return` 문이 없는 함수는 `None`을 반환합니다(Python Software Foundation, n.d.-i).

함수 안에서 대입한 이름은 **지역(local)** 이름입니다. 함수가 실행되는 동안에만 존재합니다(Python Software Foundation, n.d.-i). 여기서 `area`는 `rectangle_area` 밖에서는 사용할 수 없습니다.

## 단계별 설명

프로그램을 한 줄씩 손으로 따라가 보는 것이 이해하는 가장 확실한 방법입니다. 다음 프로그램은 리스트에서 가장 큰 수를 찾습니다. `largest.py`로 저장합니다.

```python
numbers = [3, 8, 2, 11, 5]
largest = numbers[0]  # [0]은 첫 번째 항목입니다
for number in numbers[1:]:  # [1:]은 첫 번째 뒤의 모든 항목입니다
    if number > largest:
        largest = number
    print("saw", number, "largest so far", largest)
print("answer", largest)
```

**예상 출력**

```text
saw 8 largest so far 8
saw 2 largest so far 8
saw 11 largest so far 11
saw 5 largest so far 11
answer 11
```

손으로 할 때는 반복문을 한 번 돌 때마다 한 행씩 적습니다.

| 회차 | `number` | `number > largest`인가? | 회차가 끝난 뒤 `largest` |
|---|---|---|---|
| 시작 | — | — | 3 |
| 1 | 8 | 예 | 8 |
| 2 | 2 | 아니요 | 8 |
| 3 | 11 | 예 | 11 |
| 4 | 5 | 아니요 | 11 |

표와 출력이 일치합니다. 일치하지 않는다면, 처음으로 달라지는 행이 여러분의 이해와 프로그램이 갈라지는 곳입니다. 리스트는 [02-02](02-python-data-structures.md)에서 자세히 설명합니다.

## 기본 원리부터 구현하기

이제 모두 합쳐 보겠습니다. 어떤 프로그램이 메시지마다 0에서 1 사이의 점수를 매기고, 사람이 어느 메시지가 스팸인지 표시해 두었다고 합시다. 점수가 **임계값(threshold)** 이상이면 스팸이라고 판정하며, 사람의 판단과 가장 자주 일치하는 임계값을 찾으려 합니다. 점수와 레이블은 학습용으로 지어낸 것입니다.

00-02의 아이디어가 다시 나옵니다. 후보를 몇 개 시험해 보고, 학습 데이터에서 가장 잘하는 것을 남깁니다. 아래 내용을 `threshold.py`로 저장합니다.

```python
# 각 쌍은 (점수, 레이블)입니다. 레이블 True는 "스팸"을 뜻합니다
train = [(0.1, False), (0.3, False), (0.4, True), (0.7, True), (0.9, True), (0.2, False)]


def predict(score, threshold):
    return score >= threshold  # 비교 결과가 이미 True 또는 False입니다


def count_correct(data, threshold):
    correct = 0
    for score, label in data:
        if predict(score, threshold) == label:
            correct = correct + 1
    return correct


best_threshold = None
best_correct = -1
for threshold in [0.2, 0.35, 0.5, 0.8]:
    correct = count_correct(train, threshold)
    print(f"threshold {threshold:.2f}: {correct} of {len(train)} correct")
    if correct > best_correct:  # 가장 좋은 것 중 첫 번째를 남깁니다
        best_threshold = threshold
        best_correct = correct

print("chosen threshold", best_threshold)
```

**예상 출력**

```text
threshold 0.20: 4 of 6 correct
threshold 0.35: 6 of 6 correct
threshold 0.50: 5 of 6 correct
threshold 0.80: 4 of 6 correct
chosen threshold 0.35
```

아래에서 위로 읽어 보십시오. 반복문은 임계값을 하나씩 시험합니다. `count_correct`는 임계값 하나에서 일치하는 수를 셉니다. `predict`는 판정 하나를 내립니다. 함수마다 한 가지 일을 하고, 이름이 그 일을 알려 줍니다.

학습 데이터에서 여섯 개 중 여섯 개를 맞혔다고 해서 새 메시지에 대해 확실히 알 수 있는 것은 없습니다. 00-02에서처럼, 확인하려면 평가용 데이터가 필요합니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| `if`, `for`, `def` 줄에서 `SyntaxError` | 콜론 `:`이 빠짐 | 줄 끝에 `:` 붙이기 |
| `IndentationError` | 블록의 줄이 고르지 않게 들여 써졌거나 들여 쓰지 않음 | 블록의 모든 줄을 공백 네 칸 들여 쓰기 |
| `if x = 3:`에서 `SyntaxError` | `=`는 대입이며 비교가 아님 | `==` 쓰기 |
| `NameError` | 이름의 철자가 틀렸거나, 대입하기 전에 사용했거나, 함수의 지역 이름임 | 철자, 순서, 이름을 대입한 위치 확인 |
| `"3" + 1`에서 `TypeError` | 문자열과 숫자는 더할 수 없음 | `int("3")`이나 `str(1)`로 변환 |
| 함수의 결과가 `None` | 함수가 값을 출력만 하고 반환하지 않음 | `return` 사용 |
| 프로그램이 끝나지 않음 | `while` 반복문의 조건이 거짓이 되지 않음 | Ctrl+C를 누른 다음, 반복문 안에서 값을 바꾸기 |

## 요약

- Python은 스크립트를 위에서 아래로 실행하며, 선택, 반복, 호출이 그 순서를 바꿉니다.
- 모든 값에는 자료형이 있습니다. 여기서 다룬 기본 자료형은 `int`, `float`, `str`, `bool`, `None`입니다.
- `=`는 값에 이름을 붙입니다. `==`는 비교합니다.
- `if`, `elif`, `else`는 처음으로 참인 갈래를 실행합니다. 들여쓰기가 어디에 속하는지를 나타냅니다.
- `for`는 순서가 있는 모음을 차례로 처리합니다. `while`은 조건이 참인 동안 반복합니다.
- 함수는 인자를 받아 값을 반환합니다. `print`는 보여 주기만 합니다.

## 연습 문제

1. ★ 다음 값의 자료형은 각각 무엇입니까? `5`, `5.0`, `"5"`, `5 > 3`, `10 / 5`
2. ★ 실행하지 않고 답하십시오. `x = 4`, `y = x * 2`, `x = 10`, `print(x, y)`를 차례로 실행하면 무엇이 출력됩니까?
3. ★★ 점수가 90 이상이면 `"A"`, 80 이상이면 `"B"`, 그 밖에는 `"C"`를 반환하는 함수 `grade(score)`를 작성하십시오. 95, 90, 89, 10으로 시험하십시오.
4. ★★ 1부터 100까지의 정수를 모두 더해 출력하는 반복문을 작성하십시오. 그런 다음 공식 $n(n+1)/2$로 확인하십시오.
5. ★★★ 정수 `n`이 2 이상이고 1과 자기 자신 외의 약수가 없으면 `True`를 반환하는 함수 `is_prime(n)`을 작성하십시오. 이 함수로 30보다 작은 소수를 출력하십시오.

## 풀이

<details>
<summary>풀이 1</summary>

`int`, `float`, `str`, `bool`, `float`입니다. `/` 나눗셈은 결과가 정수여도 `float`를 만듭니다.

</details>

<details>
<summary>풀이 2</summary>

`10 8`이 출력됩니다. `y`는 `x`가 4일 때 계산되었고, 나중에 `x`를 바꾸어도 `y`는 바뀌지 않습니다.

</details>

<details>
<summary>풀이 3</summary>

```python
def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    else:
        return "C"


for score in [95, 90, 89, 10]:
    print(score, grade(score))
```

**예상 출력**

```text
95 A
90 A
89 B
10 C
```

검사의 순서가 중요합니다. `score >= 80`을 먼저 검사하면 95점이 `"B"`가 됩니다.

</details>

<details>
<summary>풀이 4</summary>

```python
total = 0
for number in range(1, 101):  # 101은 포함하지 않습니다
    total = total + number

print(total)
print(100 * 101 // 2)
```

**예상 출력**

```text
5050
5050
```

</details>

<details>
<summary>풀이 5</summary>

```python
def is_prime(n):
    if n < 2:
        return False
    for divisor in range(2, n):
        if n % divisor == 0:
            return False  # return은 반복문도 끝냅니다
    return True


primes = []
for number in range(30):
    if is_prime(number):
        primes.append(number)
print(primes)
```

**예상 출력**

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

이 반복문은 가능한 약수를 모두 시험합니다. 단순하지만 큰 수에서는 느립니다. 방법의 비용을 비교하는 법은 02-04장에서 다룹니다.

</details>

## 참고 문헌

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: 자료형과 그 연산, 거짓으로 취급하는 값("Truth Value Testing" 절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Using the Python interpreter*. https://docs.python.org/3.14/tutorial/interpreter.html
  - Supports: 인터프리터에 파일 이름을 주면 그 스크립트를 실행한다는 점(2.1절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Errors and exceptions*. https://docs.python.org/3.14/tutorial/errors.html
  - Supports: 구문 오류와 예외, 오류 메시지의 마지막 줄이 무슨 일이 일어났는지 알려 준다는 점(8.1절, 8.2절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Floating-point arithmetic: issues and limitations*. https://docs.python.org/3.14/tutorial/floatingpoint.html
  - Supports: 부동소수점 수는 이진 분수로 저장하므로 대부분의 십진 소수는 근삿값이 된다는 점(15장 도입부).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Lexical analysis*. https://docs.python.org/3.14/reference/lexical_analysis.html
  - Supports: 이름에 쓸 수 있는 문자와, 이름이 대소문자를 구별한다는 점("Names (identifiers and keywords)" 절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: An informal introduction to Python*. https://docs.python.org/3.14/tutorial/introduction.html
  - Supports: 따옴표로 쓰는 문자열, 이어 붙이기와 반복(3.1.2절), `while` 반복문(3.2절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: 형식 문자열 리터럴과 형식 지정자(7.1.1절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: Data structures*. https://docs.python.org/3.14/tutorial/datastructures.html
  - Supports: 비교, 비교의 연결, `and`, `or`, `not` 연산자(5.7절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.
- Python Software Foundation. (n.d.-i). *Python 3.14 documentation: More control flow tools*. https://docs.python.org/3.14/tutorial/controlflow.html
  - Supports: `if`(4.1절), `for`(4.2절), `range`(4.3절), `break`와 `continue`(4.4절), 함수, 지역 이름, `None` 반환(4.8절), 기본값 인자와 키워드 인자(4.9.1절, 4.9.2절).
  - Verified: 2026-12-22, drafting agent, against the 3.14.11 documentation.

## 관련 장

- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)
- [00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md)
- [02-02 파이썬 자료 구조](02-python-data-structures.md)
- 02-03 모듈과 실행 환경
- 02-06 디버깅과 테스트

[← 00-03 첫 번째 학습 알고리즘](../00-orientation/03-first-learning-algorithm.md) · [02부](README.md) · [02-02 파이썬 자료 구조 →](02-python-data-structures.md)
