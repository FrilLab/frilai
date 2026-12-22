# 병렬 처리와 가속기

**한국어** · [English](../../en/01-computing/03-parallelism-and-accelerators.md)

[← 01-02 수의 표현](02-number-representation.md) · [01부](README.md) · [01-04 메모리와 대역폭 →](04-memory-and-bandwidth.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- SIMD, 멀티코어, GPU, NPU 구별하기
- 작업의 단계들이 병렬로 실행할 만큼 서로 독립적인지 판단하기
- 속도 향상비와 효율을 계산하고 암달의 법칙 적용하기
- 데이터를 가속기로 옮기는 일 때문에 작은 작업이 느려질 수 있는 까닭 설명하기
- Python에서 계산을 여러 프로세스에 나누고 결과 합치기

## 선수 지식

- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)

부동소수점 합에 대한 설명은 [01-02 수의 표현](02-number-representation.md)을 바탕으로 합니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용. 그래픽 카드는 필요 없음 | 읽는 데 약 30분, 각 프로그램은 1초 안에 실행됨 | Python만. 패키지와 데이터는 없음 |

Python 3.10 이상을 사용합니다. 설치가 필요하면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따르십시오.

## 동기와 직관

편지 1,000통에 우표를 붙여야 한다고 해 보겠습니다. 한 사람은 한 통씩 붙입니다. 네 사람이 250통씩 맡으면 약 4분의 1의 시간에 끝납니다. 어떤 편지도 다른 편지를 기다리지 않기 때문입니다.

이번에는 편지 한 통을 써야 하는데, 문장마다 앞 문장을 이어받는다고 해 보겠습니다. 네 사람이 붙어도 4배 빨리 끝나지 않습니다. 일에 순서가 있기 때문입니다.

**병렬 처리**(parallelism)는 여러 일을 동시에 하는 것입니다. AI의 산술 연산 상당수는 우표 붙이기처럼 많은 수에 같은 연산을 하는 일입니다. 그래서 병렬 작업을 위해 만든 하드웨어가 매우 중요합니다. 그렇다고 모든 프로그램에 도움이 되는 것은 아닙니다.

## 핵심 용어

