# 벡터와 행렬

**한국어** · [English](../../en/03-mathematics/02-vectors-and-matrices.md)

[← 03-01 표기법과 함수](01-notation-and-functions.md) · [03부](README.md) · [03-03 행렬 분해 →](03-matrix-decompositions.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 벡터를 더하고 수를 곱하며, 둘 다 평면 위의 그림으로 떠올리기
- 내적, 노름, 거리, 두 벡터 사이의 각을 계산하기
- 행렬의 모양을 말하고 원소, 행, 열 하나를 골라내기
- 모양이 맞는지 확인한 다음 행렬에 벡터와 행렬을 곱하기
- 작은 행렬이 평면의 점을 어떻게 옮기는지 설명하기

## 선수 지식

- [02-02 파이썬 자료 구조](../02-programming/02-python-data-structures.md)(리스트 안의 리스트)
- [03-01 표기법과 함수](01-notation-and-functions.md)

코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)의 준비 절차를 따릅니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 35분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.10 이상이 필요합니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

수 하나에는 키처럼 사실 하나를 담을 수 있습니다. 대부분의 대상은 여러 사실을 한꺼번에 필요로 합니다. 집을 면적, 방의 수, 지은 지 몇 년인지로 설명하면 수 세 개의 목록이 됩니다. 이 목록이 **벡터**입니다.

여러 집을 위아래로 늘어놓으면 집마다 한 행, 사실마다 한 열인 표가 됩니다. 이 표가 **행렬**입니다.

벡터에는 그림도 있습니다. 쌍 $(3, 4)$는 원점에서 오른쪽으로 3칸, 위로 4칸 가는 화살표입니다. 그림이 있으면 계산에 말을 붙일 수 있습니다. 화살표는 얼마나 깁니까? 두 화살표는 같은 쪽을 가리킵니까? 행렬이 작용하면 모든 화살표는 어떻게 됩니까?

## 핵심 용어

- 스칼라(scalar)
- 벡터(vector)
- 행렬(matrix)
- 전치(transpose)
- 내적(dot product)
- 노름(norm)
- 행렬 곱셈(matrix multiplication)

## 개념과 정의

### 벡터

> **정의 (Definition): 벡터**
> 성분이 $d$개인 벡터는 실수 $d$개를 순서대로 늘어놓은 것입니다. 이런 벡터 전체의 집합이 $\mathbb{R}^d$입니다. 이 책에서 벡터는 기본적으로 열벡터입니다.

$$
\mathbf{x} = \begin{bmatrix}
x_1 \\
x_2 \\
\vdots \\
x_d
\end{bmatrix} \in \mathbb{R}^d
$$

말로 하면, $\mathbf{x}$는 수 $d$개를 세로로 쓴 것이고 $x_j$는 그중 $j$번째입니다. 수 하나는 **스칼라**라고 합니다.

**전치** 기호 $\top$는 열을 행으로 바꿉니다. 지면을 아끼려고 열벡터를 $(3, 4)^\top$처럼 씁니다.

> **단순화 (Simplification):** 수학에서는 벡터를 더 일반적으로, 정해진 규칙에 따라 더하고 늘일 수 있는 대상으로 정의합니다(Deisenroth et al., 2020, Sec. 2.4). 이 장에는 실수의 목록이면 충분합니다.

**덧셈**은 성분끼리 하며, 크기가 같은 두 벡터에서만 할 수 있습니다. **스칼라 곱**은 모든 성분에 수를 곱합니다.

$$
\mathbf{a} = (3, 4)^\top, \quad \mathbf{b} = (4, 3)^\top, \quad \mathbf{a} + \mathbf{b} = (7, 7)^\top, \quad 2\mathbf{a} = (6, 8)^\top
$$

그림에서 덧셈은 $\mathbf{a}$를 따라 간 다음 $\mathbf{b}$를 따라 가는 것입니다. 2를 곱하면 방향은 그대로이고 길이가 두 배가 됩니다. $-1$을 곱하면 방향이 반대가 됩니다.

### 노름: 벡터의 길이

> **정의 (Definition): 유클리드 노름**
> $\mathbf{x} \in \mathbb{R}^d$의 유클리드 노름은 $\lVert \mathbf{x} \rVert_2 = \sqrt{x_1^2 + x_2^2 + \cdots + x_d^2}$입니다. 화살표의 길이입니다(Deisenroth et al., 2020, Sec. 3.1).

