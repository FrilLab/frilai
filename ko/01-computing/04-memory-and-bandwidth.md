# 메모리와 대역폭

**한국어** · [English](../../en/01-computing/04-memory-and-bandwidth.md)

[← 01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md) · [01부](README.md) · [01-05 명령줄과 파일 시스템 →](05-command-line-and-filesystems.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 지연 시간과 대역폭을 구별하고 전송에 걸리는 시간 추정하기
- 간단한 계산의 연산 강도 구하기
- 하드웨어 수치 두 개로 계산이 메모리에 막히는지 산술 연산에 막히는지 판단하기
- 언어 모델의 텍스트 생성이 흔히 메모리에 제한되는 까닭 설명하기
- 프로그램이 데이터를 방문하는 순서가 중요한 까닭 설명하기

## 선수 지식

- [01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md)
- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)(Python 스크립트 실행, 반복문, 함수)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분, 각 프로그램은 1초 안에 실행됨 | Python만. 패키지와 데이터는 없음 |

Python 3.10 이상을 사용합니다. 설치가 필요하면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따르십시오. 이 절차는 Python 3.14.11을 설치하며 체크섬 확인 단계가 있습니다. 각 프로그램은 00-02처럼 파일로 저장한 뒤 `python3 파일.py`(Windows에서는 `py 파일.py`)로 실행합니다.

## 동기와 직관

아주 손이 빠른 요리사에게 재료가 좁은 문으로 들어온다고 해 보겠습니다. 재료 하나에 손이 많이 가면 요리사는 바쁘고 문의 너비는 별로 중요하지 않습니다. 재료마다 칼질 한 번이면 끝난다면 요리사는 대부분의 시간을 문 앞에서 기다립니다. 더 빠른 요리사를 데려와도 소용없고, 더 넓은 문이 필요합니다.

프로세서가 요리사이고 [메인 메모리](01-how-computers-work.md)로 이어지는 통로가 문입니다. AI의 작업 상당수는 아주 많은 값을 읽고 값마다 산술 연산은 조금만 합니다. 이럴 때 걸리는 시간은 프로세서의 계산 속도가 아니라 데이터가 도착하는 속도가 정합니다(Gholami et al., 2024).

이 장에서는 곱셈과 나눗셈만으로 어느 쪽인지 판단하는 방법을 배웁니다.

## 핵심 용어

- 지연 시간(latency)
- 대역폭(bandwidth)
- 부동소수점 연산(floating-point operation, FLOP)
- 연산 강도(arithmetic intensity)
- 메모리 바운드(memory-bound)
- 연산 바운드(compute-bound)
- 루프라인 모델(roofline model)

## 개념과 정의

### 지연 시간과 대역폭

> **정의 (Definition): 지연 시간**
> 데이터를 요청한 때부터 첫 데이터가 도착할 때까지의 시간입니다.

> **정의 (Definition): 대역폭**
> 단위 시간에 옮길 수 있는 데이터의 양입니다.

수도관을 생각해 보십시오. 지연 시간은 수도꼭지를 열고 물이 나오기까지 기다리는 시간이고, 대역폭은 물이 흐르기 시작한 뒤 1초에 나오는 양입니다.

이 장에서 전송 속도는 "초당 500억 바이트"처럼 초당 바이트 수를 그대로 씁니다. MB로 쓴 크기는 1 MB = 1,048,576바이트입니다.

### 산술 연산 세기

> **정의 (Definition): 부동소수점 연산(FLOP)**
> [부동소수점 수](02-number-representation.md)의 덧셈 한 번이나 곱셈 한 번 같은 산술 연산 하나입니다.

연산의 개수는 FLOP으로 씁니다. 속도는 초당 부동소수점 연산 수인 FLOP/s로 씁니다. 1 GFLOP은 10억 FLOP입니다.

### 연산 강도

> **정의 (Definition): 연산 강도**
> 어떤 계산의 연산 강도는 메인 메모리와 프로세서 사이에서 옮기는 데이터 1바이트당 수행하는 부동소수점 연산의 수입니다.

