# 컴퓨터의 작동 원리

**한국어** · [English](../../en/01-computing/01-how-computers-work.md)

← 00-05 이 책을 사용하는 방법 · [01부](README.md) · [01-02 수의 표현 →](02-number-representation.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 컴퓨터의 주요 부품 이름과 각 부품이 하는 일 말하기
- 아주 작은 프로그램의 인출–해독–실행 주기를 손으로 따라가기
- 레지스터, 캐시, 메인 메모리, 저장 장치를 속도와 크기 순으로 늘어놓고 평균 접근 시간 추정하기
- 프로그램과 프로세스의 차이 설명하기
- 여러 프로그램이 동시에 실행될 때 운영체제가 하는 일 설명하기

## 선수 지식

- [00-01 인공지능이란 무엇인가](../00-orientation/01-what-is-ai.md)
- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)(Python 스크립트 실행, 반복문, 함수)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분, 각 프로그램은 1초 안에 실행됨 | Python만. 패키지와 데이터는 없음 |

Python 3.10 이상을 사용합니다. 설치가 필요하면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따르십시오.

## 동기와 직관

AI 모델을 학습하고 실행하는 일은 아주 많은 데이터에 아주 많은 산술 연산을 하는 일입니다. 그 속도는 데이터가 어디에 있는지, 계산하는 부품까지 어떻게 가는지, 컴퓨터가 그 밖에 무슨 일을 하는지에 달려 있습니다. 하드웨어를 설계할 필요는 없지만, 간단한 그림을 머릿속에 두면 어떤 프로그램은 왜 느리고 어떤 프로그램은 왜 빠른지 이해하는 데 도움이 됩니다.

주방의 요리사를 떠올려 보겠습니다.

- 요리사는 실제 작업을 합니다. **프로세서**에 해당합니다.
- 요리사의 손에는 지금 다루는 재료가 있습니다. **레지스터**에 해당합니다.
- 조리대에는 이번 요리의 재료가 놓여 있습니다. **메모리**에 해당합니다.
- 창고에는 훨씬 많은 재료가 있지만 다녀오는 데 시간이 걸립니다. **저장 장치**에 해당합니다.
- 주방 관리자는 누가 언제 어느 공간을 쓸지 정합니다. **운영체제**에 해당합니다.

이 비유가 정확하지는 않지만 핵심적인 맞바꿈을 보여 줍니다. 가까운 곳은 좁고, 넓은 곳은 멉니다.

## 핵심 용어

- 중앙 처리 장치(central processing unit, CPU)
- 레지스터(register)
- 캐시(cache)
- 메인 메모리(main memory, random access memory, RAM)
- 저장 장치(storage)
- 메모리 계층(memory hierarchy)
- 명령어(instruction)
- 코어(core)
- 운영체제(operating system, OS)
- 프로세스(process)

## 개념과 정의

### 컴퓨터의 부품

> **정의 (Definition): 중앙 처리 장치(CPU)**
> CPU는 프로그램의 명령어를 수행하는 부품입니다. 다음에 할 일을 정하는 제어 장치와, 계산을 하며 몇 개의 레지스터를 가진 처리 장치로 이루어집니다(Matthews et al., 2020).

> **정의 (Definition): 명령어**
> 명령어는 CPU가 수행할 수 있는 작은 한 단계입니다. 예를 들면 "이 값을 가져오기", "두 값을 더하기", "이 결과를 저장하기"입니다.

> **정의 (Definition): 레지스터**
> 레지스터는 CPU 안에 있는 아주 작고 아주 빠른 저장 공간입니다.

> **정의 (Definition): 메인 메모리**
> 메인 메모리는 보통 RAM(random access memory)이라고 부르며, 실행 중인 프로그램의 명령어와 데이터를 담습니다. CPU는 위치를 가리키는 번호인 **주소**(address)로 어느 위치든 읽고 쓸 수 있습니다(Matthews et al., 2020).

> **정의 (Definition): 저장 장치**
> 솔리드 스테이트 드라이브(solid-state drive, SSD)나 하드 디스크 같은 저장 장치는 전원이 꺼져도 데이터를 보관합니다. CPU는 그곳의 데이터를 바로 다룰 수 없어서, 먼저 메모리로 복사합니다(Matthews et al., 2020). 반면 RAM의 내용은 전원이 끊기면 사라집니다(Arpaci-Dusseau and Arpaci-Dusseau, n.d.).

