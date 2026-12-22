# 텐서

**한국어** · [English](../../en/03-mathematics/04-tensors.md)

[← 03-03 행렬 분해](03-matrix-decompositions.md) · [03부](README.md) · [03-05 도함수와 기울기 →](05-derivatives-and-gradients.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 배열의 차수와 모양을 말하고 원소의 수 세기
- 원소와 슬라이스를 골라내고, 고른 축(axis, 배열의 한 방향)을 따라 합하기
- 첨자를 공유하는 두 배열의 축약 계산하기
- 자주 쓰는 연산을 einsum 표기로 읽고 쓰기
- 모양 바꾸기(reshape)와 전치의 차이 말하기

## 선수 지식

- [03-02 벡터와 행렬](02-vectors-and-matrices.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 30분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다.

## 시작하기 전에

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 준비 절차를 따릅니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

흑백 사진은 밝기 값의 표, 곧 높이와 너비를 가진 행렬입니다. 컬러 사진에는 빨강, 초록, 파랑의 표가 하나씩, 모두 세 장 있습니다. 컬러 사진 32장을 묶으면 "몇 번째 사진인가"라는 방향이 하나 더 생깁니다.

방향이 몇 개든 표 전체를 부를 이름이 필요합니다. 머신러닝(machine learning, ML)에서 그 이름이 **텐서**(tensor)입니다. 수 하나, 목록, 표, 표를 쌓은 것은 모두 텐서입니다. 신경망이 하는 일의 대부분은 텐서의 계산이며, 가장 흔한 실수는 어느 방향이 무엇인지 헷갈리는 것입니다.

## 핵심 용어

- 텐서(tensor)
- 차수(order)
- 축(axis)
- 축약(contraction)
- 아인슈타인 합 표기(Einstein summation notation, einsum)

## 개념과 정의

> **정의 (Definition): 텐서**
> **텐서**는 $N$개의 방향을 따라 수를 늘어놓은 배열입니다. 이 방향을 **축**, 수 $N$을 **차수**라고 합니다(Kolda and Bader, 2009, Sec. 2). **모양**(shape)은 축마다의 원소 수를 늘어놓은 것입니다(Harris et al., 2020).

| 차수 | 이름 | 모양의 예 | 원소의 수 |
|---|---|---|---|
| 0 | 스칼라 | $()$ | 1 |
| 1 | 벡터 | $(3)$ | 3 |
| 2 | 행렬 | $(2, 3)$ | 6 |
| 3 | 행렬을 쌓은 것 | $(2, 2, 3)$ | 12 |
| 4 | 컬러 사진 묶음 | $(32, 3, 28, 28)$ | 75264 |

원소의 수는 모양에 적힌 크기를 모두 곱한 값입니다. 03-01의 표기법에 따라 고차 텐서는 모양을 밝힌 굵은 대문자로 씁니다. 예를 들면 모양이 $(n, c, h, w)$인 $\mathbf{X}$이며, 차례로 예시, 색 채널, 높이, 너비입니다.

원소는 축마다 첨자를 하나씩 가집니다. 차수가 3이면 $X_{ijk}$입니다.

> **단순화 (Simplification):** 수학과 물리학의 텐서는 배열 그 이상이며, 좌표를 바꿀 때 수가 어떻게 변하는지에 대한 규칙이 있습니다. Kolda and Bader(2009, Sec. 1)가 이 차이를 언급합니다. 이 책의 텐서는 배열을 뜻합니다.

다른 말도 주의하십시오. 차수는 "차원의 수"라고도 하며, 비공식적으로 "랭크"라고 부르기도 합니다. 이 책에서 **랭크**는 03-03의 뜻으로만 쓰며, 축의 "차원"은 그 크기를 뜻합니다.

### 슬라이스와 축소

일부 첨자를 고정하고 나머지를 움직이면 **슬라이스**(slice)가 됩니다. 행렬에서 첫째 첨자를 고정하면 행입니다. 모양이 $(n, c, h, w)$인 $\mathbf{X}$에서 첫째 첨자를 고정하면 모양이 $(c, h, w)$인 사진 한 장입니다.

**축을 따라** 합하면 그 축이 없어집니다. 모양이 $(2, 2, 3)$인 $\mathbf{T}$를 첫째 축을 따라 합하면 모양이 $(2, 3)$이 됩니다.

$$
M_{jk} = \sum_{i=1}^{2} T_{ijk}
$$

말로 하면, 위치 $(j, k)$마다 그 자리에 있는 두 수를 더합니다. 축을 따른 평균은 이 합을 축의 크기로 나눈 값입니다.

## 수학적 기초

### 축약

**축약**은 첨자를 공유하는 두 텐서의 원소를 곱한 뒤, 그 첨자에 대해 더하는 것입니다. 모양이 $(m, q, p)$인 $\mathbf{A}$와 $(p, s)$인 $\mathbf{B}$에 대해 다음과 같습니다.

$$
C_{ijl} = \sum_{k=1}^{p} A_{ijk} B_{kl}
$$

말로 하면, 공유한 첨자 $k$는 없어지고 나머지 첨자는 남습니다. $\mathbf{C}$의 모양은 $(m, q, s)$입니다. 공유한 첨자의 두 크기는 같아야 합니다.

여러분은 이미 축약 두 가지를 알고 있습니다. 내적 $\sum_{j} a_j b_j$는 하나뿐인 첨자를 써서 스칼라를 남깁니다. 행렬 곱 $C_{ik} = \sum_{j} A_{ij} B_{jk}$는 $j$를 씁니다. Kolda and Bader(2009, Sec. 2.5)는 텐서의 한 축을 따라 행렬을 곱하는 연산을 설명합니다.

곱셈의 횟수는 식에 나오는 모든 첨자의 크기를 한 번씩 곱한 값입니다. 위 식에서는 $m \times q \times s \times p$입니다.

### einsum 표기

$\sum$을 여러 개 쓰면 길어집니다. 아인슈타인 합 규약은 $\sum$을 생략하고 반복되는 첨자에 대해 더합니다. 배열 라이브러리는 이 생각을 짧은 문자열로 만들었으며, 아인슈타인 합(Einstein summation)에서 따와 **einsum**이라고 합니다. NumPy의 `einsum`이 이 표기를 씁니다(NumPy Developers, 2025).

```text
ik , kj -> ij
│    │     └── 결과의 첨자
│    └──────── 둘째 입력의 첨자
└───────────── 첫째 입력의 첨자
```

화살표가 있는 형식의 규칙은 다음과 같습니다.

- 입력의 축마다 문자 하나를 주며, 같은 문자의 크기는 같아야 합니다
- 화살표 뒤에 있는 문자는 남깁니다
- 화살표 뒤에 없는 문자는 그 첨자에 대해 더합니다

| 문자열 | 뜻 | 기호로 |
|---|---|---|
| `i,i->` | 내적 | $\sum_i a_i b_i$ |
| `ij,j->i` | 행렬 곱하기 벡터 | $\sum_j A_{ij} x_j$ |
| `ik,kj->ij` | 행렬 곱하기 행렬 | $\sum_k A_{ik} B_{kj}$ |
| `ij->ji` | 전치 | $A_{ij}$를 $(j, i)$ 자리로 읽음 |
| `ij->j` | 첫째 축을 따른 합 | $\sum_i A_{ij}$ |
| `ij,ij->ij` | 원소별 곱 | $A_{ij} B_{ij}$ |
| `i,j->ij` | 외적(outer product) | $a_i b_j$ |
| `ii->` | 대각합(trace), 대각선의 합 | $\sum_i A_{ii}$ |

문자는 이름일 뿐입니다. 여기서는 읽기 쉽게 고른 것이며 정해진 뜻은 없습니다.

### 모양 바꾸기와 일렬 저장

컴퓨터는 원소를 긴 한 줄로 저장합니다. 흔히 쓰는 순서는 행 우선(row-major) 또는 C 순서라고 하며, **마지막** 첨자가 가장 빨리 바뀝니다. 라이브러리는 다른 순서를 쓸 수도 있습니다(Harris et al., 2020). 모양이 $(I, J, K)$이고 첨자를 0부터 세면 $(i, j, k)$의 위치는 다음과 같습니다.

$$
(iJ + j)K + k
$$

**모양 바꾸기**(reshape)는 이 긴 줄을 그대로 두고 다른 모양으로 끊어 읽습니다. **전치**는 축의 순서를 바꾸므로 긴 줄의 순서가 달라집니다. 둘 다 $(2, 3)$ 행렬을 $(3, 2)$ 행렬로 만들지만 결과는 다릅니다.

| 행이 $(1, 2, 3)$, $(4, 5, 6)$인 행렬에 대한 연산 | 결과의 행 |
|---|---|
| $(3, 2)$로 모양 바꾸기 | $(1, 2)$, $(3, 4)$, $(5, 6)$ |
| 전치 | $(1, 4)$, $(2, 5)$, $(3, 6)$ |

## 단계별 설명

$\mathbf{T}$는 모양이 $(2, 2, 3)$이며 두 행렬로 이루어집니다.

$$
T_{1} = \begin{bmatrix}
1 & 2 & 3 \\
4 & 5 & 6
\end{bmatrix}, \quad
T_{2} = \begin{bmatrix}
7 & 8 & 9 \\
10 & 11 & 12
\end{bmatrix}
$$

여기서 $T_1$은 첫째 첨자가 1인 슬라이스입니다.

**1. 원소 하나.** $T_{213}$은 둘째 행렬의 1행 3열이므로 9입니다. Python에서는 `T[1][0][2]`입니다.

**2. 첫째 축을 따른 합.** 두 행렬을 더합니다. 결과의 행은 $(8, 10, 12)$와 $(14, 16, 18)$입니다.

**3. 마지막 축을 따른 합.** 각 행 안에서 더합니다. 결과의 행은 $(6, 15)$와 $(24, 33)$입니다.

**4. 벡터와의 축약.** $\mathbf{w} = (1, 1, 2)^\top$를 잡고 $C_{ij} = \sum_{k} T_{ijk} w_k$를 계산합니다. 첫 행은 $1 + 2 + 2 \times 3 = 9$입니다. 네 행을 모두 계산하면 행이 $(9, 21)$, $(33, 45)$인 행렬이 됩니다. einsum 표기로는 `ijk,k->ij`입니다.

**5. 일렬 저장에서의 위치.** `T[1][0][2]`는 $(1 \times 2 + 0) \times 3 + 2 = 8$입니다. 일렬 목록 $1, 2, \ldots, 12$에서 0부터 세어 8번 위치의 값은 9입니다.

## 기본 원리부터 구현하기

아래 내용을 `tensors.py`로 저장합니다. 텐서는 중첩 리스트이고 스칼라는 그냥 수입니다. 함수 `einsum`은 세 가지 규칙을 그대로 따릅니다. 결과의 위치마다, 합할 문자의 모든 값을 반복합니다. `itertools.product`는 주어진 범위들의 모든 조합을 만듭니다.

```python
import itertools


def shape(t):
    if isinstance(t, list):
        return (len(t),) + shape(t[0])
    return ()  # 수에는 축이 없습니다


def flat_entry(index):
    return flat[index[0] * 2 + index[1]]  # 행의 길이는 2


def get(t, index):
    for i in index:
        t = t[i]
    return t


def build(sizes, value_at, index=()):
    if len(index) == len(sizes):
        return value_at(index)
    return [build(sizes, value_at, index + (i,))
            for i in range(sizes[len(index)])]


def einsum(spec, *tensors):
    inputs, output = spec.split("->")
    terms = inputs.split(",")
    sizes = {}  # 문자 -> 그 축의 크기
    for letters, t in zip(terms, tensors):
        assert len(letters) == len(shape(t))  # 축마다 문자 하나
        for letter, size in zip(letters, shape(t)):
            if sizes.setdefault(letter, size) != size:
                raise ValueError("size mismatch for " + letter)
    summed = [letter for letter in sizes if letter not in output]

    def entry(out_index):
        values = dict(zip(output, out_index))
        total = 0
        ranges = [range(sizes[letter]) for letter in summed]
        for inner in itertools.product(*ranges):
            values.update(zip(summed, inner))
            term = 1
            for letters, t in zip(terms, tensors):
                term = term * get(t, [values[letter] for letter in letters])
            total = total + term
        return total

    return build([sizes[letter] for letter in output], entry)


T = [[[1, 2, 3], [4, 5, 6]],
     [[7, 8, 9], [10, 11, 12]]]
w = [1, 1, 2]

print("shape", shape(T))
print("T[1][0][2]", T[1][0][2])
print("sum along first axis", einsum("ijk->jk", T))
print("sum along last axis", einsum("ijk->ij", T))
print("sum of everything", einsum("ijk->", T))
print("contraction with w", einsum("ijk,k->ij", T, w))

A = [[1, 2, 3], [4, 5, 6]]
B = [[1, 0], [0, 1], [1, 1]]
print("matrix product", einsum("ik,kj->ij", A, B))
print("transpose", einsum("ij->ji", A))
print("outer product", einsum("i,j->ij", [1, 2], [3, 4, 5]))
print("trace", einsum("ii->", [[1, 2], [3, 4]]))

# 같은 수를 긴 한 줄로 놓고 다른 모양으로 끊습니다
flat = [value for row in A for value in row]
print("flat", flat)
print("reshaped to (3, 2)", build((3, 2), flat_entry))

position = (1 * 2 + 0) * 3 + 2
flat_T = [value for matrix in T for row in matrix for value in row]
print("position", position, "value", flat_T[position])

try:
    einsum("ik,kj->ij", A, A)
except ValueError as error:
    print("error:", error)
```

**예상 출력**

```text
shape (2, 2, 3)
T[1][0][2] 9
sum along first axis [[8, 10, 12], [14, 16, 18]]
sum along last axis [[6, 15], [24, 33]]
sum of everything 78
contraction with w [[9, 21], [33, 45]]
matrix product [[4, 5], [10, 11]]
transpose [[1, 4], [2, 5], [3, 6]]
outer product [[3, 4, 5], [6, 8, 10]]
trace 5
flat [1, 2, 3, 4, 5, 6]
reshaped to (3, 2) [[1, 2], [3, 4], [5, 6]]
position 8 value 9
error: size mismatch for k
```

이 프로그램에는 [02-02 파이썬 자료 구조](../02-programming/02-python-data-structures.md)에서 다루지 않은 Python 문법이 있습니다.

| 코드 | 뜻 |
|---|---|
| `shape`와 `build`가 자기 자신을 호출함 | 호출마다 축 하나를 처리하고 나머지는 다음 호출에 맡김 |
| `*tensors` | 입력을 몇 개든 받아 튜플 하나로 모음 |
| `(len(t),) + shape(t[0])` | 튜플 두 개를 이어 붙임 |
| `einsum` 안의 `def entry(out_index):` | 함수 안에서 정의한 함수는 바깥 함수의 변수를 쓸 수 있음 |
| `build(sizes, entry)` | 함수를 다른 함수에 넘기면 그 함수가 대신 호출함 |
| `dict(zip(output, out_index))` | 결과의 문자마다 첨자를 대응시킨 표 |
| `itertools.product(*ranges)` | `*`는 리스트의 항목을 하나씩 따로 인자로 넘김 |
| `sizes.setdefault(letter, size)` | 문자의 저장된 크기를 돌려주며, 없으면 `size`를 먼저 저장함 |
| `raise ValueError(...)` | 오류 메시지를 내며 멈춤 |
| `try:`와 `except ValueError as error:` | 들여 쓴 줄에서 이 오류가 나면 멈추지 않고 `except` 아래를 실행함 |

이 함수는 학습용입니다. 라이브러리는 같은 결과를 훨씬 빠르게 계산합니다. 그런 라이브러리 하나를 02-05 NumPy 배열에서 소개합니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 결과의 모양이 틀림 | 다른 축을 따라 합함 | 앞뒤의 모양을 써 봅니다. 합한 축은 없어집니다 |
| 사진의 행과 열이 뒤섞임 | 전치해야 할 곳에서 reshape를 씀 | 전치는 축의 순서를 바꾸고, reshape는 일렬 목록을 끊어 읽을 뿐입니다 |
| einsum에서 "size mismatch" 발생 | 크기가 다른 두 축에 같은 문자를 줌 | 관계없는 축에는 다른 문자를 씁니다 |
| 남아야 할 축이 더해짐 | 화살표 뒤에 문자가 빠짐 | 남길 문자는 모두 화살표 뒤에 씁니다 |
| 차수와 랭크를 혼동함 | 둘 다 "랭크"라고 부르는 곳이 있음 | 차수는 축의 수이고, 03-03의 랭크는 독립인 열의 수입니다 |
| $(n, c, h, w)$ 데이터를 $(n, h, w, c)$로 읽음 | 도구마다 축의 순서가 다름 | 모양 옆에 축의 뜻을 적습니다 |

## 요약

- 이 책에서 텐서는 축이 몇 개든 있을 수 있는 배열입니다. 차수는 축의 수, 모양은 축의 크기 목록입니다.
- 축을 따라 합하면 그 축이 없어집니다.
- 축약은 공유한 첨자를 따라 곱해 더한 뒤 그 첨자를 없앱니다. 내적과 행렬 곱이 그 예입니다.
- einsum 표기에서는 화살표 뒤의 문자를 남기고 나머지는 모두 더합니다.
- reshape는 원소의 일렬 순서를 유지하고, 전치는 바꿉니다.

## 연습 문제

1. ★ $\mathbf{X}$의 모양은 $(4, 3, 32, 32)$입니다. 차수와 원소의 수, 예시 하나의 모양은 무엇입니까?
2. ★ 모양이 같은 두 행렬에 대한 `ij,ij->i`는 어떤 연산입니까?
3. ★★ $\mathbf{A}$의 모양은 $(2, 3, 4)$, $\mathbf{B}$의 모양은 $(4, 5)$입니다. `ijk,kl->ijl`의 결과 모양과 곱셈 횟수를 구하십시오.
4. ★★ 행렬의 행마다의 합, 행렬의 모든 원소의 제곱합, $\mathbf{x}^\top \mathbf{A} \mathbf{x}$를 각각 einsum 문자열로 쓰십시오.
5. ★★ $\mathbf{X}$의 모양은 $(n, c, h, w)$입니다. 사진마다 채널별 평균 밝기를 구하려고 합니다. 결과의 모양은 무엇이며, 필요한 합을 계산하는 einsum 문자열은 무엇입니까?
6. ★★★ 모양이 $(n, c, h, w)$이고 첨자를 0부터 셀 때 $(i, j, k, l)$의 일렬 위치를 쓰십시오. 그런 다음 `tensors.py`에서 `A`를 $(3, 2)$로 reshape한 것과 전치한 것이 다른지 확인하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

차수는 4입니다. 원소의 수는 $4 \times 3 \times 32 \times 32 = 12288$입니다. 예시 하나의 모양은 $(3, 32, 32)$입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

첫째 행렬의 각 행과 둘째 행렬의 같은 행의 내적 $\sum_j A_{ij} B_{ij}$입니다. 결과는 벡터입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

모양은 $(2, 3, 5)$입니다. 첨자의 크기가 2, 3, 4, 5이므로 곱셈은 $2 \times 3 \times 4 \times 5 = 120$번입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

행마다의 합은 `ij->i`, 제곱합은 `ij,ij->`, $\mathbf{x}^\top \mathbf{A} \mathbf{x}$는 `i,ij,j->`입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

결과의 모양은 $(n, c)$입니다. 문자열 `nchw->nc`는 높이와 너비에 대해 더합니다. 각 원소를 $h \times w$로 나누면 평균이 됩니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

위치는 $((ic + j)h + k)w + l$입니다. `tensors.py`의 끝에 다음 줄을 추가합니다.

<!-- ci: continues -->
```python
reshaped = build((3, 2), flat_entry)
transposed = einsum("ij->ji", A)
print(reshaped)
print(transposed)
print(reshaped == transposed)
```

**예상 출력**

```text
[[1, 2], [3, 4], [5, 6]]
[[1, 4], [2, 5], [3, 6]]
False
```

</details>

## 참고 문헌

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://arxiv.org/abs/2006.10256
  - Supports: 배열의 모양과 축, 행 우선 또는 열 우선 저장 순서("NumPy arrays" 절).
- Kolda, T. G., and Bader, B. W. (2009). Tensor decompositions and applications. *SIAM Review*, 51(3), 455–500. https://doi.org/10.1137/07070111X · https://www.kolda.net/publication/TensorReview.pdf
  - Supports: 다차원 배열로서의 텐서와 물리학의 텐서와의 차이(Sec. 1), 차수(Sec. 2), 한 축을 따른 텐서와 행렬의 곱(Sec. 2.5).
- NumPy Developers. (2025). *numpy.einsum* (NumPy 2.4 manual). https://numpy.org/doc/2.4/reference/generated/numpy.einsum.html (접속일 2026-12-22; [보존 사본](https://web.archive.org/web/20261102183234/https://numpy.org/doc/2.4/reference/generated/numpy.einsum.html))
  - Supports: 결과를 명시하는 첨자 문자열과, 어떤 문자에 대해 더하는지.

## 관련 장

- [03-02 벡터와 행렬](02-vectors-and-matrices.md)
- [03-03 행렬 분해](03-matrix-decompositions.md)
- 02-05 NumPy 배열

[← 03-03 행렬 분해](03-matrix-decompositions.md) · [03부](README.md) · [03-05 도함수와 기울기 →](05-derivatives-and-gradients.md)