Williams et al.(2009)은 메인 메모리 통신량을 기준으로 잰 이 값을 *operational intensity*라고 부릅니다. 많은 저자는 연산 강도(arithmetic intensity)라는 이름을 씁니다(Kim et al., 2023).

> **정의 (Definition): 메모리 바운드와 연산 바운드**
> 어떤 기계에서 메모리 대역폭이 계산 속도를 제한하면 그 계산은 메모리 바운드이고, 산술 연산 속도가 제한하면 연산 바운드입니다.

같은 계산이 어떤 기계에서는 메모리 바운드이고 다른 기계에서는 연산 바운드일 수 있습니다.

### 루프라인 모델

> **정의 (Definition): 루프라인 모델**
> 계산이 낼 수 있는 속도는 프로세서의 최대 연산 속도와, 메모리 대역폭에 그 계산의 연산 강도를 곱한 값 중 작은 쪽을 넘지 못한다는 모델입니다(Williams et al., 2009).

```mermaid
flowchart LR
  MEM["메인 메모리"] -- "대역폭 B (초당 바이트)" --> PROC["프로세서: 최대 P (초당 FLOP)"]
  PROC --> OUT["속도: P와 I × B 중 작은 값"]
```

**그림 설명:** 데이터는 메인 메모리에서 프로세서로 대역폭 B를 넘지 않는 속도로 흐릅니다. 프로세서는 최대 속도 P를 넘지 않게 계산합니다. 계산 속도는 P와, 연산 강도 I에 B를 곱한 값 중 작은 쪽을 넘지 못합니다.

> **단순화 (Simplification):** 이 모델은 예측값이 아니라 상한입니다. 지연 시간, 작업을 시작하는 시간, 이미 캐시에 있는 데이터를 무시합니다. 실제 프로그램은 대개 이 상한보다 느립니다.

## 수학적 기초

### 전송 한 번의 시간

지연 시간이 $L$, 대역폭이 $B$ 일 때 $S$ 바이트를 옮기는 시간의 간단한 추정은 다음과 같습니다.

$$
T_{\text{transfer}} \approx L + \frac{S}{B}
$$

말로 풀면, 첫 바이트를 한 번 기다리고 나머지는 대역폭의 속도로 도착합니다.

### 루프라인

부동소수점 연산의 수를 $F$, 옮기는 바이트 수를 $D$ 라고 합니다. 연산 강도는 다음과 같습니다.

$$
I = \frac{F}{D}
$$

말로 풀면, 바이트당 연산 수입니다.

최대 FLOP/s를 $P$ 라고 합니다. 계산에는 적어도 $F / P$ 초, 데이터 이동에는 적어도 $D / B$ 초가 걸립니다. 두 일을 동시에 할 수 있다면 전체 시간은 둘 중 큰 값 이상입니다.

$$
T \ge \max \left( \frac{F}{P}, \frac{D}{B} \right)
$$

말로 풀면, 두 일 중 느린 쪽이 속도를 정합니다. 이를 속도 $F / T$ 로 바꾸면 루프라인이 됩니다.

$$
\text{attainable speed} \le \min (P, I \times B)
$$

말로 풀면, 프로세서가 계산할 수 있는 속도보다, 그리고 메모리가 데이터를 대 주는 속도보다 빨리 계산할 수 없습니다.

$I = P / B$ 일 때 두 상한이 같아집니다. 이 값을 **꺾임점**(ridge point)이라고 합니다. 이보다 낮으면 메모리 바운드, 높으면 연산 바운드입니다(Williams et al., 2009).

## 단계별 설명

### 지연 시간인가, 대역폭인가

지연 시간 100 ns, 대역폭 초당 500억 바이트라는 예시 수치를 쓰겠습니다. 특정 컴퓨터를 측정한 값이 아닙니다.

| 크기 | 지연 시간 몫 | 대역폭 몫 | 합계 |
|---|---|---|---|
| 64바이트 | 100 ns | 1.28 ns | 약 101 ns |
| 64 MB | 100 ns | 약 1.34 ms | 약 1.34 ms |

