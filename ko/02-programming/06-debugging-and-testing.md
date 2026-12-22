# 디버깅과 테스트

**한국어** · [English](../../en/02-programming/06-debugging-and-testing.md)

← 02-05 NumPy 배열 · [02부](README.md) · [02-07 파일과 문자 인코딩 →](07-files-and-text-encoding.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 트레이스백을 읽고 프로그램이 실패한 줄 찾기
- 예상한 오류를 `try`와 `except`로 처리하기
- `breakpoint()`로 프로그램을 멈추고 디버거에서 들여다보기
- 반드시 참이어야 하는 조건을 `assert`로 적기
- `unittest`로 테스트를 작성하고 결과 읽기

## 선수 지식

- [02-02 파이썬 자료 구조](02-python-data-structures.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 Python 설정을 사용하십시오. `mkdir frilai-02-06`과 `cd frilai-02-06`을 차례로 입력해 폴더를 만들고, 각 파일을 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행하십시오.

## 동기와 직관

처음 작성한 프로그램은 맞을 때보다 틀릴 때가 더 많습니다. 정상입니다. 중요한 것은 무언가 **틀렸다는 사실**과 **틀린 위치**를 얼마나 빨리 알아내는가입니다.

실패에는 두 종류가 있습니다.

- 프로그램이 오류 보고를 남기고 **멈춥니다**. 보고를 보면 어디를 살펴야 할지 알 수 있습니다.
- 프로그램이 **끝까지 실행되고** 틀린 답을 출력합니다. 아무것도 알려 주지 않습니다. 이쪽이 더 위험하며, 머신러닝에서는 흔합니다. 한 줄이 틀려도 그럴듯해 보이는 숫자가 나올 수 있습니다.

디버깅은 실패의 원인을 찾는 일입니다. 테스트는 프로그램이 해야 할 일을 여전히 하는지 반복해서 자동으로 확인하는 일입니다.

## 핵심 용어

- 버그(bug)
- 예외(exception)
- 트레이스백(traceback)
- 디버거(debugger)
- 중단점(breakpoint)
- 단언(assertion)
- 단위 테스트(unit test)
- 테스트 케이스(test case)

## 개념과 정의

> **정의 (Definition): 버그와 디버깅**
> 버그(bug)는 프로그램이 의도와 다르게 동작하게 만드는 잘못입니다. 디버깅(debugging)은 버그를 찾아 없애는 작업입니다.

> **정의 (Definition): 예외와 트레이스백**
> 예외(exception)는 프로그램이 실행되는 동안 Python이 발견하는 오류입니다(Python Software Foundation, n.d.-a). 트레이스백(traceback)은 예외가 일어난 때에 어떤 호출들이 진행 중이었는지 알려 주는 보고입니다.

### 트레이스백 읽기

아래 내용을 `average.py`로 저장합니다. 일부러 문제를 넣은 프로그램입니다.

<!-- ci: expect-error=ZeroDivisionError -->
```python
def average(values):
    total = sum(values)
    return total / len(values)


scores = []  # 빈 리스트
print(average(scores))
```

Python 3.14로 실행하면 다음과 같은 보고가 출력됩니다. `File` 줄에 나오는 폴더는 여러분의 파일이 있는 폴더이며, Python 버전에 따라 줄에 표시하는 모양이 조금 다를 수 있습니다.

```text
Traceback (most recent call last):
  File "/private/tmp/frilai-02-06/average.py", line 7, in <module>
    print(average(scores))
          ~~~~~~~^^^^^^^^
  File "/private/tmp/frilai-02-06/average.py", line 3, in average
    return total / len(values)
           ~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

내장 함수 `sum`은 리스트의 항목을 모두 더합니다. 보고는 **아래에서부터** 읽으십시오.

1. 마지막 줄은 예외 종류와 설명입니다. `ZeroDivisionError: division by zero`, 즉 0으로 나누었습니다.
2. 바로 위 줄들은 실패한 줄을 정확히 보여 줍니다. `average` 안의 3번째 줄입니다.
3. 더 위에는 그 함수를 호출한 7번째 줄이 있습니다. "most recent call last"는 가장 바깥 호출에서 가장 안쪽 호출 순서로 나열한다는 뜻입니다.

실패한 줄이 항상 잘못이 있는 줄은 아닙니다. 여기서 나눗셈은 3번째 줄에서 일어나지만, 원인은 6번째 줄에서 넘긴 리스트가 비어 있다는 것입니다.

가장 자주 만나는 예외는 다음과 같습니다(Python Software Foundation, n.d.-b).

| 종류 | 흔한 원인 |
|---|---|
| `SyntaxError` | 올바른 Python 코드가 아니어서 아무 줄도 실행되지 않음 |
| `NameError` | 없는 이름을 사용함. 철자 실수가 많음 |
| `TypeError` | 자료형이 맞지 않는 값. 예: `"3" + 1` |
| `ValueError` | 자료형은 맞지만 쓸 수 없는 값. 예: `int("abc")` |
| `IndexError` | 모음의 범위를 벗어난 위치 |
| `KeyError` | 딕셔너리([02-02](02-python-data-structures.md) 참고)에 없는 키 |
| `ZeroDivisionError` | 0으로 나눔 |

### 예상한 예외 처리하기

어떤 실패는 미리 예상할 수 있습니다. 숫자가 있어야 할 자리에 단어가 든 파일이 그런 예입니다. 이런 예외는 붙잡아서 어떻게 할지 정할 수 있습니다(Python Software Foundation, n.d.-a). 아래 내용을 `catch.py`로 저장합니다.

```python
texts = ["12", "7", "seven", "30"]
numbers = []
for text in texts:
    try:
        numbers.append(int(text))  # ValueError가 날 수 있습니다
    except ValueError:
        print("skipped:", text)

print(numbers)
```

**예상 출력**

```text
skipped: seven
[12, 7, 30]
```

Python은 `try` 블록을 실행합니다. 그 안에서 `ValueError`가 나면 `except` 블록으로 건너간 뒤 실행을 이어 갑니다. 예상하는 예외의 이름을 적으십시오. 이름 없는 `except:`는 예상하지 못한 잘못까지 숨깁니다.

직접 작성한 코드에서도 같은 방식으로 문제를 알릴 수 있습니다. `raise ValueError("lengths differ")` 문은 그 메시지를 담은 `ValueError`를 일으킵니다.

### 오류 메시지가 없을 때

다음 함수는 가장 큰 수를 반환해야 합니다. `largest.py`로 저장합니다.

```python
def largest(values):
    best = 0
    for value in values:
        if value > best:
            best = value
    return best


print(largest([3, 9, 4]))
print(largest([-3, -1, -7]))
```

**예상 출력**

```text
9
0
```

두 번째 답은 틀렸습니다. 0은 리스트에 있지도 않습니다. 다음 순서로 진행하면 믿을 만합니다.

1. 항상 실패를 일으키는 입력으로 문제를 **재현**합니다.
2. 손으로 따라갈 수 있을 만큼 입력을 **줄입니다**.
3. **안을 들여다봅니다**. 프로그램이 하는 일과 예상한 일을 비교합니다.
4. 증상이 아니라 원인을 **고칩니다**.
5. 같은 버그가 몰래 돌아오지 못하도록 **테스트를 남깁니다**.

안을 들여다보는 가장 간단한 방법은 값을 출력하는 것입니다. f-문자열에서 `{name=}`은 이름과 값을 함께 출력합니다(Python Software Foundation, n.d.-c).

```python
def largest(values):
    best = 0
    for value in values:
        print(f"{value=} {best=}")  # 임시 출력: 확인한 뒤 지웁니다
        if value > best:
            best = value
    return best


print(largest([-3, -1]))
```

**예상 출력**

```text
value=-3 best=0
value=-1 best=0
0
```

`best`가 0에서 시작하는데, 0은 모든 음수보다 큽니다. 첫 번째 항목에서 시작하도록 `best = values[0]`으로 고치면 됩니다.

### 디버거

> **정의 (Definition): 디버거와 중단점**
> 디버거(debugger)는 실행 중인 프로그램을 멈춰 놓고 들여다보며 한 단계씩 실행하게 해 주는 도구입니다. 중단점(breakpoint)은 프로그램이 멈추는 지점입니다.

Python에는 `pdb`라는 디버거가 들어 있습니다. 내장 함수 `breakpoint()`는 그 줄에서 프로그램을 멈추고 디버거를 시작합니다(Python Software Foundation, n.d.-d). 아래 내용을 `pause.py`로 저장합니다.

<!-- ci: skip: waits for the reader to type debugger commands -->
```python
def largest(values):
    best = 0
    for value in values:
        breakpoint()  # 반복할 때마다 여기에서 멈춥니다
        if value > best:
            best = value
    return best


print(largest([-3, -1]))
```

`(Pdb)` 프롬프트에는 짧은 명령을 입력합니다(Python Software Foundation, n.d.-d).

| 명령 | 뜻 |
|---|---|
| `p 표현식` | 표현식의 값 출력 |
| `l` | 현재 줄 주변의 코드 보기 |
| `n` | 호출하는 함수 안으로 들어가지 않고 다음 줄 실행 |
| `s` | 현재 줄이 호출하는 함수 안으로 들어가기 |
| `w` | 현재 위치, 즉 진행 중인 호출 보기 |
| `c` | 다음 중단점까지 계속 실행 |
| `q` | 디버거를 끝내고 프로그램 중단 |

다음은 Python 3.14에서 `pause.py`를 실행한 예입니다. `(Pdb)` 뒤의 글자는 직접 입력한 것입니다. 폴더 이름과 일부 세부 내용은 컴퓨터와 버전에 따라 다릅니다.

```text
> /private/tmp/frilai-02-06/pause.py(4)largest()
-> breakpoint()  # 반복할 때마다 여기에서 멈춥니다
(Pdb) l
  1  	def largest(values):
  2  	    best = 0
  3  	    for value in values:
  4  ->	        breakpoint()  # 반복할 때마다 여기에서 멈춥니다
  5  	        if value > best:
  6  	            best = value
  7  	    return best
  8  	
  9  	
 10  	print(largest([-3, -1]))
[EOF]
(Pdb) p value, best
(-3, 0)
(Pdb) n
> /private/tmp/frilai-02-06/pause.py(5)largest()
-> if value > best:
(Pdb) p value > best
False
(Pdb) c
> /private/tmp/frilai-02-06/pause.py(4)largest()
-> breakpoint()  # 반복할 때마다 여기에서 멈춥니다
(Pdb) p value, best
(-1, 0)
(Pdb) q
Quitting pdb will kill the process. Quit anyway? [y/n] y
```

화살표 `->`는 이미 실행한 줄이 아니라 **다음에** 실행할 줄을 가리킵니다.

### 단언

> **정의 (Definition): 단언**
> 단언(assertion)은 이 지점에서 어떤 조건이 반드시 참이어야 한다고 적는 문입니다. Python에서 `assert 조건, 메시지`는 조건이 거짓이면 `AssertionError`를 일으킵니다(Python Software Foundation, n.d.-e).

단언은 조용히 지나갈 틀린 답을 원인 가까이에서 눈에 띄는 실패로 바꿉니다. 다음 프로그램에서 `return [`로 시작하는 줄은 리스트 컴프리헨션([02-02](02-python-data-structures.md))이며, 각 값을 `total`로 나눈 새 리스트를 만듭니다. 아래 내용을 `check.py`로 저장합니다.

<!-- ci: expect-error=AssertionError -->
```python
def normalize(values):
    total = sum(values)
    assert total > 0, "the values must add up to more than zero"
    return [value / total for value in values]


print(normalize([0, 0]))
```

트레이스백의 마지막 줄은 다음과 같습니다.

```text
AssertionError: the values must add up to more than zero
```

> **주의:** Python을 `-O` 옵션으로 시작하면 `assert` 문은 건너뜁니다(Python Software Foundation, n.d.-f). 단언은 프로그래밍 실수를 잡는 데 쓰십시오. 사용자나 파일에서 들어온 잘못된 입력을 거절할 때는 항상 실행되는 `if`와 `raise ValueError("...")`를 사용하십시오.

## 단계별 설명

**중앙값**(median)은 정렬한 리스트의 가운데 값입니다. 내장 함수 `sorted`는 항목을 오름차순으로 늘어놓은 새 리스트를 반환합니다. 값의 개수가 짝수이면 가운데 두 값의 평균입니다. 다음은 첫 번째 시도입니다. `median.py`로 저장합니다.

```python
def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    return ordered[middle]


print(median([5, 1, 3]))
print(median([4, 1, 3, 2]))
```

**예상 출력**

```text
3
3
```

**재현하고 줄입니다.** `[5, 1, 3]`의 결과는 맞습니다. `[4, 1, 3, 2]`는 2.5가 나와야 합니다. 더 짧으면서 실패하는 입력은 `[1, 2]`이며, 1.5를 기대합니다.

**안을 들여다봅니다.** 손으로 계산합니다.

| 입력 | `ordered` | `len // 2` | 반환값 | 기대값 |
|---|---|---|---|---|
| `[5, 1, 3]` | [1, 3, 5] | 1 | 3 | 3 |
| `[1, 2]` | [1, 2] | 1 | 2 | 1.5 |
| `[4, 1, 3, 2]` | [1, 2, 3, 4] | 2 | 3 | 2.5 |

**원인을 찾습니다.** 길이가 짝수일 때 가운데 두 값 중 위쪽 값만 반환합니다.

**고치고 다시 확인합니다.** 아래 내용을 `median_fixed.py`로 저장합니다.

```python
def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:  # 길이가 홀수
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


print(median([5, 1, 3]))
print(median([1, 2]))
print(median([4, 1, 3, 2]))
```

**예상 출력**

```text
3
1.5
2.5
```

## 기본 원리부터 구현하기

출력한 숫자를 눈으로 확인하는 방식은 규모가 커지면 통하지 않습니다. 비교는 컴퓨터에 맡깁니다. 테스트는 `assert`로 결과와 정답을 비교하는 함수입니다. 작은 반복문으로 모든 테스트를 실행하고 하나씩 결과를 알릴 수 있습니다. 아래 내용을 `tiny_tests.py`로 저장합니다.

```python
def mean_squared_error(predictions, labels):
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


def test_perfect_prediction():
    assert mean_squared_error([1, 2], [1, 2]) == 0


def test_known_value():
    assert mean_squared_error([1, 1], [0, 2]) == 1


def test_lengths_must_match():
    try:
        mean_squared_error([1], [1, 5])
    except ValueError:
        return  # 원하던 결과입니다
    assert False, "no error for lists of different length"


tests = [test_perfect_prediction, test_known_value, test_lengths_must_match]
for test in tests:
    try:
        test()
        print("pass", test.__name__)
    except AssertionError as error:
        print("FAIL", test.__name__, "-", error)
```

**예상 출력**

```text
pass test_perfect_prediction
pass test_known_value
FAIL test_lengths_must_match - no error for lists of different length
```

`except AssertionError as error:`의 `as error`는 예외에 `error`라는 이름을 붙여, 프로그램이 그 메시지를 출력할 수 있게 합니다. 여기서 `zip`은 두 리스트의 항목을 짝짓고, `test.__name__`은 함수의 이름이며, `assert False`는 항상 실패합니다. `zip`은 짧은 쪽이 끝나면 아무 말 없이 멈춥니다(Python Software Foundation, n.d.-g). 세 번째 테스트가 바로 그 점을 찾아냈습니다. 한 줄을 더하면 고칠 수 있습니다.

```python
def mean_squared_error(predictions, labels):
    if len(predictions) != len(labels):
        raise ValueError("lengths differ")
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


try:
    mean_squared_error([1], [1, 5])
except ValueError as error:
    print("ValueError:", error)
```

**예상 출력**

```text
ValueError: lengths differ
```

## 실전 구현

> **정의 (Definition): 단위 테스트와 테스트 케이스**
> 단위 테스트(unit test)는 프로그램의 작은 부분 하나, 보통 함수 하나를 확인합니다. `unittest`에서 테스트 케이스(test case)는 테스트의 단위이며, 특정한 입력에 대해 특정한 반응이 나오는지 확인합니다(Python Software Foundation, n.d.-h).

표준 라이브러리 모듈 `unittest`는 앞의 반복문이 하던 일과 그보다 훨씬 많은 일을 해 줍니다. `import` 줄은 모듈을 사용할 수 있게 합니다. 모듈은 02-03장에서 설명합니다. 아래 내용을 `test_mse.py`로 저장합니다.

<!-- ci: no-output -->
```python
import unittest


def mean_squared_error(predictions, labels):
    if len(predictions) != len(labels):
        raise ValueError("lengths differ")
    total = 0
    for prediction, label in zip(predictions, labels):
        total = total + (prediction - label) ** 2
    return total / len(labels)


class TestMeanSquaredError(unittest.TestCase):
    def test_perfect_prediction(self):
        self.assertEqual(mean_squared_error([1, 2], [1, 2]), 0)

    def test_fractions(self):
        result = mean_squared_error([0.1, 0.2], [0.0, 0.0])
        self.assertAlmostEqual(result, 0.025)  # 실수는 "충분히 가까운지" 확인합니다

    def test_lengths_must_match(self):
        with self.assertRaises(ValueError):
            mean_squared_error([1], [1, 5])


if __name__ == "__main__":
    unittest.main()
```

구성 요소는 다음과 같습니다.

- `class TestMeanSquaredError(unittest.TestCase):`는 관련 있는 테스트를 묶습니다. 이 클래스는 `unittest.TestCase`를 상속합니다. 즉 `assertEqual`처럼 `TestCase`가 할 수 있는 일을 모두 물려받습니다. 지금은 `class`를 "이름을 붙인 함수 묶음"으로, `self`를 그 함수들에 반드시 필요한 첫 번째 매개변수로 읽으면 됩니다.
- `with self.assertRaises(ValueError):`는 아래에 들여 쓴 줄에서 `ValueError`가 나야만 통과합니다.
- 메서드는 클래스 안에 정의한 함수입니다. 이름이 `test`로 시작하는 메서드가 테스트입니다(Python Software Foundation, n.d.-h).
- `assertEqual`, `assertAlmostEqual`, `assertRaises`는 비교하고 결과를 알립니다. `assertAlmostEqual`은 기본적으로 두 값의 차이를 소수점 아래 7자리에서 반올림해 확인합니다.
- `if __name__ == "__main__":`은 "이 파일을 직접 실행할 때만"이라는 뜻입니다.

`python3 test_mse.py`를 실행하면 다음과 같이 출력됩니다. `Ran` 줄의 시간은 실행할 때마다 달라집니다.

```text
...
----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
```

점 하나는 통과한 테스트 하나입니다. `F`는 단언이 실패한 경우이고, `E`는 예상하지 못한 예외가 난 경우입니다.

테스트는 실패할 수 있어야 쓸모가 있습니다. 다음 프로그램은 틀렸던 예전 `median`을 테스트합니다. 테스트를 직접 실행하고, 실행할 때마다 달라지지 않는 내용만 출력합니다. `test_median.py`로 저장합니다.

```python
import io
import unittest


def median(values):
    ordered = sorted(values)
    return ordered[len(ordered) // 2]  # 버그가 그대로 있습니다


class TestMedian(unittest.TestCase):
    def test_odd_length(self):
        self.assertEqual(median([5, 1, 3]), 3)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            median([])


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMedian)
report = io.StringIO()  # 글로 된 보고를 화면에 내지 않고 모아 둡니다
result = unittest.TextTestRunner(stream=report).run(suite)

print("ran:", result.testsRun)
for test, _ in result.failures:  # 단언이 거짓이었습니다
    print("failure:", test.id().split(".")[-1])  # 마지막 점 뒤의 부분
for test, _ in result.errors:  # 다른 예외가 일어났습니다
    print("error:", test.id().split(".")[-1])
print("all passed:", result.wasSuccessful())
```

**예상 출력**

```text
ran: 3
failure: test_even_length
error: test_empty_list
all passed: False
```

`test.id()`는 테스트의 전체 이름을 점으로 이어서 반환하며, `split(".")[-1]`은 그 마지막 부분인 메서드 이름만 남깁니다. `io.StringIO()`는 메모리에만 있는 텍스트 파일이며, `_`는 쓰지 않는 값에 흔히 붙이는 이름입니다.

**실패**(failure)는 코드가 실행되었지만 답이 틀렸다는 뜻입니다. **오류**(error)는 테스트가 예상하지 않은 예외가 났다는 뜻입니다. 여기서는 `ValueError` 대신 `IndexError`가 났습니다.

큰 프로젝트에서는 테스트를 이름이 `test`로 시작하는 별도의 파일에 두고, `python3 -m unittest`가 그 파일들을 찾아 실행하게 합니다(Python Software Foundation, n.d.-h).

> **참고:** 테스트를 통과했다는 것은 시험해 본 입력에서 맞다는 뜻이지, 모든 입력에서 맞다는 뜻은 아닙니다. 프로그램이 깨지기 쉬운 입력을 고르십시오. 빈 리스트, 항목 하나, 음수, 짝수 길이와 홀수 길이 같은 것들입니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 트레이스백의 위쪽부터 읽다가 길을 잃음 | 가장 유용한 줄은 맨 아래에 있음 | 마지막 줄을 먼저 읽고 위로 올라가기 |
| 버그가 숨은 채 프로그램이 계속 실행됨 | 이름 없는 `except:`가 모든 것을 잡음 | 예상하는 예외 종류만 잡기 |
| 어떤 실행에서는 검사가 사라짐 | `-O`를 쓰면 `assert`를 건너뜀 | 입력 검사에는 `if`와 `raise` 사용 |
| `unittest`가 `Ran 0 tests`를 출력함 | 메서드 이름이 `test`로 시작하지 않거나, 클래스가 `unittest.TestCase`를 상속하지 않음 | 메서드 이름이나 클래스 줄 고치기 |
| 아주 작은 차이로 실수 테스트가 실패함 | `assertEqual`은 정확히 같아야 함 | `assertAlmostEqual` 사용 |
| 프로그램이 `(Pdb)` 프롬프트에서 멈춤 | 코드에 `breakpoint()`가 남아 있음 | `c`나 `q`를 입력한 뒤 그 줄 지우기 |

## 요약

- 트레이스백은 아래에서부터 읽습니다. 예외 종류와 설명, 실패한 줄, 호출한 쪽 순서입니다.
- 예상하는 예외만 잡습니다.
- 오류 없이 답이 틀리면 재현하고, 줄이고, 들여다보고, 고치고, 테스트를 남깁니다.
- `breakpoint()`는 프로그램을 디버거에서 멈춥니다. 주로 `p`, `n`, `s`, `c`를 씁니다.
- `assert`는 참이어야 하는 조건을 적습니다. 입력을 검사하는 방법은 아닙니다.
- `unittest`는 테스트를 자동으로 실행하며 실패와 오류를 구분합니다.

## 연습 문제

1. ★ 트레이스백이 `KeyError: 'age'`로 끝났습니다. 어떤 종류의 객체를 사용했을 가능성이 크며, 무엇이 잘못되었습니까?
2. ★★ `a / b`를 반환하되 `b`가 0이면 `None`을 반환하는 함수 `safe_ratio(a, b)`를 `try`와 `except`를 사용해 작성하십시오.
3. ★★ 다음 함수는 리스트의 짝수 개수를 세려는 것이지만 `[2, 4, 5]`에 대해 2가 아니라 1을 반환합니다. 버그를 찾아 고치십시오.

   ```text
   def count_even(values):
       count = 0
       for v in values:
           if v % 2 == 0:
               count = 1
       return count
   ```
4. ★★ 연습 문제 3에서 고친 `count_even`을 확인하는 `assert` 문 세 개를 작성하십시오. 빈 리스트도 포함하십시오.
5. ★★★ 고친 `median`에 대해 홀수 길이, 짝수 길이, 값 하나를 확인하는 `unittest.TestCase`를 작성하십시오. 테스트 개수와 모두 통과했는지만 출력되도록 실행하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

딕셔너리입니다. 프로그램이 키 `'age'`를 요청했는데 딕셔너리에 그 키가 없습니다. 키의 철자와 딕셔너리에 실제로 든 내용을 확인하십시오.

</details>

<details markdown="1">
<summary>풀이 2</summary>

```python
def safe_ratio(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


print(safe_ratio(6, 3))
print(safe_ratio(1, 0))
```

**예상 출력**

```text
2.0
None
```

</details>

<details markdown="1">
<summary>풀이 3</summary>

`count = 1`은 짝수를 만날 때마다 개수를 다시 1로 만듭니다. `count = count + 1`로 개수를 더해야 합니다.

```python
def count_even(values):
    count = 0
    for v in values:
        if v % 2 == 0:
            count = count + 1
    return count


print(count_even([2, 4, 5]))
```

**예상 출력**

```text
2
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

통과한 `assert`는 아무것도 출력하지 않습니다.

<!-- ci: no-output -->
```python
def count_even(values):
    count = 0
    for v in values:
        if v % 2 == 0:
            count = count + 1
    return count


assert count_even([2, 4, 5]) == 2
assert count_even([1, 3]) == 0
assert count_even([]) == 0
```

</details>

<details markdown="1">
<summary>풀이 5</summary>

```python
import io
import unittest


def median(values):
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


class TestMedian(unittest.TestCase):
    def test_odd_length(self):
        self.assertEqual(median([5, 1, 3]), 3)

    def test_even_length(self):
        self.assertEqual(median([4, 1, 3, 2]), 2.5)

    def test_single_value(self):
        self.assertEqual(median([7]), 7)


suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestMedian)
result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
print(result.testsRun, result.wasSuccessful())
```

**예상 출력**

```text
3 True
```

</details>

## 참고 문헌

- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Errors and exceptions*. https://docs.python.org/3.14/tutorial/errors.html
  - Supports: 예외는 실행 중에 발견되는 오류라는 점, 오류 메시지 읽기, `try`와 `except`(8.2절, 8.3절).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in exceptions*. https://docs.python.org/3.14/builtins/exceptions.html
  - Supports: 표에 있는 각 예외 종류의 뜻("Concrete exceptions" 절).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: 형식 문자열 리터럴의 `=` 지정자(7.1.1절).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: pdb — The Python debugger*. https://docs.python.org/3.14/library/pdb.html
  - Supports: `breakpoint()`로 디버거에 들어가는 방법, `p`, `l`, `n`, `s`, `w`, `c`, `q` 명령("Debugger commands" 절).
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: Simple statements*. https://docs.python.org/3.14/reference/simple_stmts.html
  - Supports: `assert` 문과 그것을 건너뛰는 조건(7.3절).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: Command line and environment*. https://docs.python.org/3.14/using/cmdline.html
  - Supports: `-O` 옵션이 `assert` 문을 제거한다는 점("-O" 항목).
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: `zip`은 가장 짧은 입력이 끝나면 멈춘다는 점("zip" 항목).
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: unittest — Unit testing framework*. https://docs.python.org/3.14/library/unittest.html
  - Supports: 테스트 케이스, `test`로 시작하는 이름 규칙, 단언 메서드("Basic example" 절), `assertAlmostEqual`의 기본값 7자리, 테스트 찾기("Test Discovery" 절).

## 관련 장

- [02-01 파이썬 기초](01-python-basics.md)
- [02-03 모듈과 실행 환경](03-modules-and-environments.md)
- [02-07 파일과 문자 인코딩](07-files-and-text-encoding.md)

← 02-05 NumPy 배열 · [02부](README.md) · [02-07 파일과 문자 인코딩 →](07-files-and-text-encoding.md)