$\mathbf{a} = (3, 4)^\top$의 노름은 $\sqrt{9 + 16} = 5$입니다. 피타고라스 정리입니다.

**노름**은 세 가지 규칙을 따르는 길이 측정 방법입니다. 영벡터만 길이가 0이고, 벡터에 $c$를 곱하면 길이는 $c$의 절댓값 배가 되며, 합의 길이는 길이의 합보다 크지 않습니다(Deisenroth et al., 2020, Sec. 3.1). 또 하나 흔히 쓰는 것은 절댓값을 더하는 $L_1$ 노름(맨해튼 노름)입니다.

$$
\lVert \mathbf{x} \rVert_1 = \sum_{j=1}^{d} \lvert x_j \rvert
$$

$\mathbf{a}$의 $L_1$ 노름은 7입니다. 구획이 네모난 도시에서 걸어가는 거리입니다. 아래 첨자가 없는 $\lVert \mathbf{x} \rVert$는 유클리드 노름입니다.

두 점 사이의 **거리**는 두 벡터의 차의 노름 $\lVert \mathbf{a} - \mathbf{b} \rVert$입니다.

### 내적: 두 벡터 방향의 일치 정도

> **정의 (Definition): 내적**
> $\mathbf{a}, \mathbf{b} \in \mathbb{R}^d$의 내적은 수 $\mathbf{a}^\top \mathbf{b} = \sum_{j=1}^{d} a_j b_j$입니다(Deisenroth et al., 2020, Sec. 3.2).

같은 자리의 성분끼리 곱해서 더합니다. 두 가지 사실이 내적을 기하와 이어 줍니다.

- $\mathbf{x}^\top \mathbf{x} = \lVert \mathbf{x} \rVert^2$입니다.
- 영벡터가 아닌 두 벡터 사이의 각이 $\omega$이면 다음이 성립합니다(Deisenroth et al., 2020, Sec. 3.4).

$$
\cos \omega = \frac{\mathbf{a}^\top \mathbf{b}}{\lVert \mathbf{a} \rVert \lVert \mathbf{b} \rVert}
$$

말로 하면, 내적을 두 길이로 나눈 값이 각의 코사인입니다. 양수면 두 화살표가 대체로 같은 쪽을, 음수면 대체로 반대쪽을 가리킵니다. 0이면 서로 직각이며, 이때 두 벡터는 **직교**한다고 합니다.

### 행렬

> **정의 (Definition): 행렬**
> 행렬 $\mathbf{A} \in \mathbb{R}^{m \times p}$는 행이 $m$개, 열이 $p$개인 실수의 직사각형 표입니다. 그 **모양**(shape)은 $(m, p)$입니다. $i$행 $j$열의 원소는 $A_{ij}$입니다(Deisenroth et al., 2020, Sec. 2.2).

$$
\mathbf{A} = \begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}
$$

이 행렬의 모양은 $(3, 2)$이고 $A_{32} = 6$입니다. 행이 먼저, 열이 다음입니다.

성분이 $d$개인 벡터는 행이 $d$개, 열이 1개인 행렬입니다. **전치** $\mathbf{A}^\top$는 행과 열을 맞바꿉니다.

$$
(\mathbf{A}^\top)_{ij} = A_{ji}, \quad
\mathbf{A}^\top = \begin{bmatrix}
1 & 3 & 5 \\
2 & 4 & 6
\end{bmatrix}
$$

모양이 같은 행렬은 원소끼리 더하고, 스칼라를 곱하면 모든 원소에 곱합니다.

**원소별 곱** $\mathbf{A} \odot \mathbf{B}$는 모양이 같은 두 행렬의 같은 자리 원소끼리 곱합니다. 아래의 행렬 곱셈과는 **다릅니다**.

## 수학적 기초

### 행렬과 벡터의 곱

$\mathbf{A}$의 모양이 $(m, p)$이고 $\mathbf{x}$의 성분이 $p$개이면, $\mathbf{A}\mathbf{x}$의 성분은 $m$개입니다.

$$
(\mathbf{A}\mathbf{x})_i = \sum_{j=1}^{p} A_{ij} x_j
$$

말로 하면, 결과의 $i$번째 성분은 $\mathbf{A}$의 $i$행과 $\mathbf{x}$의 내적입니다.

같은 계산을 다르게 읽을 수도 있습니다. $\mathbf{A}\mathbf{x}$는 $\mathbf{A}$의 **열**을 $\mathbf{x}$의 성분만큼씩 섞은 것입니다.