작은 전송은 거의 전부가 지연 시간이고, 큰 전송은 거의 전부가 대역폭에 달려 있습니다. (1 ms는 1,000,000 ns입니다.)

### 벡터 덧셈의 연산 강도

$\mathbf{c} = \mathbf{a} + \mathbf{b}$ 를 계산합니다. 각 벡터에는 4바이트 수가 $n$ 개 있습니다.

원소마다 프로세서는 덧셈 1번을 합니다. $\mathbf{a}$ 에서 4바이트, $\mathbf{b}$ 에서 4바이트를 읽고 $\mathbf{c}$ 에 4바이트를 씁니다. 따라서 $I = 1 / 12$, 바이트당 약 0.083 FLOP입니다.

예시 수치 $P$ = 1,000 GFLOP/s, $B$ = 초당 500억 바이트를 쓰면 꺾임점은 바이트당 20 FLOP입니다. 덧셈은 이보다 훨씬 낮아 최대 $0.083 \times 50 \approx 4.2$ GFLOP/s이며, 최대 속도의 1%에도 미치지 못합니다. 연산 장치를 더 늘려도 달라지지 않습니다.

### 네 가지 계산 비교

$n = 1000$ 이고 모든 수는 4바이트입니다.

| 계산 | FLOP | 옮기는 바이트 | 연산 강도(바이트당 FLOP) |
|---|---|---|---|
| 벡터 덧셈 | $n$ | $12 n$ | 약 0.083 |
| 내적 | $2 n$ | $8 n$ | 0.25 |
| 행렬 × 벡터 | $2 n^2$ | $4 n^2 + 8 n$ | 약 0.5 |
| 행렬 × 행렬 | $2 n^3$ | $12 n^2$ | 약 167 |

내적(dot product)은 두 벡터를 원소끼리 곱한 뒤 모두 더하는 계산입니다. $n \times n$ 행렬 두 개의 곱은 수 하나를 약 $n$ 번 다시 쓰므로 바이트당 많은 일을 할 수 있습니다.

> **가정 (Assumption):** 입력은 메모리에서 한 번만 읽고 결과는 한 번만 씁니다. 행렬 곱에서는 캐시에 머무는 블록 단위로 일하는 프로그램이어야 합니다. 메모리에서 데이터를 거듭 읽는 단순한 프로그램은 연산 강도가 훨씬 낮습니다.

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `import`, `OrderedDict`, `f-string` 등을 지금 익힐 필요는 없습니다.

### 루프라인을 프로그램으로

이 프로그램은 위의 네 계산에 모델을 적용합니다. `roofline.py`로 저장합니다.

```python
def attainable(flops, bytes_moved, peak_flops, bandwidth):
    intensity = flops / bytes_moved  # 바이트당 FLOP
    return intensity, min(peak_flops, intensity * bandwidth)


peak_flops = 1e12  # 예시 값: 초당 1조 FLOP
bandwidth = 50e9   # 예시 값: 초당 500억 바이트
n = 1000

kernels = [
    ("vector add", n, 12 * n),
    ("dot product", 2 * n, 8 * n),
    ("matrix-vector", 2 * n * n, 4 * n * n + 8 * n),
    ("matrix-matrix", 2 * n**3, 12 * n * n),
]

print("ridge point", peak_flops / bandwidth, "FLOP/byte")
for name, flops, bytes_moved in kernels:
    intensity, speed = attainable(flops, bytes_moved, peak_flops, bandwidth)
    limit = "compute" if speed == peak_flops else "memory"
    print(f"{name:14} {intensity:8.3f} FLOP/byte {speed / 1e9:7.1f} GFLOP/s {limit}")
```

**예상 출력**

```text
ridge point 20.0 FLOP/byte
vector add        0.083 FLOP/byte     4.2 GFLOP/s memory
dot product       0.250 FLOP/byte    12.5 GFLOP/s memory
matrix-vector     0.499 FLOP/byte    25.0 GFLOP/s memory
matrix-matrix   166.667 FLOP/byte  1000.0 GFLOP/s compute
```