- 병렬 처리(parallelism)
- 코어(core)와 멀티코어(multicore)
- 스레드(thread)
- 단일 명령 다중 데이터(single instruction, multiple data, SIMD)
- 그래픽 처리 장치(graphics processing unit, GPU)
- 신경망 처리 장치(neural processing unit, NPU)
- 가속기(accelerator)
- 속도 향상비(speedup)
- 암달의 법칙(Amdahl's law)

## 개념과 정의

### 병렬로 일하는 네 가지 방법

> **정의 (Definition): 단일 명령 다중 데이터(SIMD)**
> 명령어 하나를 여러 데이터에 동시에 적용합니다(Matthews et al., 2020). 예를 들어 "이 수 8개를 저 수 8개에 더하기"를 한 번에 합니다. CPU에는 이런 명령어가 있습니다.

> **정의 (Definition): 멀티코어 프로세서**
> 코어가 여러 개인 프로세서입니다. 각 코어가 자기 데이터에 자기 명령어를 실행할 수 있으므로, 코어마다 동시에 다른 일을 할 수 있습니다(Matthews et al., 2020).

**스레드**는 프로세스 안에서 이어지는 명령어의 한 흐름입니다(프로세스는 [01-01](01-how-computers-work.md) 참고). 한 프로세스의 스레드들은 메모리를 함께 쓰지만, 서로 다른 프로세스는 그렇지 않습니다.

> **정의 (Definition): 그래픽 처리 장치(GPU)**
> 단순한 처리 장치를 아주 많이 가진 프로세서입니다. 원래 그래픽용으로 설계되었고 지금은 일반 계산에도 씁니다. 여러 스레드를 묶어 묶음 안에서 서로 다른 데이터에 같은 명령어를 실행하며, 이 방식을 단일 명령 다중 스레드(single instruction, multiple thread, SIMT)라고 합니다. SIMT는 SIMD의 변형입니다(Matthews et al., 2020).

> **정의 (Definition): 가속기**
> 범용 CPU보다 특정 종류의 일을 더 빠르게 하거나 더 적은 에너지로 하도록 특화한 하드웨어입니다(Matthews et al., 2020).

신경망의 산술 연산을 위해 설계한 칩을 흔히 **신경망 처리 장치**(NPU)라고 부릅니다. Google이 2017년에 발표한, 2015년부터 추론에 사용해 온 텐서 처리 장치(Tensor Processing Unit, TPU)는 그런 칩의 공개된 예로, 8비트 수의 행렬을 곱하는 큰 장치를 중심으로 만들었습니다(Jouppi et al., 2017).

| 방식 | 핵심 생각 | 잘하는 일 |
|---|---|---|
| SIMD | 명령어 하나, 수 여러 개 | 이웃한 값들에 같은 연산 |
| 멀티코어 | 서로 독립적인 여러 코어 | 별개의 작업이나 별개의 데이터 조각 |
| GPU | 아주 많은 단순한 장치 | 크고 규칙적이며 대부분 독립적인 작업 |
| NPU | 특정 연산을 위한 회로 | 만들 때 목표로 한 연산 |

```mermaid
flowchart TD
  Q1{"일을 독립적인 조각으로 나눌 수 있는가?"} -- 아니오 --> SERIAL["차례대로 실행"]
  Q1 -- 예 --> Q2{"나누고 데이터를 옮기는 비용에 비해 일이 큰가?"}
  Q2 -- 아니오 --> SERIAL
  Q2 -- 예 --> Q3{"아주 많은 수에 같은 단순 연산을 하는가?"}
  Q3 -- 예 --> ACC["SIMD, GPU, NPU가 도움이 될 수 있음"]
  Q3 -- 아니오 --> CORES["여러 CPU 코어가 도움이 될 수 있음"]
```

**그림 설명:** 먼저 일이 독립적인 조각으로 나뉘는지 묻습니다. 나뉘지 않으면 차례대로 실행합니다. 나뉘면 나누고 데이터를 옮기는 비용에 비해 일이 큰지 묻습니다. 크지 않으면 차례대로 실행합니다. 크다면, 같은 단순 연산을 아주 많이 반복하는 일은 SIMD, GPU, NPU 쪽을, 그 밖의 독립적인 일은 여러 CPU 코어 쪽을 살펴봅니다. 이것은 어림 규칙이며, 실제로 무엇이 도움이 되는지는 측정해야 알 수 있습니다.

### 병렬 처리가 도움이 되는 때와 그렇지 않은 때

다음과 같을 때 도움이 됩니다.

- 조각들이 서로에게 의존하지 않음
- 조각마다 일이 많음
- 조각들이 비슷한 시간이 걸려 오래 기다리는 쪽이 없음

다음과 같을 때는 거의 또는 전혀 도움이 되지 않습니다.

- 각 단계가 앞 단계의 결과를 필요로 함
- 일이 아주 작아, 일꾼을 시작하고 일을 나누는 비용이 일 자체보다 큼
- 데이터를 가속기로 주고받아야 하는데 복사가 대부분의 시간을 차지하거나, 조각들이 자주 서로를 기다려야 함(Matthews et al., 2020)
- 장치들을 바쁘게 할 만큼 데이터를 빨리 공급할 수 없음(01-04)

## 수학적 기초

일꾼 하나로 걸리는 시간을 $T_1$, 일꾼 $n$ 명으로 걸리는 시간을 $T_n$ 이라고 합니다. **속도 향상비**와 **효율**은 다음과 같습니다(Matthews et al., 2020).

$$
\text{speedup} = \frac{T_1}{T_n}, \qquad \text{efficiency} = \frac{\text{speedup}}{n}
$$

이제 일꾼 하나일 때의 시간을, 일꾼들에게 나눌 수 있는 비율 $p$ 와 나눌 수 없는 비율 $1 - p$ 로 나눕니다. 나눌 수 있는 부분을 완벽하게 나눈다면 **암달의 법칙**은 다음과 같습니다(Matthews et al., 2020).

$$
\text{speedup}(n) = \frac{1}{(1 - p) + \dfrac{p}{n}}
$$

말로 풀면, 나눌 수 없는 부분은 크기가 그대로이고 나머지만 줄어듭니다. $n$ 값이 아주 커지면 속도 향상비는 $1 / (1 - p)$ 값에 가까워지며 그보다 커지지 않습니다.

> **단순화 (Simplification):** 암달의 법칙은 문제 크기가 고정되어 있고 조정이나 데이터 이동의 추가 비용이 없다고 가정합니다. 실제 프로그램에는 두 비용이 모두 있으므로, 이 값은 그 고정된 문제에 대한 낙관적인 상한입니다. 문제가 커지면 $p$ 값이 달라질 수 있습니다. 조정 비용의 자세한 모델은 이 책의 범위를 벗어납니다.

일을 $f$ 배 빨리 하지만 먼저 데이터를 옮기는 데 $T_{\text{transfer}}$ 시간을 쓰는 가속기의 간단한 모델은 다음과 같습니다.

$$
T_{\text{accelerator}} = T_{\text{transfer}} + \frac{T_{\text{CPU}}}{f}
$$

이 값이 $T_{\text{CPU}}$ 보다 작을 때에만 가속기가 유리하며, 이는 다음을 뜻합니다.

$$
T_{\text{CPU}} > T_{\text{transfer}} \times \frac{f}{f - 1}
$$

($f > 1$ 일 때). 말로 풀면, 데이터를 옮기는 비용을 갚을 만큼 일이 커야 합니다.

> **단순화 (Simplification):** 실제 전송 시간은 데이터 양에 따라 달라지고, 데이터가 단계 사이에 가속기에 남아 있을 수도 있습니다. 이 모델은 작업을 시작하는 시간도 무시합니다. 데이터를 옮기는 비용은 01-04 메모리와 대역폭에서 다시 다룹니다.

## 단계별 설명

### 나눌 수 있는 일이 90%일 때의 암달의 법칙

$p = 0.9$ 라고 하겠습니다. $n = 4$ 이면 $0.1 + 0.9/4 = 0.325$ 이므로 속도 향상비는 $1 / 0.325 \approx 3.08$ 이고 효율은 약 0.77입니다.

| 일꾼 수 | 속도 향상비 |
|---|---|
| 1 | 1.00 |
| 2 | 1.82 |
| 4 | 3.08 |
| 8 | 4.71 |
| 1,000 | 9.91 |

한계는 $1 / 0.1 = 10$ 입니다. 일꾼을 늘릴수록 얻는 것이 점점 줄어듭니다.

### 가속기에서의 작은 작업

가속기가 50배 빠르고 데이터를 옮기는 데 0.01초가 걸린다고 가정합니다. 지어낸 수입니다.

- CPU에서 0.001초 걸리는 작업은 $0.01 + 0.001/50 = 0.01002$ 초가 걸려 약 10배 **느려집니다**.
- CPU에서 1초 걸리는 작업은 $0.01 + 1/50 = 0.03$ 초가 걸려 약 33배 빨라집니다.

### 독립성 찾기

두 반복문을 비교해 보겠습니다.

- "각 수를 제곱합니다." 결과마다 자기 입력만 필요하므로 나눌 수 있습니다.
- "잔액을 이어서 계산합니다. 새 잔액은 이전 잔액에 다음 납입액을 더한 값입니다." 각 단계가 앞 단계를 필요로 합니다. 이렇게 쓰면 나눌 수 없습니다. (이런 문제 가운데 일부는 다른 방법으로 다시 짤 수 있습니다.)

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `ProcessPoolExecutor`, 리스트 슬라이싱, `if __name__ == "__main__":` 등을 지금 익힐 필요는 없습니다.

### 합을 여러 프로세스에 나누기

이 프로그램은 1,000 미만 수의 제곱합을 네 조각으로 나누어 별도의 프로세스에 맡깁니다. `parallel_sum.py`로 저장하고 `python3 parallel_sum.py`(Windows에서는 `py parallel_sum.py`)로 실행합니다. 대화형 프롬프트에 입력하지 말고 파일에서 실행하십시오.

```python
from concurrent.futures import ProcessPoolExecutor


def sum_of_squares(bounds):
    start, stop = bounds
    total = 0
    for n in range(start, stop):
        total = total + n * n
    return total


def main():
    # 겹치지 않고 서로 의존하지 않는 네 조각
    pieces = [(0, 250), (250, 500), (500, 750), (750, 1000)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        partial = list(pool.map(sum_of_squares, pieces))  # 순서가 유지됩니다
    print("partial sums", partial)
    print("combined", sum(partial))
    print("serial  ", sum_of_squares((0, 1000)))


# 새 프로세스가 이 파일을 불러올 때 다시 시작하지 않도록 필요합니다
if __name__ == "__main__":
    main()
```

**예상 출력**

```text
partial sums [5177125, 36364625, 98802125, 192489625]
combined 332833500
serial   332833500
```

답은 같지만 이 프로그램은 프로세스 하나로 계산할 때보다 **빠르지 않을** 가능성이 큽니다. 일이 아주 작고 프로세스를 시작하는 데 시간이 들기 때문입니다. 여기서는 나누고 합치는 방법을 보여 줍니다. 프로세스를 쓰는 까닭은, CPython(널리 쓰는 Python 인터프리터)의 표준 빌드에서는 전역 인터프리터 잠금(global interpreter lock)이 여러 스레드가 Python 코드를 병렬로 실행하는 것을 제한하며, 프로세스는 이를 피하기 때문입니다(Python Software Foundation, n.d.).

### 속도 향상비, 데이터 전송, 덧셈 순서

다음을 `speedup.py`로 저장합니다.

```python
def amdahl_speedup(parallel_fraction, workers):
    serial_fraction = 1 - parallel_fraction
    return 1 / (serial_fraction + parallel_fraction / workers)


for workers in [1, 2, 4, 8, 1000]:
    print("workers", workers, "speedup", round(amdahl_speedup(0.9, workers), 2))


def accelerator_time(cpu_seconds, factor, transfer_seconds):
    # 모델: 데이터를 옮기는 데 시간이 들고, 그다음 일이 더 빨리 실행됩니다
    return transfer_seconds + cpu_seconds / factor


for cpu_seconds in [0.001, 1.0]:
    total = accelerator_time(cpu_seconds, factor=50, transfer_seconds=0.01)
    print("CPU", cpu_seconds, "s, accelerator", round(total, 5), "s")


def add_in_order(numbers):
    total = 0.0
    for number in numbers:
        total = total + number
    return total


numbers = [1e16, 1.0, -1e16, 1.0]
print("one after another:", add_in_order(numbers))
halves = add_in_order(numbers[:2]) + add_in_order(numbers[2:])
print("two halves:       ", halves)
```

**예상 출력**

```text
workers 1 speedup 1.0
workers 2 speedup 1.82
workers 4 speedup 3.08
workers 8 speedup 4.71
workers 1000 speedup 9.91
CPU 0.001 s, accelerator 0.01002 s
CPU 1.0 s, accelerator 0.03 s
one after another: 1.0
two halves:        0.0
```

마지막 두 줄이 중요합니다. 네 수의 정확한 합은 2인데, 부동소수점 덧셈은 단계마다 반올림하므로 한 순서에서는 1.0, 다른 순서에서는 0.0이 됩니다([01-02](02-number-representation.md) 참고). 병렬 프로그램은 직렬 프로그램과 다른 순서로 더하는 경우가 많아 부동소수점 결과가 조금 다를 수 있습니다. 이 수들은 차이가 크게 보이도록 고른 것입니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 병렬 버전이 더 느림 | 일이 너무 작아 시작과 전송 비용이 일보다 큼 | 측정하고, 조각을 키우거나 직렬로 둡니다 |
| 코어가 4개인데 4배에 크게 못 미침 | 직렬 부분, 고르지 않은 조각, 대기 | $p$ 값을 추정하고 조각의 균형을 맞춥니다 |
| Python 스레드를 써도 계산이 빨라지지 않음 | 표준 CPython의 전역 인터프리터 잠금 | 프로세스를 쓰거나, 잠금 밖에서 일하는 라이브러리를 씁니다 |
| 프로그램이 계속 자기 자신을 다시 시작하거나 프로세스 시작에서 실패함 | 시작 코드가 `if __name__ == "__main__":` 아래에 있지 않음 | 그 아래에 둡니다 |
| 병렬과 직렬의 부동소수점 결과가 끝자리에서 다름 | 덧셈 순서가 다름 | 허용 오차로 비교합니다 |

## 요약

- 병렬 처리에는 서로 의존하지 않는 일 조각이 필요합니다.
- SIMD는 명령어 하나를 여러 값에 적용하고, 멀티코어는 별개의 명령어 흐름을 실행하며, GPU와 NPU는 가속기입니다.
- 속도 향상비는 $T_1 / T_n$ 이며, 암달의 법칙에 따라 직렬 부분이 이를 제한합니다.
- 일꾼을 시작하고 데이터를 옮기는 데 시간이 들어 작은 작업은 더 느려질 수 있습니다.
- 부동소수점 덧셈 순서를 바꾸면 결과가 달라질 수 있습니다.

## 연습 문제

1. ★ 다음 중 독립적인 조각으로 나눌 수 있는 것은 무엇입니까? (가) 이미지의 모든 픽셀을 밝게 하기, (나) 하루의 잔액을 전날 잔액에서 하루씩 차례로 계산하기, (다) 500개의 파일에서 각각 단어 수 세기.
2. ★★ $p = 0.8$ 이고 $n = 4$ 일 때 속도 향상비와 효율은 얼마입니까? 가능한 가장 큰 속도 향상비는 얼마입니까?
3. ★★ 가속기가 10배 빠르고 데이터를 옮기는 데 0.02초가 걸립니다. CPU에서 0.015초 걸리는 작업에 쓸 가치가 있습니까? 이득이 되려면 작업이 얼마나 길어야 합니까?
4. ★★★ `parallel_sum.py`를 125개짜리 여덟 조각을 쓰도록 바꾸십시오. 어느 줄이 바뀌며, 합친 결과는 어떻게 됩니까?

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

(가)와 (다)는 픽셀마다, 파일마다 독립적이므로 나눌 수 있습니다. (나)는 적힌 방식대로라면 날마다 전날 값이 필요하므로 나눌 수 없습니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5$ 입니다. 효율은 $2.5 / 4 = 0.625$ 이고, 한계는 $1 / 0.2 = 5$ 입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

$0.02 + 0.015/10 = 0.0215$ 초로 0.015초보다 느립니다. $T_{\text{CPU}} > 0.02 \times 10/9 \approx 0.0222$ 초일 때에만 이득이 됩니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

`pieces` 줄을 여덟 쌍으로 바꿉니다. `pieces = [(0, 125), (125, 250), (250, 375), (375, 500), (500, 625), (625, 750), (750, 875), (875, 1000)]`입니다. 같은 목록을 `[(i * 125, (i + 1) * 125) for i in range(8)]`로 짧게 쓸 수도 있습니다. `max_workers`는 4로 두어도 됩니다. 프로세스 네 개가 여덟 조각을 차례로 가져갑니다. 부분 합 목록은 항목이 여덟 개가 되고, 합친 결과는 그대로 332833500입니다.

</details>

## 참고 문헌

- Jouppi, N. P., Young, C., Patil, N., et al. (2017). In-datacenter performance analysis of a tensor processing unit. *Proceedings of the 44th Annual International Symposium on Computer Architecture*, 1–12. https://doi.org/10.1145/3079856.3080246 · https://arxiv.org/abs/1704.04760v1
  - Supports: TPU는 신경망 추론용 맞춤 칩이며 큰 8비트 행렬 곱셈 장치를 중심으로 만들어짐(초록과 2절).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: 멀티코어 프로세서(14장 도입부), 속도 향상비와 효율과 암달의 법칙(14.4.1절), Flynn 분류의 SIMD와 멀티코어(15장 도입부), 가속기, SIMT, 데이터 전송과 동기화에 따른 GPU 계산의 한계(15.1절).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: multiprocessing*. https://docs.python.org/3.14/library/multiprocessing.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261125070339/https://docs.python.org/3.14/library/multiprocessing.html)
  - Supports: 프로세스는 전역 인터프리터 잠금을 피함(Introduction), `if __name__ == "__main__"` 보호의 필요성("Programming guidelines" 절).

## 관련 장

- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)
- [01-02 수의 표현](02-number-representation.md)
- [01-04 메모리와 대역폭](04-memory-and-bandwidth.md)
- 12-09 분산 학습 기초

[← 01-02 수의 표현](02-number-representation.md) · [01부](README.md) · [01-04 메모리와 대역폭 →](04-memory-and-bandwidth.md)