$$
\begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}
\begin{bmatrix}
10 \\
1
\end{bmatrix} =
10 \begin{bmatrix}
1 \\
3 \\
5
\end{bmatrix} +
1 \begin{bmatrix}
2 \\
4 \\
6
\end{bmatrix} =
\begin{bmatrix}
12 \\
34 \\
56
\end{bmatrix}
$$

### 행렬과 행렬의 곱

모양이 $(m, p)$인 $\mathbf{A}$와 $(p, q)$인 $\mathbf{B}$의 곱 $\mathbf{C} = \mathbf{A}\mathbf{B}$는 모양이 $(m, q)$입니다(Deisenroth et al., 2020, Sec. 2.2.1).

$$
C_{ik} = \sum_{j=1}^{p} A_{ij} B_{jk}
$$

말로 하면, $i$행 $k$열의 원소는 $\mathbf{A}$의 $i$행과 $\mathbf{B}$의 $k$열의 내적입니다.

모양 규칙은 소리 내어 말해 두면 좋습니다. $(m, p)$ 곱하기 $(p, q)$는 $(m, q)$입니다. 안쪽의 두 크기는 같아야 하고, 바깥쪽 크기가 남습니다.

행렬 곱셈은 묶는 순서를 바꿀 수 있어 $(\mathbf{A}\mathbf{B})\mathbf{C} = \mathbf{A}(\mathbf{B}\mathbf{C})$이지만, 곱하는 순서는 바꿀 수 없습니다. 일반적으로 $\mathbf{A}\mathbf{B} \neq \mathbf{B}\mathbf{A}$입니다. 또 $(\mathbf{A}\mathbf{B})^\top = \mathbf{B}^\top \mathbf{A}^\top$입니다. 모양이 $(d, d)$인 정사각 행렬로 대각선이 1이고 나머지가 0인 **단위행렬** $\mathbf{I}$는 아무것도 바꾸지 않습니다. $\mathbf{I}\mathbf{x} = \mathbf{x}$입니다(Deisenroth et al., 2020, Sec. 2.2).

### 행렬로 나타낸 데이터

특성이 $d$개인 예시가 $n$개 있으면 데이터 행렬 $\mathbf{X}$의 모양은 $(n, d)$입니다. 예시 $\mathbf{x}^{(i)}$는 열벡터이므로 $\mathbf{X}$의 $i$행은 $(\mathbf{x}^{(i)})^\top$입니다. 그러면 가중치 벡터 $\mathbf{w} \in \mathbb{R}^d$에 대해

$$
\hat{\mathbf{y}} = \mathbf{X}\mathbf{w}
$$

는 예시마다 하나씩, 성분이 $n$개입니다. $\hat{y}^{(i)} = (\mathbf{x}^{(i)})^\top \mathbf{w}$입니다. 표기 한 줄로 모든 예시의 점수를 한꺼번에 계산합니다. 05-02 선형 회귀의 선형 모델이 여기서 출발합니다.

### 행렬이 평면에 하는 일

모양이 $(2, 2)$인 행렬은 $\mathbb{R}^2$에서 $\mathbb{R}^2$로 가는 함수입니다. 점 $\mathbf{x}$를 점 $\mathbf{A}\mathbf{x}$로 보냅니다. 이 함수는 **선형**입니다. $\mathbf{A}(\mathbf{x} + \mathbf{y}) = \mathbf{A}\mathbf{x} + \mathbf{A}\mathbf{y}$이고 $\mathbf{A}(c\mathbf{x}) = c\mathbf{A}\mathbf{x}$입니다(Deisenroth et al., 2020, Sec. 2.7).

$$
\mathbf{S} = \begin{bmatrix}
2 & 0 \\
0 & 1
\end{bmatrix}, \quad
\mathbf{R} = \begin{bmatrix}
0 & -1 \\
1 & 0
\end{bmatrix}, \quad
\mathbf{M} = \begin{bmatrix}
1 & 0 \\
0 & -1
\end{bmatrix}
$$


| 행렬 | $(x_1, x_2)^\top$에 대한 결과 | 그림 |
|---|---|---|
| $\mathbf{S}$ | $(2x_1, x_2)^\top$ | 옆으로 늘이기 |
| $\mathbf{R}$ | $(-x_2, x_1)^\top$ | 반시계 방향으로 90도 돌리기 |
| $\mathbf{M}$ | $(x_1, -x_2)^\top$ | 가로축에 대해 뒤집기 |