`f"{name:14}"`의 14는 출력하는 칸의 너비이며, 열을 맞추기 위한 것입니다.

### 텍스트 생성이 흔히 메모리 바운드인 까닭

언어 모델은 텍스트를 한 번에 **토큰**(token) 하나씩 만듭니다. 토큰은 단어나 단어의 일부 같은 작은 텍스트 조각입니다. 토큰 하나를 만들 때 모델은 행렬 × 벡터 계산에서 모든 가중치를 한 번씩 씁니다. 읽은 가중치 하나마다 대략 곱셈 한 번과 덧셈 한 번을 합니다(Kim et al., 2023). 따라서 연산 강도가 낮습니다.

> **단순화 (Simplification):** 가중치만 세고, 가중치당 2 FLOP만 셉니다. 생성하는 동안 모델이 저장하는 다른 데이터는 무시하며, 함께 처리하는 요청 묶음(*배치*, batch) 전체가 가중치를 한 번만 읽는다고 가정합니다. 09부와 14부의 장에서 자세히 다룹니다.

예시 모델은 2바이트([fp16](02-number-representation.md)) 가중치 10억 개를 가집니다. 이 프로그램을 `token_time.py`로 저장합니다.

```python
def step_time(parameters, bytes_each, batch, peak_flops, bandwidth):
    memory_seconds = parameters * bytes_each / bandwidth  # 가중치를 한 번 읽음
    compute_seconds = 2 * parameters * batch / peak_flops
    return memory_seconds, compute_seconds


peak_flops = 1e12  # 예시 값
bandwidth = 50e9   # 예시 값
parameters = 1_000_000_000

print("weights in MB:", round(parameters * 2 / 1_048_576, 1))
for batch in [1, 8, 32]:
    memory_seconds, compute_seconds = step_time(
        parameters, 2, batch, peak_flops, bandwidth
    )
    slowest = max(memory_seconds, compute_seconds)
    print(
        f"batch {batch:2}: memory {memory_seconds:.3f} s, "
        f"compute {compute_seconds:.3f} s, "
        f"at most {batch / slowest:.0f} tokens/s"
    )
```

**예상 출력**

```text
weights in MB: 1907.3
batch  1: memory 0.040 s, compute 0.002 s, at most 25 tokens/s
batch  8: memory 0.040 s, compute 0.016 s, at most 200 tokens/s
batch 32: memory 0.040 s, compute 0.064 s, at most 500 tokens/s
```

요청이 하나일 때는 가중치를 읽는 시간이 산술 연산 시간의 20배입니다. 요청이 8개면 한 번 읽은 것으로 토큰 8개를 만듭니다. 32개면 산술 연산이 더 느린 쪽이 되어 이제 연산 바운드입니다. 배치를 키우면 초당 전체 토큰 수는 늘지만, 사용자 한 사람이 토큰을 더 빨리 받는 것은 아닙니다.

Gholami et al.(2024)은 조사한 20년 동안 서버 하드웨어의 최대 연산 속도는 2년마다 약 3배, 메모리 대역폭은 약 1.6배 늘었다고 보고합니다. 그래서 많은 AI 응용, 특히 모델 서비스에서 메모리가 주된 한계가 되고 있다고 주장합니다.

### 접근 순서

[캐시](01-how-computers-work.md)는 메모리에서 **캐시 라인**(cache line)이라는 묶음 단위로 데이터를 복사합니다. 한 라인의 수를 모두 쓴 뒤에 다음으로 넘어가는 프로그램이 전송 한 번의 효과를 가장 크게 얻습니다(Matthews et al., 2020).

아래 프로그램은 시간을 재지 않습니다. 64 × 64 수 표를 두 가지 순서로 방문할 때 작은 가상의 캐시가 라인을 몇 번 가져와야 하는지 셉니다. `cache_sim.py`로 저장합니다.

