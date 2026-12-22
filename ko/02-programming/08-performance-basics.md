# 성능 기초

**한국어** · [English](../../en/02-programming/08-performance-basics.md)

[← 02-07 파일과 문자 인코딩](07-files-and-text-encoding.md) · [02부](README.md) · [03-01 표기법과 함수 →](../03-mathematics/01-notation-and-functions.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- `timeit`으로 작은 코드의 시간을 재고 두 방식을 공정하게 비교하기
- `cProfile`로 프로그램이 시간을 쓰는 함수 찾기
- 배열의 모양과 데이터 자료형으로 메모리를 어림하고, `tracemalloc`으로 최대 메모리 사용량 재기
- 반복문을 NumPy 배열 표현식으로 바꾸고 결과가 같은지 확인하기
- 프로그램의 한 부분이 빨라질 때 전체가 얼마나 빨라질 수 있는지 계산하기

## 선수 지식

- [02-05 NumPy 배열](05-numpy-arrays.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T1(표준 라이브러리와 NumPy 2.5.5) | Python 3.12–3.14, 중앙 처리 장치(central processing unit, CPU)만 사용, 남는 메모리 약 512 MB(1 MB는 1,048,576바이트) | 읽기와 연습 문제에 약 40분(추정). 프로그램은 몇 초면 끝남 | 가상 환경을 새로 만든다면 02-05장과 같은 NumPy 파일 |

## 시작하기 전에

Python 설치는 [00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)를 따릅니다. 그다음 `frilai-02-08` 폴더에 가상 환경을 만들고, [02-05의 시작하기 전에](05-numpy-arrays.md#시작하기-전에) 1–3단계대로 NumPy를 설치합니다. 그 단계는 버전을 고정하고 내려받은 파일을 해시로 확인합니다. 각 프로그램은 본문에 적힌 파일 이름으로 저장하고, 가상 환경을 활성화한 상태에서 `python <파일 이름>`으로 실행하십시오.

## 동기와 직관

답이 맞는 프로그램도 너무 느리거나, 컴퓨터에 있는 것보다 많은 메모리를 요구할 수 있습니다. 머신러닝은 큰 표에 같은 산술을 여러 번 반복하므로 작은 비용이 쌓입니다.

느릴 것 같은 줄을 짐작해서 고쳐 쓰고 싶어지기 쉽습니다. 짐작은 자주 빗나가며, 고쳐 쓴 코드는 읽기만 어려워지고 프로그램은 눈에 띄게 빨라지지 않을 수 있습니다. 그래서 이 장에서는 다음 순서를 따릅니다.

1. 프로그램을 올바르게 만들고, 올바름을 확인하는 테스트를 남깁니다([02-06](06-debugging-and-testing.md)).
2. 시간과 메모리가 어디에 쓰이는지 잽니다.
3. 비용이 가장 큰 부분을 바꿉니다.
4. 다시 재고, 결과가 달라지지 않았는지 확인합니다.

## 핵심 용어

- 프로파일링(profiling)
- 병목(bottleneck)
- 최대 메모리 사용량(peak memory)
- 제너레이터 표현식(generator expression)
- 시드(seed)

## 개념과 정의

### 실행 시간

[02-04](04-algorithms-and-complexity.md)의 빅오 표기법은 입력이 커질 때 일의 양이 어떻게 늘어나는지를 알려 줍니다. 내 컴퓨터에서 몇 초가 걸리는지는 알려 주지 않으므로 직접 재야 합니다. 또 다른 프로그램들이 컴퓨터를 함께 쓰기 때문에 시간은 실행할 때마다 달라집니다.

표준 모듈 `timeit`은 코드를 여러 번 실행하고 걸린 시간의 합을 알려 줍니다(Python Software Foundation, n.d.-a). `timeit.repeat`는 이 일을 몇 차례 반복해 합계의 리스트를 돌려줍니다. 보통은 가장 작은 합계가 가장 쓸모 있습니다. 더 큰 값은 대개 내 코드가 아니라 컴퓨터의 다른 활동 때문에 생깁니다(Python Software Foundation, n.d.-a).

### 프로파일링

> **정의 (Definition): 프로파일링과 병목**
> 프로파일링(profiling)은 프로그램의 각 부분이 몇 번, 얼마나 오래 실행되는지 재는 것입니다(Python Software Foundation, n.d.-b). 병목(bottleneck)은 전체에서 큰 몫을 차지해서, 빠르게 만들면 효과가 있는 부분입니다.

표준 모듈 `cProfile`은 모든 함수 호출을 기록합니다. 읽어야 할 열은 다음과 같습니다(Python Software Foundation, n.d.-b).

| 열 | 뜻 |
|---|---|
| `ncalls` | 함수가 호출된 횟수 |
| `tottime` | 함수 자체에서 보낸 시간. 그 함수가 호출한 함수의 시간은 제외 |
| `cumtime` | 함수에 들어가서 나올 때까지의 시간. 호출한 함수의 시간을 포함 |

무거운 일을 하는 코드를 찾을 때는 `tottime`을, 어느 호출을 거쳐 거기에 갔는지 볼 때는 `cumtime`을 봅니다. 프로파일러는 지켜보는 동안 프로그램을 느리게 만듭니다. 두 방식을 비교할 때는 프로파일러가 아니라 `timeit`을 쓰십시오(Python Software Foundation, n.d.-b).

### 메모리

> **정의 (Definition): 최대 메모리 사용량**
> 최대 메모리 사용량(peak memory)은 코드가 실행되는 동안 어느 한순간에 가장 많이 사용한 메모리의 양입니다.

끝났을 때 남은 양보다 최댓값이 더 중요합니다. 최댓값이 컴퓨터에 들어가지 않으면, 마지막 결과가 아주 작더라도 프로그램이 심하게 느려지거나 멈춥니다.

표준 모듈 `tracemalloc`은 Python이 할당하는(확보하는) 메모리 블록을 추적해 현재 크기와 최대 크기를 알려 줍니다(Python Software Foundation, n.d.-c). NumPy도 배열 데이터의 메모리를 `tracemalloc`에 알립니다(NumPy Developers, n.d.-a).

> **단순화 (Simplification):** `tracemalloc`은 프로세스의 모든 메모리를 재는 도구가 아닙니다. 인터프리터 자체의 코드와, 컴파일된 라이브러리가 알리지 않고 할당한 메모리는 세지 않습니다. 프로세스 전체는 운영 체제의 도구로 볼 수 있으며, 이 책에서는 다루지 않습니다.

## 수학적 기초

배열은 한 데이터 자료형의 항목을 저장하므로, 데이터의 크기는 항목 수에 항목당 바이트 수를 곱한 값입니다. 모양이 $(d_1, d_2, \ldots, d_k)$이고 항목당 $b$바이트라면 다음과 같습니다.

$$
M = d_1 \times d_2 \times \cdots \times d_k \times b
$$

말로 하면, 모든 길이를 곱한 다음 항목 하나의 크기를 곱합니다. `float64` 항목은 8바이트, `float32` 항목은 4바이트입니다.

이번에는 프로그램의 어떤 부분이 실행 시간의 비율 $p$를 차지하고, 그 부분을 $k$배 빠르게 만들었다고 하겠습니다. 전체 프로그램의 속도 향상비 $S$는 이전 시간을 새 시간으로 나눈 값입니다.

$$
S = \frac{1}{(1 - p) + \dfrac{p}{k}}
$$

말로 하면, 손대지 않은 부분 $1 - p$는 그대로이고 부분 $p$만 줄어듭니다. $k$가 아무리 커져도 $S$는 $1/(1-p)$보다 작습니다. 같은 계산을 일을 여러 프로세서 코어에 나누는 경우에 대해 쓴 것을 암달의 법칙(Amdahl's law)이라고 합니다([01-03](../01-computing/03-parallelism-and-accelerators.md); Matthews et al., 2020).

## 단계별 설명

어떤 프로그램이 10초 걸립니다. 프로파일링해 보니 함수 A가 8초, 함수 B가 2초를 씁니다. 둘 중 하나를 4배 빠르게 만들 수 있다면 어느 쪽을 골라야 하겠습니까?

| 바꾸는 곳 | $p$ | 새 시간(초) | 속도 향상비 |
|---|---|---|---|
| A | 0.8 | 2 + 2 = 4 | 10 / 4 = 2.5 |
| B | 0.2 | 8 + 0.5 = 8.5 | 10 / 8.5 ≈ 1.18 |

같은 노력을 A에 들이면 효과가 훨씬 큽니다. B가 시간을 전혀 쓰지 않게 되어도 프로그램은 여전히 8초가 걸립니다. 이 숫자는 계산을 위해 정한 것이며 측정값이 아닙니다.

## 기본 원리부터 구현하기

### 두 방식의 시간 재기

[02-04](04-algorithms-and-complexity.md)에서 리스트 탐색은 항목을 하나씩 살펴보지만, 집합은 평균적으로 키를 바로 찾는다고 배웠습니다. 직접 재 보겠습니다. `timeit`은 실행할 코드를 인자 없는 함수로 받습니다. `lambda:`는 표현식 하나로 그런 함수를 만듭니다. 아래 내용을 `timing.py`로 저장합니다.

```python
import timeit

items = list(range(100_000))
as_set = set(items)

# 마지막 항목을 200번 찾는 시간의 합계를 5개 구합니다
list_times = timeit.repeat(lambda: 99_999 in items, repeat=5, number=200)
set_times = timeit.repeat(lambda: 99_999 in as_set, repeat=5, number=200)

print(len(list_times), len(set_times))
print(min(list_times) > min(set_times))
```

**예상 출력**

```text
5 5
True
```

시간은 컴퓨터마다 다르므로 이 프로그램은 시간이 아니라 비교 결과를 출력합니다. 시간을 직접 보려면 다음 프로그램을 `show_times.py`로 저장해 실행하십시오.

<!-- ci: skip: prints measured times, which differ between computers and between runs -->
```python
import timeit

items = list(range(100_000))
as_set = set(items)

for name, container in [("list", items), ("set", as_set)]:
    times = timeit.repeat(lambda: 99_999 in container, repeat=5, number=200)
    per_call = min(times) / 200  # 한 번 찾는 데 걸린 초
    print(name, f"{per_call * 1_000_000:.3f} microseconds")
```

`list`와 `set`에 대해 한 줄씩 두 줄이 출력되며, 각 줄에는 한 번 찾는 데 걸린 마이크로초(100만분의 1초) 값이 나옵니다. 리스트 쪽 값이 훨씬 클 것입니다.

공정하게 비교하려면 다음을 지킵니다.

- 같은 입력으로 같은 일을 재고, 두 방식의 결과가 같은지 확인합니다.
- `items`를 만드는 것 같은 준비 작업은 재는 코드 밖에 둡니다.
- 실제로 쓸 크기의 입력으로 잽니다. 항목 100,000개에서 빠른 방법이 3개에서도 빠르다는 보장은 없습니다.
- `timeit`은 시간을 재는 동안 Python의 자동 메모리 정리(garbage collection)를 끈다는 점을 기억합니다(Python Software Foundation, n.d.-a).

### 병목 찾기

다음 프로그램은 리스트에 있는 서로 다른 값의 개수를 셉니다. 더 읽기 전에, 어느 함수가 시간을 가장 많이 쓸지 짐작해 보십시오. `profile_demo.py`로 저장합니다.

```python
import cProfile
import pstats


def build_values(n):
    values = []
    for i in range(n):
        values.append(i % 5000)  # 0부터 4999까지가 되풀이됩니다
    return values


def is_new(value, seen):
    return value not in seen  # seen은 리스트입니다


def count_unique(values):
    seen = []
    for value in values:
        if is_new(value, seen):
            seen.append(value)
    return len(seen)


def main():
    values = build_values(20_000)
    print(count_unique(values))


profiler = cProfile.Profile()
profiler.runcall(main)  # main()을 실행하면서 기록합니다

profile = pstats.Stats(profiler).get_stats_profile()
functions = profile.func_profiles  # 함수 이름마다 항목 하나
for name in ["main", "build_values", "count_unique", "is_new"]:
    print(name, functions[name].ncalls)
print(max(functions, key=lambda name: functions[name].tottime))
```

**예상 출력**

```text
5000
main 1
build_values 1
count_unique 1
is_new 20000
is_new
```

마지막 줄은 `tottime`이 가장 큰 함수입니다. `max`의 `key=lambda name: ...`는 이름마다 비교할 값을 정하므로, `max`는 `tottime`이 가장 큰 이름을 돌려줍니다. 한 줄짜리 짧은 함수입니다. 리스트에 대한 `not in`은 항목을 차례로 비교하는데, 그 일을 20,000번 하기 때문입니다.

전체 표를 보려면 `profile_demo.py` 끝에 다음 줄을 추가해 다시 실행하십시오. 함수를 `tottime` 순으로 정렬해 앞의 다섯 개를 출력합니다.

```text
pstats.Stats(profiler).sort_stats("tottime").print_stats(5)
```

프로그램의 출력 아래에 호출 횟수와 총 시간을 알리는 줄이 나오고, 함수마다 `ncalls`, `tottime`, `percall`, `cumtime`, `percall`과 파일 속 위치가 한 줄씩 나옵니다. 각 `percall`은 왼쪽의 시간을 호출 횟수로 나눈 값입니다.

스스로 프로파일러를 켜지 않는 스크립트(예: `timing.py`)는 터미널에서 `python -m cProfile -s tottime timing.py`로 프로파일링할 수도 있습니다(Python Software Foundation, n.d.-b).

### 고치고 확인하기

병목은 리스트 탐색이므로 집합을 씁니다. 그런 다음 답이 같은지, 시간이 줄었는지 둘 다 확인합니다. `unique_fixed.py`로 저장합니다.

```python
import timeit


def count_with_list(values):
    seen = []
    for value in values:
        if value not in seen:
            seen.append(value)
    return len(seen)


def count_with_set(values):
    seen = set()
    for value in values:
        seen.add(value)  # 집합은 값마다 하나만 남깁니다
    return len(seen)


values = [i % 5000 for i in range(20_000)]
print(count_with_list(values), count_with_set(values))

list_time = min(timeit.repeat(lambda: count_with_list(values), repeat=3, number=1))
set_time = min(timeit.repeat(lambda: count_with_set(values), repeat=3, number=1))
print(list_time > set_time)
```

**예상 출력**

```text
5000 5000
True
```

### 최대 메모리 재기

`sum([i * i for i in ...])`는 먼저 리스트 전체를 만든 다음 더합니다. 대괄호를 뺀 `sum(i * i for i in ...)`는 **제너레이터 표현식**(generator expression)으로, 값을 하나씩 `sum`에 건네고 리스트를 남기지 않습니다. `peak.py`로 저장합니다.

```python
import tracemalloc


def peak_bytes(function):
    tracemalloc.start()  # 추적 시작
    function()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def with_list():
    return sum([i * i for i in range(100_000)])


def with_generator():
    return sum(i * i for i in range(100_000))


print(with_list() == with_generator())
print(peak_bytes(with_list) > 10 * peak_bytes(with_generator))
```

**예상 출력**

```text
True
True
```

정확한 바이트 수는 Python 버전에 따라 다르므로 비교 결과를 출력합니다. 내 컴퓨터의 값을 보려면 끝에 `print(peak_bytes(with_list), peak_bytes(with_generator))`를 추가하십시오.

### 배열의 메모리

배열의 `nbytes`는 항목들이 차지하는 바이트 수입니다(NumPy Developers, n.d.-b). `array_memory.py`로 저장합니다.

```python
import numpy as np

x = np.zeros((1000, 1000))  # float64
for array in [x, x.astype(np.float32)]:
    print(array.dtype, array.shape, array.nbytes, round(array.nbytes / 1_048_576, 2))

view = x[::2]  # 한 줄 걸러 한 행. x의 데이터를 함께 씁니다
copy = x[::2].copy()  # 같은 행을 새 메모리에 복사
print(view.shape, view.nbytes, np.shares_memory(x, view))
print(copy.shape, copy.nbytes, np.shares_memory(x, copy))
```

**예상 출력**

```text
float64 (1000, 1000) 8000000 7.63
float32 (1000, 1000) 4000000 3.81
(500, 1000) 4000000 True
(500, 1000) 4000000 False
```

뷰는 추가 메모리를 거의 쓰지 않는데도 `nbytes`가 4,000,000입니다. `nbytes`는 배열이 보여 주는 항목을 세며, 뷰가 보여 주는 항목은 다른 배열의 것이기 때문입니다(NumPy Developers, n.d.-c).

`float32`는 메모리를 절반으로 줄이지만 더 적은 자릿수를 저장합니다. 무조건 고르지 말고 그 정밀도로 충분할 때 고르십시오.

### 임시 배열

배열 계산의 각 단계는 새 배열을 만들 수 있습니다. `*=`, `+=` 같은 연산자는 결과를 기존 배열에 덮어씁니다. `temporaries.py`로 저장합니다.

```python
import tracemalloc

import numpy as np


def extra_peak(function, array):
    tracemalloc.start()  # 이미 있는 메모리는 세지 않습니다
    function(array)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def new_arrays(x):
    doubled = x * 2  # 두 번째 배열
    result = doubled + 1  # 세 번째 배열
    return result


def in_place(x):
    x *= 2  # x를 덮어씁니다
    x += 1
    return x


x = np.ones(1_000_000)
print(x.nbytes)
print(extra_peak(new_arrays, x) >= 2 * x.nbytes)
print(extra_peak(in_place, x) < x.nbytes)
print(x[:3])
```

**예상 출력**

```text
8000000
True
True
[3. 3. 3.]
```

마지막 줄이 그 대가를 보여 줍니다. `in_place`는 호출한 쪽의 배열을 바꿨습니다. 이전 값이 더는 필요 없을 때만 쓰십시오.

## 실전 구현

### 반복문과 벡터화

행렬 곱셈은 머신러닝에서 흔한 무거운 작업입니다. 결과에는 `a`의 행 하나와 `b`의 열 하나를 짝지을 때마다 항목이 하나씩 있습니다. 그 행과 열의 수를 차례로 짝지어 곱한 다음 곱을 모두 더합니다. 따라서 `a`의 열 수와 `b`의 행 수가 같아야 합니다. 그 뜻은 03-02장에서 설명하며, 여기서는 시간을 재 볼 작업으로만 씁니다. NumPy에서는 `a @ b`라고 씁니다(NumPy Developers, n.d.-d).

입력은 난수입니다. `default_rng(0)`은 난수 생성기를 만들며, 0은 시작값인 **시드**(seed)입니다. 같은 NumPy 버전에서 같은 시드를 주면 같은 수가 다시 나옵니다. NumPy는 버전이 달라져도 같은 수가 나온다고 약속하지 않으므로(NumPy Developers, n.d.-e) 프로그램은 난수 자체를 출력하지 않습니다. `matmul.py`로 저장합니다.

```python
import timeit

import numpy as np


def matmul_loops(a, b):
    rows, inner, columns = len(a), len(b), len(b[0])
    result = [[0.0] * columns for _ in range(rows)]
    multiplications = 0
    for i in range(rows):
        for j in range(columns):
            total = 0.0
            for k in range(inner):
                total += a[i][k] * b[k][j]
                multiplications += 1
            result[i][j] = total
    return result, multiplications


rng = np.random.default_rng(0)
a = rng.random((60, 80))
b = rng.random((80, 50))
a_list, b_list = a.tolist(), b.tolist()  # 보통의 Python 리스트

by_loops, multiplications = matmul_loops(a_list, b_list)
by_numpy = a @ b
print(multiplications)
print(by_numpy.shape)
print("same result:", np.allclose(by_loops, by_numpy))  # 아주 작은 반올림 오차 안에서 같은지

loop_time = min(timeit.repeat(lambda: matmul_loops(a_list, b_list), repeat=3, number=3))
numpy_time = min(timeit.repeat(lambda: a @ b, repeat=3, number=3))
print("loops slower:", loop_time > numpy_time)

single = a.astype(np.float32) @ b.astype(np.float32)
print(single.dtype, single.nbytes, by_numpy.nbytes)
print("nearly equal:", np.allclose(single, by_numpy, rtol=1e-5))
print("exactly equal:", np.array_equal(single, by_numpy))  # 완전히 같은지
```

**예상 출력**

```text
240000
(60, 50)
same result: True
loops slower: True
float32 12000 24000
nearly equal: True
exactly equal: False
```

두 방식 모두 원리상 60 × 50 × 80 = 240,000번의 곱셈을 합니다. `a @ b`가 빠른 까닭은 반복이 컴파일된 코드 안에서 일어나고(Harris et al., 2020), NumPy가 행렬 곱에 가능하면 최적화된 선형 대수 라이브러리를 쓰기 때문입니다(NumPy Developers, n.d.-d). 몇 배 빠른지는 컴퓨터와 크기에 따라 다르므로, 끝에 `print(f"{loop_time / numpy_time:.1f}x")`를 추가해 직접 재 보십시오.

마지막 세 줄은 `float32`와 `float64`를 비교합니다. 바이트는 절반이고 값은 거의 같지만 완전히 같지는 않습니다. 부동소수점 결과는 `==`가 아니라 `np.allclose`로 비교하십시오.

### 속도의 대가로 메모리를 쓰기

브로드캐스팅은 반복문을 없애지만, 계산 중간의 배열이 입력이나 출력보다 훨씬 클 수 있습니다(NumPy Developers, n.d.-f). 다음 프로그램은 공간의 점 2,000개 각각에 대해 가장 가까운 다른 점의 인덱스를 찾습니다. 첫 번째 함수는 모든 쌍을 한꺼번에 비교합니다. 두 번째 함수는 한 번에 점 200개씩 처리합니다. 계산은 여전히 배열 산술이고, 바깥에 짧은 Python 반복문이 있습니다. `np.inf`는 다른 어떤 수보다 큰 무한대이고, `argmin(axis=1)`은 행마다 가장 작은 값의 인덱스를 구합니다. `nearest.py`로 저장합니다.

```python
import tracemalloc

import numpy as np


def nearest_all_at_once(points):
    n = len(points)
    difference = points.reshape(n, 1, 3) - points.reshape(1, n, 3)  # (n, n, 3)
    squared = (difference ** 2).sum(axis=2)  # (n, n)
    np.fill_diagonal(squared, np.inf)  # 자기 자신은 제외
    return squared.argmin(axis=1)


def nearest_in_chunks(points, size):
    n = len(points)
    nearest = np.zeros(n, dtype=np.int64)
    for start in range(0, n, size):
        chunk = points[start:start + size]
        difference = chunk.reshape(len(chunk), 1, 3) - points.reshape(1, n, 3)
        squared = (difference ** 2).sum(axis=2)  # (size, n)
        for row in range(len(chunk)):
            squared[row, start + row] = np.inf
        nearest[start:start + size] = squared.argmin(axis=1)
    return nearest


def measure(function, *arguments):
    tracemalloc.start()
    result = function(*arguments)
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak


points = np.random.default_rng(0).random((2000, 3))
full, full_peak = measure(nearest_all_at_once, points)
chunked, chunked_peak = measure(nearest_in_chunks, points, 200)

print(2000 * 2000 * 3 * 8, 200 * 2000 * 3 * 8)  # difference의 바이트 수
print(np.array_equal(full, chunked))
print(full_peak > 5 * chunked_peak)
```

**예상 출력**

```text
96000000 9600000
True
True
```

결과는 완전히 같습니다. `difference` 배열은 약 91.55 MB에서 9.16 MB로 줄어듭니다. 여기서 `*arguments`는 받은 인자를 개수에 상관없이 `function`에 넘깁니다. 이렇게 데이터를 나누어 처리하는 방법은, 한 번에 메모리에 담을 수 없는 데이터셋으로 학습할 때도 씁니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 오래 고쳤는데 거의 빨라지지 않음 | 고친 부분이 병목이 아니었음 | 먼저 프로파일링 |
| 실행할 때마다 시간이 다름 | 컴퓨터의 다른 활동 | 여러 번 재고 가장 작은 합계 사용 |
| 재는 코드에 준비 작업이나 `print`가 들어 있음 | 다른 것을 재게 됨 | 작업만 재기 |
| 빠른 방식의 답이 다름 | 고쳐 쓰면서 동작이 바뀜 | 작은 입력에서 느린 방식과 비교 |
| `MemoryError`가 나거나 컴퓨터가 매우 느려짐 | 임시 배열이 너무 큼 | 먼저 바이트 수를 계산하고 나누어 처리 |
| 배열이 뜻밖에 바뀜 | 제자리 연산자나 뷰 | 이전 값이 필요하면 복사 |

## 요약

- 올바르게 만들고, 재고, 병목을 바꾸고, 다시 잽니다.
- 두 방식은 `timeit.repeat`로 비교합니다. 같은 일을 재고 가장 작은 합계를 씁니다.
- `cProfile`은 시간이 어디에 쓰이는지 보여 줍니다. `tottime`은 함수 자체, `cumtime`은 호출까지 포함한 시간입니다.
- 프로그램의 비율 $p$를 $k$배 빠르게 하면 전체는 $1/((1-p)+p/k)$배 빨라집니다.
- 배열 데이터의 크기는 (항목 수) × (항목당 바이트)이며, 임시 배열은 최댓값을 높입니다.
- 벡터화는 Python 반복문을 줄이지만 메모리를 더 쓸 수 있습니다. 나누어 처리하는 것이 절충안입니다.

## 연습 문제

1. ★ 모양이 (10000, 784)인 배열은 `float32`일 때 몇 바이트이고 몇 MB입니까? `float64`일 때는 얼마입니까?
2. ★★ 어떤 프로그램이 읽기에 2초, 준비에 6초, 계산에 2초를 씁니다. 준비가 3배 빨라지면 전체의 속도 향상비는 얼마입니까? 읽기만 빨라질 때의 한계는 얼마입니까?
3. ★★ 다음 함수를 NumPy를 써서 반복문 없이 다시 작성하고, `a = np.array([1.0, 2.0, 3.0])`, `b = np.array([1.0, 0.0, 5.0])`에서 두 함수의 값이 같은지 확인하십시오.

   ```text
   def mean_squared_error(a, b):
       total = 0.0
       for i in range(len(a)):
           total += (a[i] - b[i]) ** 2
       return total / len(a)
   ```

4. ★★ 어떤 사람이 NumPy의 합이 얼마나 빠른지 보이려고 `sum(np.arange(1_000_000).tolist())`와 `np.arange(1_000_000).sum()`의 시간을 비교합니다. 무엇이 공정하지 않으며, 어떻게 고치겠습니까?
5. ★★★ `float64` 좌표 3개를 가진 점이 100,000개라면 `nearest_all_at_once`의 `difference`는 얼마나 큽니까? 점 200개짜리 묶음 하나에서는 얼마입니까? `difference`를 100 MB 이내로 유지하는 가장 큰 묶음 크기는 얼마입니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

항목은 10,000 × 784 = 7,840,000개입니다. `float32`이면 31,360,000바이트로 약 29.91 MB이고, `float64`이면 62,720,000바이트로 약 59.81 MB입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

새 시간은 2 + 6/3 + 2 = 6초이므로 속도 향상비는 10/6, 약 1.67입니다. 읽기의 비율은 0.2이므로, 읽는 시간이 아예 없어져도 속도 향상비는 10/8 = 1.25에 그칩니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
import numpy as np


def mean_squared_error(a, b):
    total = 0.0
    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2
    return total / len(a)


def mean_squared_error_numpy(a, b):
    return ((a - b) ** 2).mean()


a = np.array([1.0, 2.0, 3.0])
b = np.array([1.0, 0.0, 5.0])
print(np.isclose(mean_squared_error(a, b), mean_squared_error_numpy(a, b)))
print(round(float(mean_squared_error_numpy(a, b)), 4))
```

**예상 출력**

```text
True
2.6667
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

첫 번째 방식은 더하기와 상관없는 배열 만들기와 리스트 변환 시간까지 잽니다. 두 입력을 재기 전에 준비하고, 합이 같은지 확인합니다.

```python
import timeit

import numpy as np

array = np.arange(1_000_000)
numbers = array.tolist()

print(sum(numbers) == array.sum())
list_time = min(timeit.repeat(lambda: sum(numbers), repeat=3, number=5))
numpy_time = min(timeit.repeat(lambda: array.sum(), repeat=3, number=5))
```

**예상 출력**

```text
True
```

NumPy가 여러분의 컴퓨터에서 몇 배 빠른지 보려면 `list_time / numpy_time`을 출력하십시오.

</details>

<details markdown="1">
<summary>풀이 5</summary>

한꺼번에 하면 `difference`에는 8바이트 항목이 100,000 × 100,000 × 3개 있으므로 240,000,000,000바이트, 약 228,882 MB입니다. 보통의 컴퓨터에 있는 메모리보다 훨씬 큽니다. 점 200개짜리 묶음 하나는 200 × 100,000 × 3 × 8 = 480,000,000바이트, 약 457.76 MB입니다. 묶음의 점 하나에 100,000 × 3 × 8 = 2,400,000바이트가 들고 100 MB는 104,857,600바이트이므로, 가장 큰 묶음은 점 43개입니다(104,857,600 / 2,400,000 ≈ 43.69를 내림). `difference ** 2`와 `squared`도 메모리를 쓰므로 함수 전체의 최댓값은 `difference`만의 크기보다 큽니다.

</details>

## 참고 문헌

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, *585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://www.nature.com/articles/s41586-020-2649-2
  - Supports: 벡터화와 NumPy 내부에서의 반복("NumPy arrays" 절과 Fig. 1d).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/C14-SharedMemory/performance_basics.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260609015619/https://diveintosystems.org/book/C14-SharedMemory/performance_basics.html)
  - Supports: 속도 향상비와 암달의 법칙(Sec. 14.4.1).
- NumPy Developers. (n.d.-a). *NumPy 2.5 manual: Memory management in NumPy*. https://numpy.org/doc/2.5/reference/c-api/data_memory.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261025020808/https://numpy.org/doc/2.5/reference/c-api/data_memory.html)
  - Supports: NumPy의 데이터 할당이 `tracemalloc`에 추적된다는 점("Example of memory tracing with np.lib.tracemalloc_domain" 절).
- NumPy Developers. (n.d.-b). *NumPy 2.5 manual: numpy.ndarray.nbytes*. https://numpy.org/doc/2.5/reference/generated/numpy.ndarray.nbytes.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261025020807/https://numpy.org/doc/2.5/reference/generated/numpy.ndarray.nbytes.html)
  - Supports: `nbytes`의 뜻.
- NumPy Developers. (n.d.-c). *NumPy 2.5 manual: Copies and views*. https://numpy.org/doc/2.5/user/basics.copies.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201302/https://numpy.org/doc/2.5/user/basics.copies.html)
  - Supports: 뷰가 다른 배열의 데이터 버퍼를 함께 쓴다는 점("View"와 "Indexing operations" 절).
- NumPy Developers. (n.d.-d). *NumPy 2.5 manual: numpy.matmul*. https://numpy.org/doc/2.5/reference/generated/numpy.matmul.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201526/https://numpy.org/doc/2.5/reference/generated/numpy.matmul.html)
  - Supports: `@`가 행렬 곱이며 가능하면 최적화된 BLAS(Basic Linear Algebra Subprograms) 라이브러리를 쓴다는 점("Notes" 절).
- NumPy Developers. (n.d.-e). *NumPy 2.5 manual: Random Generator*. https://numpy.org/doc/2.5/reference/random/generator.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201617/https://numpy.org/doc/2.5/reference/random/generator.html)
  - Supports: `default_rng`와 시드, 버전 간 호환을 보장하지 않는다는 점("No Compatibility Guarantee" 절).
- NumPy Developers. (n.d.-f). *NumPy 2.5 manual: Broadcasting*. https://numpy.org/doc/2.5/user/basics.broadcasting.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261114201302/https://numpy.org/doc/2.5/user/basics.broadcasting.html)
  - Supports: 브로드캐스팅이 많은 메모리를 쓸 수 있으며, 그럴 때는 Python의 바깥 반복문이 나을 수 있다는 점(마지막 절).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: timeit — Measure execution time of small code snippets*. https://docs.python.org/3.14/library/timeit.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261022202040/https://docs.python.org/3.14/library/timeit.html)
  - Supports: `timeit`과 `repeat`, 최솟값을 쓰는 이유(`Timer.repeat`의 Note), 재는 동안 가비지 컬렉션이 꺼진다는 점(`Timer.timeit`의 Note).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: The Python profilers*. https://docs.python.org/3.14/library/profile.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261122214626/https://docs.python.org/3.14/library/profile.html)
  - Supports: 프로파일의 뜻, 열의 의미, 프로파일러가 벤치마크용이 아니라는 점("Introduction to the profilers"와 "Instant User's Manual" 절).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: tracemalloc — Trace memory allocations*. https://docs.python.org/3.14/library/tracemalloc.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261030024557/https://docs.python.org/3.14/library/tracemalloc.html)
  - Supports: Python의 메모리 블록 추적, `get_traced_memory`가 현재 크기와 최대 크기를 돌려준다는 점.

## 관련 장

- [02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md)
- [02-05 NumPy 배열](05-numpy-arrays.md)
- [02-06 디버깅과 테스트](06-debugging-and-testing.md)
- [01-03 병렬 처리와 가속기](../01-computing/03-parallelism-and-accelerators.md)
- [03-02 벡터와 행렬](../03-mathematics/02-vectors-and-matrices.md)

[← 02-07 파일과 문자 인코딩](07-files-and-text-encoding.md) · [02부](README.md) · [03-01 표기법과 함수 →](../03-mathematics/01-notation-and-functions.md)