일반적인 회전은 Deisenroth et al.(2020, Sec. 3.9)에서 다룹니다.

$\mathbf{A}$의 열은 두 단위 화살표 $(1, 0)^\top$과 $(0, 1)^\top$이 어디로 가는지 알려 줍니다. $\mathbf{B}$를 먼저, 그다음 $\mathbf{A}$를 적용하는 것은 행렬 $\mathbf{A}\mathbf{B}$ 하나를 적용하는 것과 같습니다. 03-01의 합성처럼 오른쪽 행렬이 먼저 작용합니다.

## 단계별 설명

**1. 벡터.** $\mathbf{a} = (3, 4)^\top$, $\mathbf{b} = (4, 3)^\top$을 사용합니다.

- $\mathbf{a}^\top \mathbf{b} = 3 \times 4 + 4 \times 3 = 24$입니다.
- $\lVert \mathbf{a} \rVert = 5$, $\lVert \mathbf{b} \rVert = 5$입니다.
- $\cos \omega = 24 / 25 = 0.96$이므로 두 화살표는 거의 같은 쪽을 가리키며, $\omega$는 약 16도입니다.
- $\mathbf{a} - \mathbf{b} = (-1, 1)^\top$이므로 거리는 $\sqrt{2} \approx 1.41$입니다.

**2. 행렬의 곱.** 다음 두 행렬을 사용합니다.

$$
\mathbf{A} = \begin{bmatrix}
1 & 2 \\
3 & 4 \\
5 & 6
\end{bmatrix}, \quad
\mathbf{B} = \begin{bmatrix}
1 & 0 \\
1 & 1
\end{bmatrix}
$$

모양은 $(3, 2)$ 곱하기 $(2, 2)$이므로 $(3, 2)$입니다.

| 원소 | $\mathbf{A}$의 행 · $\mathbf{B}$의 열 | 값 |
|---|---|---|
| $C_{11}$ | $1 \times 1 + 2 \times 1$ | 3 |
| $C_{12}$ | $1 \times 0 + 2 \times 1$ | 2 |
| $C_{21}$ | $3 \times 1 + 4 \times 1$ | 7 |
| $C_{22}$ | $3 \times 0 + 4 \times 1$ | 4 |
| $C_{31}$ | $5 \times 1 + 6 \times 1$ | 11 |
| $C_{32}$ | $5 \times 0 + 6 \times 1$ | 6 |

$$
\mathbf{A}\mathbf{B} = \begin{bmatrix}
3 & 2 \\
7 & 4 \\
11 & 6
\end{bmatrix}
$$

순서를 바꾼 곱 $\mathbf{B}\mathbf{A}$는 없습니다. $(2, 2)$ 곱하기 $(3, 2)$는 안쪽 크기가 2와 3이기 때문입니다.

## 기본 원리부터 구현하기

아래 내용을 `vectors.py`로 저장합니다. 벡터는 리스트이고, 행렬은 행을 담은 리스트입니다.

수식은 1부터 세고 Python은 0부터 세므로, 원소 $A_{ij}$는 `A[i - 1][j - 1]`입니다. 예를 들어 $A_{32} = 6$은 `A[2][1]`입니다.

`zip(u, v)`는 반복문에 두 리스트의 항목을 하나씩 짝지어 넘겨줍니다. `range(n)`은 0부터 `n - 1`까지의 수입니다. `math.sqrt`, `math.acos`, `math.degrees`는 각각 제곱근을 구하고, 코사인에서 각을 구하고, 라디안을 도(degree)로 바꿉니다.