이 설계를 설명할 때 널리 쓰는 모델이 **폰 노이만 구조**(von Neumann architecture)입니다. 처리 장치, 제어 장치, 프로그램과 데이터를 함께 담는 메모리, 입력, 출력으로 이루어집니다(Matthews et al., 2020). 부품들은 **버스**(bus)라고 하는 선으로 연결됩니다.

```mermaid
flowchart LR
  subgraph CPU
    CU["제어 장치"]
    PU["처리 장치와 레지스터"]
  end
  IN["입력"] --> MEM["메인 메모리(RAM)"]
  MEM <--> CPU
  MEM --> OUT["출력"]
  STO["저장 장치(SSD, 디스크)"] <--> MEM
```

**그림 설명:** 입력이 데이터를 메인 메모리로 가져옵니다. 메인 메모리는 CPU와 명령어 및 데이터를 주고받으며, CPU는 제어 장치와 레지스터를 가진 처리 장치로 이루어집니다. 결과는 메모리에서 출력으로 나갑니다. 저장 장치는 메모리와 데이터를 서로 복사합니다.

### 인출–해독–실행 주기

CPU는 같은 단계를 계속 반복합니다(Matthews et al., 2020).

1. **인출(fetch):** 메모리에서 다음 명령어를 읽습니다. 그 주소는 **프로그램 카운터**(program counter)라는 레지스터에 있습니다.
2. **해독(decode):** 명령어가 무엇을 요구하는지 알아냅니다.
3. **실행(execute):** 두 수를 더하는 것처럼 그 일을 합니다.
4. **저장(store):** 명령어가 지정한 곳에 결과를 씁니다.

클록(clock)이 이 단계들의 박자를 맞춥니다. 클록 속도 3기가헤르츠(gigahertz, GHz)는 1초에 클록 주기가 30억 번이라는 뜻입니다.

> **단순화 (Simplification):** 여기서는 한 명령어가 끝난 뒤에 다음 명령어가 시작한다고 봅니다. 실제 CPU는 여러 명령어의 단계를 겹쳐 처리하고(파이프라이닝) 여러 개를 동시에 실행하기도 합니다. 이것은 속도를 바꾸지만, 프로그램이 내야 하는 결과는 바꾸지 않습니다. 파이프라이닝의 동작 방식은 이 책의 범위를 벗어납니다.

### 메모리 계층

적당한 비용으로 아주 빠르면서 아주 큰 메모리는 없습니다. 그래서 컴퓨터는 여러 종류를 결합해 **메모리 계층**을 만듭니다(Matthews et al., 2020).

> **정의 (Definition): 캐시**
> 캐시는 더 느리고 더 큰 메모리의 데이터 사본을 담는 작고 빠른 메모리입니다. 같은 데이터나 가까운 데이터를 다시 접근할 때 빨라집니다.

아래 표는 Matthews et al. (2020)이 2020년의 일반적인 워크스테이션에 대해 제시한 대략적인 값입니다. 여러분의 컴퓨터는 다를 수 있습니다.

| 계층 | 일반적인 크기 | 대략적인 지연 시간(데이터를 얻는 데 걸리는 시간) |
|---|---|---|
| 레지스터 | 하나에 4–8바이트 | 1 ns 미만 |
| CPU 캐시 | 1–32메가바이트 | 5 ns |
| 메인 메모리 | 4–64기가바이트 | 100 ns |
| SSD(플래시) | 0.5–2테라바이트 | 0.1–1 ms |
| 하드 디스크 | 0.5–10테라바이트 | 5–10 ms |

1나노초(ns)는 10억분의 1초이고, 1밀리초(ms)는 1,000,000 ns입니다.

캐시가 효과를 내는 까닭은 **지역성**(locality)입니다(Matthews et al., 2020).

- **시간 지역성:** 최근에 쓴 데이터는 곧 다시 쓰일 가능성이 큽니다.
- **공간 지역성:** 최근에 쓴 데이터와 주소가 가까운 데이터는 곧 쓰일 가능성이 큽니다.

목록을 순서대로 훑는 반복문은 지역성이 좋습니다. 아주 큰 목록을 무작위로 이리저리 옮겨 다니면 그렇지 않습니다.