```python
from collections import OrderedDict

ROWS = 64
COLUMNS = 64
NUMBERS_PER_LINE = 16  # 64바이트 캐시 라인, 4바이트 수
CACHE_LINES = 32       # 이 장난감 캐시는 라인 32개를 담음


def count_misses(order):
    cache = OrderedDict()  # 가장 오래전에 쓴 라인을 기억함
    misses = 0
    for row, column in order:
        index = row * COLUMNS + column  # 행이 차례로 이어져 저장됨
        line = index // NUMBERS_PER_LINE
        if line in cache:
            cache.move_to_end(line)  # 방금 사용함
        else:
            misses = misses + 1
            cache[line] = True
            if len(cache) > CACHE_LINES:
                cache.popitem(last=False)  # 가장 오래된 라인을 버림
    return misses


by_rows = [(r, c) for r in range(ROWS) for c in range(COLUMNS)]
by_columns = [(r, c) for c in range(COLUMNS) for r in range(ROWS)]

for name, order in [("row by row", by_rows), ("column by column", by_columns)]:
    misses = count_misses(order)
    print(f"{name:16} misses {misses:4} of {len(order)}")
```

**예상 출력**

```text
row by row       misses  256 of 4096
column by column misses 4096 of 4096
```

`OrderedDict`는 키의 순서를 유지하는 딕셔너리이므로, 가장 오래전에 쓴 라인을 버릴 수 있습니다. 행 순서로 방문하면 가져온 라인 하나로 16번 접근합니다. 열 순서로 방문하면 접근할 때마다 다른 라인이 필요하고, 다시 필요해지기 전에 그 라인은 버려집니다. 산술 연산은 두 순서가 같지만 두 번째는 데이터를 16배 많이 옮깁니다.

> **단순화 (Simplification):** 실제 캐시에는 여러 단계가 있고 버릴 라인을 고르는 규칙도 더 복잡하며, 프로세서는 요청하기 전에 라인을 미리 가져오는 일이 많습니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| FLOP/s가 더 높은 프로세서를 써도 프로그램이 빨라지지 않음 | 프로그램이 메모리 바운드임 | 연산 강도를 먼저 추정합니다 |
| 비트와 바이트를 혼동해 추정이 8배 틀림 | 일부 사양표는 초당 비트 수로 적음 | 1바이트는 8비트이므로 나누기 전에 바꿉니다 |
| 추정이 실제보다 훨씬 빠름 | 루프라인은 상한임 | 한계값으로 보고 측정합니다 |
| 열을 따라 도는 반복문이 행을 따라 도는 것보다 훨씬 느림 | 공간 지역성이 나쁨 | 저장된 순서대로 방문합니다 |
| "메모리가 충분하니 메모리는 문제가 아니다" | 용량과 대역폭은 다른 것임 | 둘 다 확인합니다 |

## 요약

- 지연 시간은 첫 바이트를 기다리는 시간이고, 대역폭은 그 뒤의 전송 속도입니다.
- 연산 강도는 옮기는 바이트당 FLOP입니다.
- 루프라인 상한은 최대 속도와, 연산 강도 × 대역폭 중 작은 값입니다.
- 토큰을 하나씩 만드는 일은 연산 강도가 낮아 흔히 메모리 바운드입니다.
- 저장된 순서대로 데이터를 방문하면 옮기는 데이터를 크게 줄일 수 있습니다.

## 연습 문제