```python
import math

a = [3.0, 4.0]
b = [4.0, 3.0]


def dot(u, v):
    assert len(u) == len(v)  # 크기가 같아야 합니다
    total = 0.0
    for u_j, v_j in zip(u, v):  # zip은 두 리스트를 나란히 훑습니다
        total = total + u_j * v_j
    return total


def norm(u):
    return math.sqrt(dot(u, u))


def column(matrix, k):  # k는 0부터 셉니다
    entries = []
    for row in matrix:
        entries.append(row[k])
    return entries


def matvec(matrix, x):
    result = []
    for row in matrix:
        result.append(dot(row, x))
    return result


def matmul(left, right):
    result = []
    for row in left:
        new_row = []
        for k in range(len(right[0])):  # k = 0, 1, ... 열마다 하나씩
            new_row.append(dot(row, column(right, k)))
        result.append(new_row)
    return result


difference = []
for a_j, b_j in zip(a, b):
    difference.append(a_j - b_j)
cosine = dot(a, b) / (norm(a) * norm(b))
print("dot", dot(a, b))
print("norms", norm(a), norm(b))
print("cosine", round(cosine, 4))
# math.acos는 라디안을 돌려줍니다
print("angle in degrees", round(math.degrees(math.acos(cosine)), 2))
print("distance", round(norm(difference), 4))

A = [[1.0, 2.0], [3.0, 4.0], [5.0, 6.0]]
B = [[1.0, 0.0], [1.0, 1.0]]
print("Ax", matvec(A, [10.0, 1.0]))
print("AB", matmul(A, B))

turn = [[0.0, -1.0], [1.0, 0.0]]  # 반시계 방향 90도
print("turned", matvec(turn, a))
print("turned twice", matvec(matmul(turn, turn), a))
```

**예상 출력**

```text
dot 24.0
norms 5.0 5.0
cosine 0.96
angle in degrees 16.26
distance 1.4142
Ax [12.0, 34.0, 56.0]
AB [[3.0, 2.0], [7.0, 4.0], [11.0, 6.0]]
turned [-4.0, 3.0]
turned twice [-3.0, -4.0]
```

실제 프로젝트에서는 훨씬 빠른 NumPy 같은 라이브러리를 씁니다. NumPy는 02-05 NumPy 배열에서 다룹니다. 여기의 반복문은 라이브러리가 무엇을 계산하는지 보여 줍니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| "모양이 맞지 않음" | 곱의 안쪽 크기가 다름 | 두 모양을 나란히 써 봅니다. 전치를 하거나 순서를 바꿔야 할 수 있습니다 |
| $\mathbf{A}\mathbf{B}$를 원소끼리 곱해 계산함 | $\odot$와 혼동함 | 행과 열을 곱합니다 |
| $A_{ij}$를 $i$열 $j$행으로 읽음 | 첨자의 순서 | 행이 먼저, 열이 다음입니다 |
| $\lVert \mathbf{x} \rVert$의 답으로 제곱의 합을 냄 | 제곱근을 빠뜨림 | 제곱의 합은 $\lVert \mathbf{x} \rVert^2$입니다 |
| 내적이 크니 "아주 비슷하다"고 읽음 | 내적은 길이가 길어도 커짐 | 방향은 코사인으로 비교합니다 |
| 코사인 계산에서 0으로 나눔 | 한 벡터가 영벡터 | 영벡터에는 각이 정의되지 않습니다 |

## 요약

- 벡터는 수를 순서대로 늘어놓은 것이며 화살표로 그립니다. 행렬은 모양이 (행, 열)인 표입니다.
- 노름은 길이를 잽니다. 내적은 같은 자리의 성분을 곱해 더한 것이며, 노름과 함께 각을 알려 줍니다.
- 행렬 곱의 각 원소는 행과 열의 내적입니다. $(m, p)$ 곱하기 $(p, q)$는 $(m, q)$입니다.
- 순서가 중요합니다. 일반적으로 $\mathbf{A}\mathbf{B} \neq \mathbf{B}\mathbf{A}$입니다.
- 행렬은 점을 옮기는 선형 함수이기도 합니다. 열은 단위 화살표가 가는 곳을 보여 줍니다.
- 데이터는 모양이 $(n, d)$인 행렬이며, $\mathbf{X}\mathbf{w}$는 모든 예시의 점수를 한꺼번에 계산합니다.

## 연습 문제

1. ★ $\mathbf{u} = (1, -2, 2)^\top$에 대해 $2\mathbf{u}$, $\lVert \mathbf{u} \rVert_1$, $\lVert \mathbf{u} \rVert_2$를 구하십시오.
2. ★ 행렬 $\mathbf{A}$의 모양은 $(4, 3)$, $\mathbf{B}$의 모양은 $(3, 5)$입니다. $\mathbf{A}\mathbf{B}$의 모양은 무엇입니까? $\mathbf{B}^\top \mathbf{A}^\top$의 모양은 무엇입니까? $\mathbf{B}\mathbf{A}$는 있습니까?
3. ★★ $(2, 1)^\top$과 $(-1, 2)^\top$은 직교합니까? 두 점 사이의 거리를 계산하십시오.
4. ★★ 아래 행렬에 대해 $\mathbf{P}\mathbf{Q}$와 $\mathbf{Q}\mathbf{P}$를 계산하십시오. 무엇을 알 수 있습니까?