### 운영체제와 프로세스

> **정의 (Definition): 운영체제(OS)**
> 운영체제는 하드웨어를 관리하고 여러 프로그램에 나누어 주는 소프트웨어입니다. Windows, macOS, Linux가 그 예입니다(Matthews et al., 2020).

> **정의 (Definition): 프로그램과 프로세스**
> 프로그램은 저장 장치에 보관된 명령어의 모음입니다. 프로세스는 실행 중인 프로그램으로, 메모리에 있는 명령어와 데이터, 그리고 레지스터 값 같은 현재 상태를 함께 가리킵니다(Arpaci-Dusseau and Arpaci-Dusseau, n.d.; Matthews et al., 2020).

같은 프로그램을 두 번 실행하면 프로세스가 두 개 생깁니다. 각 프로세스는 자기만의 메모리를 보며, OS는 한 프로세스가 다른 프로세스의 메모리를 직접 읽거나 바꾸지 못하게 합니다(Matthews et al., 2020).

보통 프로세스 수는 CPU 코어 수보다 훨씬 많습니다. (**코어**는 프로세서 안에서 혼자 명령어를 실행할 수 있는 단위입니다.) OS는 프로세스들이 아주 빠르게 번갈아 실행되게 해서 동시에 실행되는 것처럼 보이게 합니다. 이를 **시분할**(time sharing)이라고 합니다(Arpaci-Dusseau and Arpaci-Dusseau, n.d.). 프로세스는 세 가지 기본 상태 중 하나에 있습니다.

| 상태 | 뜻 |
|---|---|
| 실행(running) | CPU에서 명령어를 실행하고 있음 |
| 준비(ready) | 실행할 수 있지만 지금은 OS가 고르지 않음 |
| 대기(blocked) | 디스크의 데이터처럼 무언가를 기다림 |

한 프로세스가 대기하는 동안 OS는 CPU를 다른 프로세스에 줄 수 있으므로 CPU가 놀지 않습니다(Arpaci-Dusseau and Arpaci-Dusseau, n.d.).

## 수학적 기초

캐시는 CPU가 필요한 것을 거기서 자주 찾을 때에만 쓸모가 있습니다. 찾으면 **적중**(hit), 찾지 못하면 **실패**(miss)라고 합니다. 전체 접근 중 적중한 비율을 $h$, 캐시 지연 시간을 $t_c$, 메모리 지연 시간을 $t_m$ 이라고 하면 평균 접근 시간은 다음과 같습니다.

$$
t_{\text{avg}} = h t_c + (1 - h) t_m
$$

말로 풀면, 적중한 접근은 캐시 시간만큼, 나머지는 메모리 시간만큼 걸립니다.

> **단순화 (Simplification):** 실제로는 실패할 때 캐시를 확인하는 시간도 들고, 컴퓨터에는 캐시가 여러 단계이며, 데이터는 값 하나가 아니라 블록 단위로 움직입니다. 데이터 이동은 01-04에서 더 다룹니다.

$t_c = 5$ ns, $t_m = 100$ ns 일 때는 다음과 같습니다.

| 적중 비율 $h$ | 평균 시간 |
|---|---|
| 0 | 100 ns |
| 0.9 | 0.9 × 5 + 0.1 × 100 = 14.5 ns |
| 0.99 | 0.99 × 5 + 0.01 × 100 = 5.95 ns |

## 단계별 설명

### 규모 감각 익히기

1 ns가 1초라고 가정해 보겠습니다. 위의 대략적인 값을 쓰면 다음과 같습니다.

- 레지스터 접근은 1초 안팎이거나 그보다 짧습니다.
- 캐시 접근은 5초가 걸립니다.
- 메모리 접근은 100초가 걸립니다.
- 0.1 ms인 SSD 접근은 100,000초로, 하루가 넘습니다.
- 5 ms인 하드 디스크 접근은 5,000,000초로, 약 58일입니다.

그래서 프로그램은 지금 쓰는 데이터를 CPU 가까이에 두려고 합니다.

### 명령어 네 개짜리 프로그램

장난감 컴퓨터에는 레지스터 하나와 번호가 붙은 칸으로 이루어진 메모리가 있습니다. 프로그램은 5번과 6번 주소의 수를 더해 7번 주소에 저장합니다.