1. ★ 연산 강도는 무엇을 잽니까? "메모리 바운드"는 무슨 뜻입니까?
2. ★★ $\mathbf{y} = a \mathbf{x} + \mathbf{y}$ 를 계산합니다. $a$ 는 수 하나이고 벡터에는 4바이트 수가 $n$ 개 있으며, 원소마다 2 FLOP이 필요합니다. 연산 강도는 얼마입니까? $P$ = 1,000 GFLOP/s, $B$ = 초당 500억 바이트일 때 가장 큰 속도는 얼마입니까?
3. ★★ 지연 시간이 100 ns, 대역폭이 초당 500억 바이트입니다. 6,400바이트를 한 번에 전송하는 것과, 64바이트 전송 100번을 차례로 하는 것을 비교하십시오.
4. ★★★ `token_time.py`의 수치와 배치 1을 사용합니다. 가중치가 70억 개인 모델은 16비트 가중치일 때 초당 최대 몇 토큰을 만들 수 있습니까? 4비트 가중치(하나에 0.5바이트)일 때는 얼마입니까? FLOP 수는 변하지 않는다고 가정하십시오.
5. ★★★ `cache_sim.py`에서 `CACHE_LINES = 64`로 바꾸십시오. 두 결과를 먼저 예측한 뒤 실행하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

메모리와 프로세서 사이에서 옮기는 바이트당 수행하는 부동소수점 연산의 수를 잽니다. 산술 연산 속도가 아니라 메모리 대역폭이 실행 속도를 제한하면 메모리 바운드입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

원소마다 x에서 4바이트를 읽고, y에서 4바이트를 읽고, y에 4바이트를 쓰므로 12바이트에 2 FLOP입니다. 연산 강도는 2 / 12로 약 0.167입니다. 상한은 0.167 × 50 ≈ 8.3 GFLOP/s이므로 메모리 바운드입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

한 번에 전송하면 100 + 6,400 / 50 = 100 + 128 = 228 ns입니다. (초당 500억 바이트는 1 ns당 50바이트입니다.) 100번 전송하면 100 × (100 + 1.28) = 10,128 ns로 약 44배가 걸립니다. 지연 시간을 100번 기다리기 때문입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

16비트일 때 140억 바이트를 읽는 데 0.28초, 140억 FLOP에 0.014초가 걸립니다. 상한은 1 / 0.28로 초당 약 3.6토큰입니다. 4비트일 때는 35억 바이트를 읽는 데 0.07초이므로 초당 약 14토큰입니다. 4비트 가중치를 풀어 쓰는 일은 무시한 값입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

둘 다 미스가 256번입니다. 열 하나를 지나면 서로 다른 라인 64개를 건드리는데 이제 모두 캐시에 들어가므로, 다음 15개 열은 캐시에서 찾습니다.

</details>

## 참고 문헌

- Gholami, A., Yao, Z., Kim, S., Hooper, C., Mahoney, M. W., and Keutzer, K. (2024). AI and memory wall. *IEEE Micro*, 44(3), 33–39. https://doi.org/10.1109/MM.2024.3373763 · extended version: https://arxiv.org/abs/2403.14123v1
  - Supports: 최대 하드웨어 FLOP/s와 메모리 대역폭의 증가율, 특히 서비스에서 메모리가 주된 병목이라는 점(arXiv 판의 초록), 배치가 작을 때 디코더 모델이 메모리에 제한된다는 점(II절).
- Kim, S., Hooper, C., Wattanawong, T., et al. (2023). Full stack optimization of transformer inference: A survey. arXiv:2302.14017v1 (preprint). https://arxiv.org/abs/2302.14017v1
  - Supports: 바이트당 FLOP으로 정의한 연산 강도, 디코더 추론에서 읽은 매개변수마다 곱셈과 덧셈이 약 한 번씩이며 그래서 메모리 대역폭에 제한된다는 점(2.2.1절).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22)
  - Supports: 캐시 블록, 공간 지역성, 순회 순서의 영향(11.3절).
- Williams, S., Waterman, A., and Patterson, D. (2009). Roofline: An insightful visual performance model for multicore architectures. *Communications of the ACM*, 52(4), 65–76. https://doi.org/10.1145/1498765.1498785 · open technical report version (UCB/EECS-2008-134): https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf
  - Supports: operational intensity, 루프라인 상한과 꺾임점(기술 보고서 3절).

## 관련 장

- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)
- [01-02 수의 표현](02-number-representation.md)
- [01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md)
- 12-10 자원 추정

[← 01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md) · [01부](README.md) · [01-05 명령줄과 파일 시스템 →](05-command-line-and-filesystems.md)
