# 알고리즘과 복잡도

**한국어** · [English](../../en/02-programming/04-algorithms-and-complexity.md)

[← 02-03 모듈과 실행 환경](03-modules-and-environments.md) · [02부](README.md) · [02-05 NumPy 배열 →](05-numpy-arrays.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 입력 크기가 n일 때 프로그램이 하는 기본 연산의 횟수 세기
- 그 횟수가 늘어나는 모양을 빅오 표기법으로 나타내기
- 선형 탐색과 이진 탐색을 작성하고, 이진 탐색을 쓸 수 있는 때 말하기
- 기저 조건이 있는 재귀 함수 작성하기
- 해시 테이블이 평균적으로 키를 빨리 찾는 이유와, 그렇지 않은 때 설명하기

## 선수 지식

- [02-02 파이썬 자료 구조](02-python-data-structures.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

## 시작하기 전에

`mkdir frilai-02-04`와 `cd frilai-02-04`를 차례로 입력해 폴더를 만들고, 각 파일을 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행하십시오.

## 동기와 직관

1부터 100까지의 수 하나를 마음속으로 정하고 친구에게 맞히게 해 보십시오. 친구가 추측할 때마다 "더 크다" 또는 "더 작다"라고 알려 줍니다. 1, 2, 3 순서로 부르는 친구는 100번까지 걸릴 수 있습니다. 남은 범위의 가운데를 항상 부르는 친구는 많아야 7번이면 됩니다.

두 친구 모두 정답을 맞힙니다. 다른 것은 **방법**이며, 범위가 커질수록 차이도 커집니다. 범위가 백만이면 첫 번째 방법은 백만 번이 걸릴 수 있고, 두 번째 방법은 많아야 20번입니다.

머신러닝은 많은 데이터를 다루므로, 이 차이가 프로그램이 끝나느냐 마느냐를 가릅니다. 여기서는 시간을 재지 않고 **연산 횟수를 세어** 방법을 비교합니다. 시간은 컴퓨터에 따라 다르지만 횟수는 그렇지 않습니다.

## 핵심 용어

- 알고리즘(algorithm)
- 시간 복잡도(time complexity)
- 빅오 표기법(big-O notation)
- 선형 탐색(linear search)
- 이진 탐색(binary search)
- 재귀(recursion)
- 해시 함수(hash function)
- 해시 테이블(hash table)

## 개념과 정의

> **정의 (Definition): 알고리즘**
> 알고리즘(algorithm)은 입력을 출력으로 바꾸는 정확한 단계의 유한한 목록입니다.

> **정의 (Definition): 시간 복잡도**
> 알고리즘의 시간 복잡도(time complexity)는 입력의 크기(보통 n으로 씁니다)에 따라 기본 연산의 횟수가 늘어나는 정도를 나타냅니다(Morin, n.d.).

**기본 연산**은 비교 한 번, 덧셈 한 번처럼 비용이 n에 따라 달라지지 않는 단계입니다. **최악의 경우**(worst case)는 크기 n인 입력 중 연산이 가장 많이 필요한 입력입니다.

### 선형 탐색과 이진 탐색

> **정의 (Definition): 선형 탐색과 이진 탐색**
> 선형 탐색(linear search)은 찾는 값이 나오거나 끝날 때까지 항목을 하나씩 확인합니다. 이진 탐색(binary search)은 **정렬된** 리스트에서 씁니다. 가운데 항목을 확인하고, 찾는 값이 있을 수 없는 절반을 버립니다.

Python의 `bisect` 모듈은 정렬된 리스트에서 이진 탐색을 합니다(Python Software Foundation, n.d.-a). 여기서는 단계를 세기 위해 직접 작성합니다.

### 재귀

> **정의 (Definition): 재귀**
> 함수가 자기 자신을 호출하면 재귀(recursion) 함수입니다. 자신을 호출하지 않고 답하는 입력인 **기저 조건**(base case)이 필요하며, 그 밖의 모든 호출은 기저 조건에 가까워져야 합니다.

1 × 2 × … × n, 곧 n의 팩토리얼이 대표적인 예입니다. 아래 내용을 `factorial.py`로 저장합니다.

```python
def factorial(n):
    if n <= 1:  # 기저 조건
        return 1
    return n * factorial(n - 1)  # 더 작은 문제


print(factorial(1))
print(factorial(5))
```

**예상 출력**

```text
1
120
```

`factorial(5)`는 `factorial(4)`를 기다리고, 그것은 다시 `factorial(3)`을 기다립니다. 기다리는 호출은 저마다 메모리를 쓰며, 너무 많이 쌓이면 Python이 멈춥니다. 이 한도는 인터프리터가 비정상 종료하지 않도록 지켜 줍니다(Python Software Foundation, n.d.-b). 기저 조건이 없는 함수는 이 한도에 부딪힙니다.

<!-- ci: expect-error=RecursionError -->
```python
def forever(n):
    return forever(n - 1)  # 기저 조건이 없습니다


forever(10)
```

이 프로그램은 `RecursionError`를 내며 멈춥니다.

### 해시 테이블

딕셔너리는 어떻게 모든 항목을 확인하지 않고 키를 찾습니까?

> **정의 (Definition): 해시 함수와 해시 테이블**
> 해시 함수(hash function)는 키를 정수로 바꿉니다. 해시 테이블(hash table)은 그 수로 정해진 개수의 자리(버킷, bucket) 중 하나를 골라 키를 저장합니다(Morin, n.d.).

키를 찾을 때는 수를 다시 계산해 그 버킷만 확인합니다. 서로 다른 키가 같은 버킷에 들어갈 수 있는데, 이를 **충돌**(collision)이라고 합니다. 키가 고르게 퍼지고 테이블이 차면서 함께 커지면 버킷마다 항목이 적게 유지되어, 큰 테이블에서도 작은 테이블과 비슷한 시간에 찾습니다. 많은 키가 한 버킷에 몰리면 하나씩 확인해야 합니다(Morin, n.d.).

Python의 `dict`와 `set`은 해싱을 바탕으로 합니다. `hash()`가 문자열에 매기는 수는 Python을 실행할 때마다 달라지며, 의도된 동작입니다(Python Software Foundation, n.d.-c). 그래서 아래의 장난감 테이블은 언제나 같은 버킷이 나오도록 간단한 함수를 따로 씁니다.

## 수학적 기초

빅오 표기법(big-O notation)은 횟수를 나타내는 식에서 n이 클 때 중요한 부분만 남깁니다.

$$
f(n) = O(g(n))
$$

"f(n)은 빅오 g(n)이다"라고 읽습니다. 0보다 큰 상수 c와 시작점 n₀가 있어서, n₀ 이상인 모든 n에 대해 f(n)이 g(n)의 c배 이하라는 뜻입니다(Morin, n.d.). 말로 풀면, 상수 배를 빼면 f는 g보다 빨리 커지지 않는다는 것입니다.

예를 들어 n이 5 이상이면 3n + 5는 4n 이하이므로, 3n + 5는 $O(n)$입니다. 실제로는 가장 빨리 커지는 항만 남기고 상수 계수를 버립니다.

| 표기 | 이름 | 예 |
|---|---|---|
| $O(1)$ | 상수 시간 | 인덱스로 리스트 항목 읽기 |
| $O(\log n)$ | 로그 시간 | 이진 탐색 |
| $O(n)$ | 선형 시간 | 선형 탐색 |
| $O(n \log n)$ | "n log n" | 병합 정렬 |
| $O(n^2)$ | 이차 시간 | 모든 쌍 비교 |

여기서 $\log n$은 밑이 2인 로그입니다. n을 반으로 몇 번쯤 나누면 1이 되는지를 뜻합니다. 밑을 바꾸면 상수 배만 달라지므로 빅오 표기법에는 밑을 쓰지 않아도 됩니다.

> **단순화 (Simplification):** 빅오는 상한이며, 상수 계수를 무시하고, 작은 입력에 대해서는 아무것도 말해 주지 않습니다. 항목이 열 개라면 $O(n^2)$ 방법이 더 빠를 수도 있습니다. 실제 실행 시간을 재는 방법은 02-08장에서 다룹니다.

## 단계별 설명

여덟 개의 수가 정렬된 다음 리스트에서 23을 이진 탐색으로 찾아보겠습니다. `low`와 `high`는 찾는 값이 아직 있을 수 있는 구간의 인덱스이고, `middle`은 `(low + high) // 2`입니다.

```text
index:  0  1  2   3   4   5   6   7
value:  2  5  8  12  16  23  38  56
```

| 단계 | `low` | `high` | `middle` | 그 자리의 값 | 판단 |
|---|---|---|---|---|---|
| 1 | 0 | 7 | 3 | 12 | 12는 23보다 작으므로 오른쪽을 찾음 |
| 2 | 4 | 7 | 5 | 23 | 찾음 |

두 번 확인으로 충분했습니다. 선형 탐색이었다면 항목 여섯 개를 확인했을 것입니다.

## 기본 원리부터 구현하기

### 탐색 단계 세기

아래 내용을 `search.py`로 저장합니다.

```python
def linear_search(items, target):
    steps = 0
    for i, item in enumerate(items):
        steps += 1
        if item == target:
            return i, steps
    return None, steps


def binary_search(items, target):  # items는 정렬되어 있어야 합니다
    low, high = 0, len(items) - 1
    steps = 0
    while low <= high:
        middle = (low + high) // 2
        steps += 1  # 항목 하나를 확인
        if items[middle] == target:
            return middle, steps
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return None, steps


print(binary_search([2, 5, 8, 12, 16, 23, 38, 56], 23))

for n in [10, 1000, 1_000_000]:  # _는 긴 수를 읽기 좋게 할 뿐입니다
    items = range(n)  # 0부터 n - 1까지의 수, 이미 정렬됨
    worst = n - 1  # 마지막 항목
    print(n, linear_search(items, worst)[1], binary_search(items, worst)[1])
```

**예상 출력**

```text
(5, 2)
10 10 4
1000 1000 10
1000000 1000000 20
```

n을 1000배 하면 선형 탐색의 횟수는 1000배가 되지만, 이진 탐색의 횟수는 10 정도만 늘어납니다.

### 정렬의 비교 횟수 세기

**선택 정렬**(selection sort)은 남은 것 중 가장 작은 항목을 거듭 찾습니다. **병합 정렬**(merge sort)은 리스트를 반으로 나누고, 각 절반을 재귀로 정렬한 다음, 정렬된 두 절반을 합칩니다. 아래 내용을 `sorting.py`로 저장합니다.

```python
def selection_sort(items):
    items = list(items)  # 복사본에서 작업
    comparisons = 0
    for i in range(len(items)):
        smallest = i
        for j in range(i + 1, len(items)):
            comparisons += 1
            if items[j] < items[smallest]:
                smallest = j
        items[i], items[smallest] = items[smallest], items[i]  # 교환
    return items, comparisons


def merge_sort(items):
    if len(items) <= 1:  # 기저 조건
        return list(items), 0
    half = len(items) // 2
    left, left_count = merge_sort(items[:half])
    right, right_count = merge_sort(items[half:])
    merged, i, j, count = [], 0, 0, left_count + right_count
    while i < len(left) and j < len(right):
        count += 1
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    return merged + left[i:] + right[j:], count


print(selection_sort([5, 2, 9, 1])[0], merge_sort([5, 2, 9, 1])[0])

for n in [8, 64, 1024]:
    data = [(i * 37) % n for i in range(n)]  # 0부터 n - 1까지를 섞은 것
    print(n, selection_sort(data)[1], merge_sort(data)[1])
```

**예상 출력**

```text
[1, 2, 5, 9] [1, 2, 5, 9]
8 28 17
64 2016 318
1024 523776 8161
```

선택 정렬은 항상 n(n − 1)/2번 비교하므로 $O(n^2)$입니다. 병합 정렬은 $O(n \log n)$입니다(Morin, n.d.). 항목 비교만으로 정렬하는 방법은 최악의 경우 이보다 낮은 차수가 될 수 없습니다(Morin, n.d.).

실제 프로그램에서는 `sorted`나 `list.sort`를 사용하십시오. 이 둘은 **안정 정렬**(stable sort)입니다. 키가 같은 항목은 원래 순서를 유지합니다(Python Software Foundation, n.d.-d).

### 재귀가 같은 일을 반복할 때

피보나치 수는 0, 1로 시작하고, 그다음 수는 바로 앞 두 수의 합입니다. 아래 내용을 `fibonacci.py`로 저장합니다.

```python
def fib_slow(n):  # (값, 호출 횟수)를 반환합니다
    if n < 2:
        return n, 1
    first, first_calls = fib_slow(n - 1)
    second, second_calls = fib_slow(n - 2)
    return first + second, first_calls + second_calls + 1


def fib_memo(n, seen):
    if n < 2:
        return n, 1
    if n in seen:  # 이미 아는 답
        return seen[n], 1
    first, first_calls = fib_memo(n - 1, seen)
    second, second_calls = fib_memo(n - 2, seen)
    seen[n] = first + second  # 답을 기억합니다
    return seen[n], first_calls + second_calls + 1


for n in [10, 20]:
    value, slow_calls = fib_slow(n)
    memo_calls = fib_memo(n, {})[1]
    print(n, value, slow_calls, memo_calls)
```

**예상 출력**

```text
10 55 177 19
20 6765 21891 39
```

첫 번째 함수는 같은 작은 문제를 몇 번이고 다시 풉니다. 답을 딕셔너리에 기억해 두는 **메모이제이션**(memoization)을 쓰면 수천 번의 호출이 수십 번으로 줄어듭니다.

### 작은 해시 테이블

아래 내용을 `hash_table.py`로 저장합니다.

```python
def toy_hash(word):
    number = 0
    for letter in word:
        number = number * 31 + ord(letter)  # ord: 글자의 번호
    return number


def build_table(words, size):
    # 버킷마다 빈 리스트 하나. _는 쓰지 않는 값에 붙이는 이름입니다
    buckets = [[] for _ in range(size)]
    for word in words:
        buckets[toy_hash(word) % size].append(word)
    return buckets


def lookup(buckets, word):
    comparisons = 0
    for stored in buckets[toy_hash(word) % len(buckets)]:
        comparisons += 1
        if stored == word:
            return True, comparisons
    return False, comparisons


words = [f"word{i}" for i in range(1000)]
for size in [1, 10, 2000]:
    table = build_table(words, size)
    # sum은 모든 수를 더합니다
    total = sum(lookup(table, word)[1] for word in words)
    print(size, total / len(words))
```

**예상 출력**

```text
1 500.5
10 50.5
2000 1.287
```

마지막 열은 저장된 단어를 찾는 데 필요한 평균 비교 횟수입니다. 버킷이 하나면 테이블은 리스트와 같습니다. 버킷이 단어보다 많으면 비교 한 번에 가깝게 찾습니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 있는 항목을 이진 탐색이 찾지 못함 | 리스트가 정렬되어 있지 않음 | 먼저 정렬하거나 선형 탐색 사용 |
| 이진 탐색이 끝나지 않음 | `low`나 `high`가 `middle`을 지나 이동하지 않음 | `middle + 1`과 `middle - 1` 사용 |
| `RecursionError` | 기저 조건이 없거나 도달하지 못하거나, 재귀가 너무 깊음 | 기저 조건을 확인하거나 반복문 사용 |
| 100개에서는 괜찮은데 1,000,000개에서 멈춘 듯함 | 중첩 반복문, 또는 반복문 안에서 리스트에 `in` 사용 | 포함 여부 확인에는 집합이나 딕셔너리 사용 |
| "빅오가 같으니 속도도 같다"고 생각함 | 빅오는 상수 계수를 버림 | 차이가 중요하면 측정하기 |

## 요약

- 알고리즘은 입력 크기에 따라 연산 횟수가 늘어나는 모양으로 비교합니다.
- 빅오는 가장 빨리 커지는 항을 남기고 상수 계수를 무시합니다.
- 선형 탐색은 $O(n)$이고, 이진 탐색은 $O(\log n)$이지만 정렬된 데이터가 필요합니다.
- 재귀 함수에는 기저 조건이 필요하며, 결과를 기억하면 반복 작업을 없앨 수 있습니다.
- 병합 정렬은 $O(n \log n)$이고, 선택 정렬 같은 단순한 방법은 $O(n^2)$입니다.
- 해시 테이블은 키가 버킷에 고르게 퍼질 때 평균적으로 빠릅니다.

## 연습 문제

1. ★ 다음을 느리게 커지는 것부터 빠르게 커지는 순서로 놓으십시오. $O(n^2)$, $O(1)$, $O(n \log n)$, $O(n)$, $O(\log n)$
2. ★★ 단계별 설명의 리스트에서 5를 이진 탐색으로 찾는 과정을 따라가고, 확인하는 값을 순서대로 적으십시오.
3. ★★ 모든 쌍을 비교해 중복을 찾는 함수와 집합을 사용하는 함수를 작성하고, 서로 다른 항목 1000개에 대해 두 함수의 단계 수를 세십시오.
4. ★★ `for i in range(n)` 안에 `for j in range(n)`이 있으면 빅오는 무엇입니까? `range(n)`을 도는 반복문 두 개가 중첩되지 않고 차례로 있으면 무엇입니까?
5. ★★★ 이진 탐색을 재귀 함수로 작성하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

$O(1)$, $O(\log n)$, $O(n)$, $O(n \log n)$, $O(n^2)$ 순서입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

12를 확인하고(너무 크므로 왼쪽으로 감), 5를 확인한 뒤 끝납니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
def has_duplicate_pairs(items):
    steps = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            steps += 1
            if items[i] == items[j]:
                return True, steps
    return False, steps


def has_duplicate_set(items):
    seen, steps = set(), 0
    for item in items:
        steps += 1
        if item in seen:
            return True, steps
        seen.add(item)  # add는 집합에 항목을 넣습니다
    return False, steps


data = list(range(1000))
print(has_duplicate_pairs(data))
print(has_duplicate_set(data))
```

**예상 출력**

```text
(False, 499500)
(False, 1000)
```

쌍을 비교하는 방법은 $O(n^2)$이고, 집합을 쓰는 방법은 평균적으로 $O(n)$이며 집합을 위한 메모리를 더 씁니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

중첩하면 n × n 단계이므로 $O(n^2)$입니다. 차례로 있으면 2n 단계이므로 $O(n)$입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

```python
def search(items, target, low, high):
    if low > high:  # 기저 조건: 남은 것이 없음
        return None
    middle = (low + high) // 2
    if items[middle] == target:
        return middle
    if items[middle] < target:
        return search(items, target, middle + 1, high)
    return search(items, target, low, middle - 1)


items = [2, 5, 8, 12, 16, 23, 38, 56]
print(search(items, 23, 0, len(items) - 1))
print(search(items, 7, 0, len(items) - 1))
```

**예상 출력**

```text
5
None
```

</details>

## 참고 문헌

- Morin, P. (n.d.). *Open data structures (in pseudocode)* (Edition 0.1Gβ). Retrieved December 22, 2026, from https://opendatastructures.org/ods-python.pdf (archived: https://web.archive.org/web/20261103043236/https://opendatastructures.org/ods-python.pdf)
  - Supports: 연산 횟수 세기와 빅오 표기법(1.3.3절), 시간 복잡도(1.5절), 체이닝을 사용하는 해싱(5.1절), 병합 정렬이 O(n log n)이라는 점(Theorem 11.1)과 비교 정렬의 하한(Theorem 11.5).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: bisect — array bisection algorithm*. https://docs.python.org/3.14/library/bisect.html
  - Supports: 정렬된 리스트에서의 이진 탐색(문서 도입부).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: sys — system-specific parameters and functions*. https://docs.python.org/3.14/library/sys.html
  - Supports: 재귀 한도("sys.getrecursionlimit" 항목).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Command line and environment*. https://docs.python.org/3.14/using/cmdline.html
  - Supports: 문자열의 해시 값이 실행마다 무작위로 달라진다는 점(`-R` 옵션).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: Sorting techniques*. https://docs.python.org/3.14/howto/sorting.html
  - Supports: Python의 정렬이 안정 정렬이라는 점("Sort stability and complex sorts" 절).

## 관련 장

- [02-02 파이썬 자료 구조](02-python-data-structures.md)
- [02-05 NumPy 배열](05-numpy-arrays.md)
- [02-08 성능 기초](08-performance-basics.md)

[← 02-03 모듈과 실행 환경](03-modules-and-environments.md) · [02부](README.md) · [02-05 NumPy 배열 →](05-numpy-arrays.md)