| 주소 | 내용 |
|---|---|
| 0 | LOAD 5 |
| 1 | ADD 6 |
| 2 | STORE 7 |
| 3 | HALT |
| 5 | 20 |
| 6 | 22 |
| 7 | 0 |

| 프로그램 카운터 | 명령어 | 실행 후 레지스터 | 실행 후 7번 주소 |
|---|---|---|---|
| 0 | LOAD 5 | 20 | 0 |
| 1 | ADD 6 | 42 | 0 |
| 2 | STORE 7 | 42 | 42 |
| 3 | HALT | 42 | 42 |

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `import`, `with`, `subprocess`, `pathlib` 등을 지금 익힐 필요는 없습니다.

### 장난감 CPU

다음을 `toy_cpu.py`로 저장하고 `python3 toy_cpu.py`(Windows에서는 `py toy_cpu.py`)로 실행합니다. 위 표의 일을 합니다.

```python
# 리스트 하나가 메모리입니다. 프로그램과 데이터를 함께 담습니다.
memory = [
    ("LOAD", 5),   # 주소 0
    ("ADD", 6),    # 주소 1
    ("STORE", 7),  # 주소 2
    ("HALT", 0),   # 주소 3
    None,          # 주소 4: 사용하지 않음
    20,            # 주소 5: 데이터
    22,            # 주소 6: 데이터
    0,             # 주소 7: 결과를 넣는 곳
]

program_counter = 0  # 다음 명령어의 주소
register = 0         # CPU 안의 작은 저장 공간 하나

while True:
    operation, address = memory[program_counter]  # 인출과 해독
    program_counter = program_counter + 1

    if operation == "LOAD":  # 실행
        register = memory[address]
    elif operation == "ADD":
        register = register + memory[address]
    elif operation == "STORE":
        memory[address] = register
    elif operation == "HALT":
        break

    print(operation, address, "-> register", register)

print("memory[7] =", memory[7])
```

**예상 출력**

```text
LOAD 5 -> register 20
ADD 6 -> register 42
STORE 7 -> register 42
memory[7] = 42
```

`while True:`는 `break`를 만날 때까지 반복합니다. `if`와 `elif`는 할 일을 고릅니다. 폰 노이만 설계처럼 프로그램과 데이터가 같은 리스트에 있다는 점을 눈여겨보십시오. 실제 명령어는 비트로 저장됩니다. 수가 비트가 되는 방법은 01-02에서 다룹니다.

### 프로세스와 저장 장치

다음 프로그램은 다른 Python 프로세스를 시작한 뒤 파일을 사용합니다. `process_and_file.py`로 저장합니다.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

count = 1  # 이 프로세스의 메모리에 있습니다

# 두 번째 Python 프로세스가 이 작은 프로그램을 실행합니다
child_code = "count = 100; print('child count', count)"
result = subprocess.run(
    [sys.executable, "-c", child_code],
    capture_output=True,
    text=True,
    check=True,
)
print(result.stdout.strip())
print("parent count", count)  # 자식 프로세스는 이 값을 바꿀 수 없습니다

# 파일은 어느 한 프로세스의 바깥, 저장 장치에 있습니다
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "count.txt"
    path.write_text("100", encoding="utf-8")
    reader_code = "import sys; print(open(sys.argv[1], encoding='utf-8').read())"
    result = subprocess.run(
        [sys.executable, "-c", reader_code, str(path)],
        capture_output=True,
        text=True,
        check=True,
    )
    print("another process read", result.stdout.strip())