$$
\mathbf{P} = \begin{bmatrix}
1 & 1 \\
0 & 1
\end{bmatrix}, \quad
\mathbf{Q} = \begin{bmatrix}
1 & 0 \\
1 & 1
\end{bmatrix}
$$

5. ★★ 특성이 두 개인 예시 세 개가 $(1, 2)^\top$, $(0, 1)^\top$, $(3, 0)^\top$입니다. $\mathbf{X}$를 쓰고 $\mathbf{w} = (2, -1)^\top$에 대해 $\mathbf{X}\mathbf{w}$를 계산하십시오. 원소 $X_{31}$은 무엇이며, `X`가 행을 담은 리스트라면 Python에서 어떻게 씁니까?
6. ★★★ 점을 먼저 가로축에 대해 뒤집은 다음 반시계 방향으로 90도 돌리는 행렬을 구하십시오. 이 행렬은 $(3, 4)^\top$을 어디로 보냅니까? `vectors.py`를 고쳐서 답을 확인하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

$2\mathbf{u} = (2, -4, 4)^\top$입니다. $L_1$ 노름은 $1 + 2 + 2 = 5$입니다. 유클리드 노름은 $\sqrt{1 + 4 + 4} = 3$입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$\mathbf{A}\mathbf{B}$의 모양은 $(4, 5)$입니다. $\mathbf{B}^\top \mathbf{A}^\top$의 모양은 $(5, 4)$이며, $\mathbf{A}\mathbf{B}$의 전치입니다. $\mathbf{B}\mathbf{A}$는 안쪽 크기가 5와 4이므로 없습니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

내적이 $2 \times (-1) + 1 \times 2 = 0$이므로 직교합니다. 차가 $(3, -1)^\top$이므로 거리는 $\sqrt{10} \approx 3.16$입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$\mathbf{P}\mathbf{Q}$의 행은 $(2, 1)$과 $(1, 1)$입니다. $\mathbf{Q}\mathbf{P}$의 행은 $(1, 1)$과 $(1, 2)$입니다. 두 결과가 다릅니다. 행렬 곱셈은 순서가 중요합니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

$\mathbf{X}$의 모양은 $(3, 2)$이고 한 행에 예시 하나씩 $(1, 2)$, $(0, 1)$, $(3, 0)$이 들어갑니다. $\mathbf{X}\mathbf{w}$의 각 성분은 한 행과 $\mathbf{w}$의 내적이므로 $\mathbf{X}\mathbf{w} = (0, -1, 6)^\top$입니다. 원소 $X_{31}$은 3행 1열의 3이며, Python에서는 `X[2][0]`입니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

뒤집기가 먼저 작용하므로 오른쪽에 둡니다. 위에서 정한 이름을 쓰면 구하는 행렬은 $\mathbf{R}\mathbf{M}$입니다. 그 행은 $(0, 1)$과 $(1, 0)$입니다. 두 성분을 맞바꾸는 행렬이므로 $(3, 4)^\top$은 $(4, 3)^\top$이 됩니다. 프로그램에서는 다음과 같습니다.

<!-- ci: continues -->
```python
mirror = [[1.0, 0.0], [0.0, -1.0]]
print(matvec(matmul(turn, mirror), a))
```

**예상 출력**

```text
[4.0, 3.0]
```

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 행렬, 행렬의 덧셈과 곱셈, 단위행렬과 전치(Sec. 2.2, Definition 2.1, Eq. 2.13), 일반적인 벡터 공간(Sec. 2.4), 선형 사상과 그 행렬(Sec. 2.7), 노름(Sec. 3.1), 내적(Sec. 3.2), 거리(Sec. 3.3), 각과 직교(Sec. 3.4), 회전(Sec. 3.9). 무료 PDF, 2024-01-15 초안.

## 관련 장

- [03-01 표기법과 함수](01-notation-and-functions.md)
- 02-05 NumPy 배열
- [03-03 행렬 분해](03-matrix-decompositions.md)
- [03-04 텐서](04-tensors.md)
- 05-02 선형 회귀

[← 03-01 표기법과 함수](01-notation-and-functions.md) · [03부](README.md) · [03-03 행렬 분해 →](03-matrix-decompositions.md)