print("file still exists?", path.exists())  # 폴더는 삭제되었습니다
```

**예상 출력**

```text
child count 100
parent count 1
another process read 100
file still exists? False
```

- `subprocess.run`은 새 프로세스를 시작하고 끝날 때까지 기다립니다. `sys.executable`은 지금 스크립트를 실행하는 Python 인터프리터입니다.
- 자식 프로세스에는 자기만의 `count`가 있습니다. 부모의 `count`는 그대로 1입니다.
- 두 프로세스 사이에 정보를 전달하려고 출력하거나 파일에 썼습니다. 임시 폴더와 그 안의 파일은 `with` 블록이 끝날 때 삭제됩니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "저장했으니 메모리에 있다"고 생각함 | 메모리와 저장 장치를 혼동함 | RAM은 실행 중인 프로그램을, 저장 장치는 전원이 꺼진 뒤의 파일을 보관합니다 |
| 정전되면 저장하지 않은 작업이 사라짐 | 데이터가 RAM에만 있었음 | 저장 장치에 저장합니다 |
| 클록이 빠른 컴퓨터는 모든 프로그램을 더 빨리 실행한다고 생각함 | 데이터를 기다리는 시간을 무시함 | 캐시, 메모리, 저장 장치 접근도 함께 살핍니다 |
| 한 프로세스에서 바꾼 값이 다른 프로세스에도 보일 것이라 기대함 | 프로세스의 메모리는 분리되어 있음 | 파일이나 출력처럼 명시적으로 데이터를 넘깁니다 |

## 요약

- 단순한 모델에서 CPU는 명령어를 하나씩 인출하고 해독하고 실행합니다.
- 메모리는 실행 중인 프로그램과 데이터를 담고, 저장 장치는 전원 없이도 데이터를 보관합니다.
- 메모리 계층은 속도와 크기를 맞바꿉니다. 접근에 지역성이 있으면 캐시가 도움이 됩니다.
- 프로세스는 자기만의 메모리를 보는 실행 중인 프로그램입니다.
- 운영체제는 프로세스들이 하드웨어를 나누어 쓰게 하고 서로 번갈아 실행합니다.

## 연습 문제

1. ★ 레지스터, 캐시, RAM, SSD 중에서 전원이 꺼져도 내용을 보관하는 것은 무엇입니까? 프로그램과 프로세스의 차이를 설명하십시오.
2. ★★ `toy_cpu.py`의 0번 주소 명령어를 `("LOAD", 6)`으로 바꾸십시오. `memory[7]` 값을 예상한 뒤 프로그램을 실행하십시오.
3. ★★ 캐시는 5 ns, 메모리는 100 ns가 걸립니다. $h = 0.8$ 일 때 평균 접근 시간은 얼마입니까? 항상 메모리를 쓸 때보다 몇 배 빠릅니까?
4. ★★★ 장난감 CPU에 `SUB` 명령어(레지스터에서 주소의 값을 빼기)를 추가하십시오. 22 − 20을 7번 주소에 저장하는 프로그램을 작성하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

SSD만 내용을 보관합니다. 프로그램은 저장 장치에 보관된 명령어의 모음이고, 프로세스는 메모리에 데이터와 현재 상태를 가진 채 실행 중인 프로그램입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

레지스터에 먼저 22가 들어가고 여기에 22를 더하므로 `memory[7]`은 44입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

0.8 × 5 + 0.2 × 100 = 4 + 20 = 24 ns입니다. 100 ns와 비교하면 약 4.2배 빠릅니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

다른 `elif` 분기 옆에 다음 줄을 추가합니다.

```text
    elif operation == "SUB":
        register = register - memory[address]
```

그런 다음 0번 주소에 `("LOAD", 6)`, 1번 주소에 `("SUB", 5)`를 두고 `("STORE", 7)`은 그대로 둡니다. 프로그램이 끝나면 `memory[7] = 2`입니다.

</details>

## 참고 문헌

- Arpaci-Dusseau, R. H., and Arpaci-Dusseau, A. C. (n.d.). *Operating systems: Three easy pieces*, version 1.10. https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf · https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261202095958/https://pages.cs.wisc.edu/~remzi/OSTEP/intro.pdf) · [archived copy](https://web.archive.org/web/20261207143644/https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf)
  - Supports: DRAM의 휘발성(2장 2.4절), 실행 중인 프로그램으로서의 프로세스, 시분할, 프로세스 상태(4장 도입부, 4.1절, 4.4절).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: 폰 노이만 구조와 명령어 주기(5.2절), 메모리 계층과 저장 장치 및 지연 시간과 크기 수치(11.1절, 11.2절 표 1과 2), 지역성(11.3절), 운영체제(13장 도입부)와 프로세스(13.2절).

## 관련 장

- [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)
- [01-02 수의 표현](02-number-representation.md)
- [01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md)
- [01-04 메모리와 대역폭](04-memory-and-bandwidth.md)

← 00-05 이 책을 사용하는 방법 · [01부](README.md) · [01-02 수의 표현 →](02-number-representation.md)
