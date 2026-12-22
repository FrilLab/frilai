# 행렬 분해

**한국어** · [English](../../en/03-mathematics/03-matrix-decompositions.md)

[← 03-02 벡터와 행렬](02-vectors-and-matrices.md) · [03부](README.md) · [03-04 텐서 →](04-tensors.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 작은 행렬의 랭크를 구하고 그 수의 뜻을 말하기
- 벡터를 직선에 사영하고, 남는 부분이 직선과 직각인지 확인하기
- 작은 최소제곱 문제 풀기
- 2행 2열 행렬의 고윳값과 고유벡터 구하기
- 특잇값 분해를 읽고, 이를 이용해 행렬을 더 단순한 행렬로 근사하기

## 선수 지식

- [03-02 벡터와 행렬](02-vectors-and-matrices.md)

이차방정식 $\lambda^2 + p\lambda + q = 0$의 근의 공식을 알아야 합니다. 코드를 실행하려면 [00-02 기계는 어떻게 학습하는가](../00-orientation/02-how-machines-learn.md)의 준비 절차를 따릅니다.

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | 아무 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 40분, 연습 문제는 별도. 프로그램은 거의 곧바로 끝남 | Python을 설치한 뒤에는 없음 |

이 프로그램에는 Python 3.12–3.14가 필요합니다. Python이 아직 없다면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따릅니다.

## 동기와 직관

수 12는 $2 \times 2 \times 3$으로 써 보면 이해하기 쉬워집니다. 행렬도 더 단순한 행렬들의 곱으로 쓸 수 있습니다. 이것이 **행렬 분해**(matrix decomposition)이며, 행렬이 하는 일을 드러냅니다.

이 장은 세 가지 질문을 따라갑니다.

- 수의 표에는 서로 다른 정보가 얼마나 들어 있습니까? 어떤 열이 다른 열의 두 배일 뿐이라면 새로 더해 주는 것이 없습니다. **랭크**(rank)는 새 정보를 더하는 열의 수를 셉니다.
- 정확한 답이 없을 때 가장 가까운 답은 무엇입니까? **사영**(projection)은 가장 가까운 점을 찾고, **최소제곱법**(least squares)은 이를 이용해 한 직선 위에 있지 않은 점들에 직선을 맞춥니다.
- 행렬이 늘이기만 하고 다른 일은 하지 않는 방향이 있습니까? 그 방향이 **고유벡터**(eigenvector)입니다. **특잇값 분해**(singular value decomposition, SVD)는 모든 행렬에서 늘이는 방향을 찾아 줍니다.

## 핵심 용어

- 선형 결합(linear combination)
- 선형 독립(linear independence)
- 랭크(rank)
- 사영(projection)
- 잔차(residual)
- 최소제곱법(least squares)
- 고윳값(eigenvalue)과 고유벡터(eigenvector)
- 직교행렬(orthogonal matrix)
- 특잇값 분해(singular value decomposition, SVD)와 특잇값(singular value)

## 개념과 정의

### 선형 결합과 선형 독립

벡터들의 **선형 결합**은 벡터마다 수를 곱해 결과를 더한 것입니다. $3\mathbf{u} - 2\mathbf{v}$가 그 예입니다. 03-02에서 $\mathbf{A}\mathbf{x}$가 $\mathbf{A}$의 열들의 선형 결합임을 보았습니다. $\mathbf{A}\mathbf{x}$가 닿을 수 있는 벡터 전체의 집합을 $\mathbf{A}$의 **열공간**(column space)이라고 합니다.

> **정의 (Definition): 선형 독립**
> 선형 결합의 결과가 영벡터가 되는 경우가 모든 수가 0일 때뿐이면, 그 벡터들은 **선형 독립**입니다. 그렇지 않으면 **선형 종속**(linearly dependent)입니다(Deisenroth et al., 2020, Sec. 2.5).

벡터 $(1, 2)^\top$과 $(2, 4)^\top$은 종속입니다. $2 \times (1, 2)^\top - (2, 4)^\top = (0, 0)^\top$이기 때문입니다. 하나는 다른 하나를 길게 늘인 복사본입니다. 벡터 $(1, 0)^\top$과 $(1, 1)^\top$은 독립입니다.

### 랭크

> **정의 (Definition): 랭크**
> 행렬의 **랭크**는 선형 독립인 열의 최대 개수입니다. 이 값은 선형 독립인 행의 최대 개수와 항상 같습니다(Deisenroth et al., 2020, Sec. 2.6.2).

$m \times p$ 행렬의 랭크는 $m$과 $p$ 중 작은 값보다 클 수 없습니다. 이 한계에 닿으면 행렬이 **최대 랭크**(full rank)를 가진다고 합니다.

$$
\mathbf{D} = \begin{bmatrix}
1 & 2 \\
2 & 4
\end{bmatrix}
$$

$\mathbf{D}$의 랭크는 1입니다. 모든 출력 $\mathbf{D}\mathbf{x}$가 $(1, 2)^\top$의 배수이므로, $\mathbf{D}$는 평면 전체를 직선 하나로 눌러 버립니다. 정보가 사라지며, 어떤 행렬로도 되돌릴 수 없습니다.

### 사영: 가장 가까운 점

평평한 땅 바로 위에 해가 떠 있다고 상상해 봅니다. 막대 끝의 그림자는 그 끝에 가장 가까운 땅 위의 점입니다. 사영은 벡터에 같은 일을 합니다.

영벡터가 아닌 벡터 $\mathbf{b}$의 방향으로 원점을 지나는 직선을 잡습니다. $\mathbf{x}$의 이 직선 위로의 **직교 사영**(orthogonal projection)은 직선 위에서 $\mathbf{x}$에 가장 가까운 점입니다(Deisenroth et al., 2020, Sec. 3.8.1).

$$
\pi(\mathbf{x}) = \frac{\mathbf{b}^\top \mathbf{x}}{\mathbf{b}^\top \mathbf{b}} \mathbf{b}
$$

말로 하면, 분수는 $\mathbf{b}$를 따라 얼마나 가야 하는지를 나타내는 수 하나입니다. (여기서 $\pi$는 함수의 이름이며 원주율 3.14가 아닙니다.)

차 $\mathbf{r} = \mathbf{x} - \pi(\mathbf{x})$를 **잔차**라고 합니다. 직선이 설명하지 못하는 부분입니다. 잔차는 $\mathbf{b}$와 직교합니다. 즉 $\mathbf{b}^\top \mathbf{r} = 0$입니다. 한 번 더 사영해도 점이 이미 직선 위에 있으므로 아무것도 바뀌지 않습니다.

## 수학적 기초

### 최소제곱법

$\mathbf{X}$의 모양이 $(n, d)$이고, $\mathbf{X}\mathbf{w}$가 레이블 $\mathbf{y} \in \mathbb{R}^n$과 같아지는 가중치 $\mathbf{w} \in \mathbb{R}^d$를 찾고 싶다고 하겠습니다. 가중치보다 예시가 많으면 보통 정확한 해가 없습니다. $\mathbf{y}$가 $\mathbf{X}$의 열공간에 없기 때문입니다. 그래서 대신 가장 가까운 점을 찾기로 하고, 다음 값이 가장 작아지는 $\mathbf{w}$를 고릅니다.

$$
\lVert \mathbf{y} - \mathbf{X}\mathbf{w} \rVert^2 = \sum_{i=1}^{n} \left( y^{(i)} - (\mathbf{x}^{(i)})^\top \mathbf{w} \right)^2
$$

말로 하면, 빗나간 정도를 제곱해 모두 더한 값입니다. $n$으로 나누면 평균 제곱 오차가 되며, 두 값을 가장 작게 만드는 $\mathbf{w}$는 같습니다.

열공간에서 가장 가까운 점은 $\mathbf{y}$의 사영입니다. 따라서 잔차 $\mathbf{y} - \mathbf{X}\mathbf{w}$는 $\mathbf{X}$의 모든 열과 직교해야 합니다. 한 줄로 쓰면 $\mathbf{X}^\top (\mathbf{y} - \mathbf{X}\mathbf{w}) = \mathbf{0}$입니다. 이를 정리한 것이 **정규 방정식**(normal equations)입니다(Deisenroth et al., 2020, Sec. 3.8.2).

$$
\mathbf{X}^\top \mathbf{X} \mathbf{w} = \mathbf{X}^\top \mathbf{y}
$$

$\mathbf{X}$의 열들이 선형 독립이면 해 $\mathbf{w}$는 정확히 하나입니다.

> **단순화 (Simplification):** 작은 예에서는 정규 방정식을 푸는 방법이 이해하기 쉽습니다. 서로 거의 종속인 열이 많으면 부동소수점 계산에서 정확도가 떨어지며, 수치 라이브러리는 다른 방법을 씁니다. 정확도 문제는 03-10 수치 안정성에서 다룹니다.

### 고윳값과 고유벡터

행렬을 곱하면 대부분의 벡터는 방향이 바뀝니다. 바뀌지 않는 벡터도 있습니다.

> **정의 (Definition): 고윳값과 고유벡터**
> $\mathbf{A}$가 정사각 행렬일 때, 벡터 $\mathbf{v} \neq \mathbf{0}$과 수 $\lambda$("람다")가 $\mathbf{A}\mathbf{v} = \lambda \mathbf{v}$를 만족하면 $\mathbf{v}$는 $\mathbf{A}$의 **고유벡터**이고 $\lambda$는 그 **고윳값**입니다(Deisenroth et al., 2020, Sec. 4.2).

말로 하면, 고유벡터 위에서는 행렬 전체가 수 $\lambda$ 하나처럼 작용합니다. $\mathbf{v}$가 고유벡터이면 $2\mathbf{v}$와 $-\mathbf{v}$도 고유벡터입니다. 방향만 의미가 있으며, 프로그램은 어느 부호든 낼 수 있습니다.

**2행 2열에서 구하는 방법.** $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$를 $(\mathbf{A} - \lambda\mathbf{I})\mathbf{v} = \mathbf{0}$으로 씁니다. 영벡터가 아닌 해는 $\mathbf{A} - \lambda\mathbf{I}$의 열들이 종속일 때에만 있습니다. 행이 $(a, b)$와 $(c, d)$인 행렬에서는 $ad - bc = 0$일 때 정확히 그렇습니다. 수 $ad - bc$를 **행렬식**(determinant)이라고 합니다. 이를 $\mathbf{A} - \lambda\mathbf{I}$에 적용하면 다음을 얻습니다.

$$
(a - \lambda)(d - \lambda) - bc = 0
$$

이것은 $\lambda$에 대한 이차방정식입니다.

### 대칭행렬과 고유분해

$\mathbf{S}^\top = \mathbf{S}$인 행렬을 **대칭행렬**(symmetric matrix)이라고 합니다. 정사각 행렬 $\mathbf{Q}$의 열들이 길이가 1이고 서로 직교하여 $\mathbf{Q}^\top \mathbf{Q} = \mathbf{I}$이면 **직교행렬**입니다. 직교행렬은 돌리거나 뒤집을 뿐 길이를 바꾸지 않습니다.

대칭행렬의 고윳값은 항상 실수이며, 다음과 같이 쓸 수 있습니다.

$$
\mathbf{S} = \mathbf{Q} \mathbf{\Lambda} \mathbf{Q}^\top
$$

여기서 $\mathbf{Q}$의 열은 길이가 1인 고유벡터이고 $\mathbf{\Lambda}$는 고윳값을 늘어놓은 대각행렬입니다(스펙트럼 정리, Deisenroth et al., 2020, Sec. 4.2). 이것이 **고유분해**(eigendecomposition)입니다. 오른쪽부터 읽으면, 고유벡터가 축에 놓이도록 돌리고, 축마다 고윳값만큼 늘이고, 다시 돌려놓는다는 뜻입니다.

대칭이 아닌 행렬은 다를 수 있습니다. 03-02의 90도 회전 $\mathbf{R}$은 모든 방향을 바꾸므로 실수 고유벡터가 없습니다. 또 어떤 정사각 행렬은 독립인 고유벡터가 모자라서 아예 분해할 수 없습니다(Deisenroth et al., 2020, Sec. 4.4).

### 특잇값 분해

**특잇값 분해**는 정사각이든 아니든 모든 행렬에 적용됩니다(Deisenroth et al., 2020, Sec. 4.5). 모양이 $(m, p)$인 행렬 $\mathbf{A}$는 다음과 같이 쓸 수 있습니다.

$$
\mathbf{A} = \mathbf{U} \mathbf{\Sigma} \mathbf{V}^\top
$$

- 모양이 $(p, p)$인 $\mathbf{V}$는 직교행렬입니다. 그 열 $\mathbf{v}_i$는 입력 쪽의 방향입니다.
- 모양이 $(m, p)$인 $\mathbf{\Sigma}$는 대각선 말고는 모두 0입니다. 대각선의 값 $\sigma_i \geq 0$("시그마")가 **특잇값**이며, 큰 것부터 늘어놓습니다.
- 모양이 $(m, m)$인 $\mathbf{U}$는 직교행렬입니다. 그 열 $\mathbf{u}_i$는 출력 쪽의 방향입니다.

말로 하면, 돌리고, 축을 따라 늘이고, 다시 돌리는 것입니다. 기호로는 $\mathbf{A}\mathbf{v}_i = \sigma_i \mathbf{u}_i$입니다.

고윳값과의 관계는 이렇습니다. $\mathbf{A}^\top \mathbf{A}$는 대칭행렬이고, 그 고유벡터가 $\mathbf{v}_i$이며 고윳값이 $\sigma_i^2$입니다. 0이 아닌 특잇값의 개수가 랭크입니다.

이 분해는 단순한 행렬들의 합으로도 읽을 수 있습니다. 랭크를 $r$이라고 하면 다음과 같습니다.

$$
\mathbf{A} = \sum_{i=1}^{r} \sigma_i \mathbf{u}_i \mathbf{v}_i^\top
$$

$\mathbf{u}_i \mathbf{v}_i^\top$는 열 곱하기 행이며, 랭크가 1인 행렬입니다. 앞의 $k$개 항만 남기면 랭크가 $k$ 이하인 행렬 중 가장 가까운 것이 됩니다. 여기서 가깝다는 기준은 다음 문장의 오차입니다(Eckart–Young 정리, Deisenroth et al., 2020, Sec. 4.6).

두 행렬의 차가 벡터를 가장 많이 늘이는 배율로 오차를 재면, 그 값은 $\sigma_{k+1}$입니다. 따라서 작은 특잇값은 버려도 되는 부분을 알려 줍니다. 데이터를 압축하는 방법과 큰 모델에 쓰는 저랭크 방법의 바탕이 되는 생각입니다.

## 단계별 설명

**1. 대칭행렬의 고유벡터.**

$$
\mathbf{S} = \begin{bmatrix}
2 & 1 \\
1 & 2
\end{bmatrix}
$$

방정식은 $(2 - \lambda)^2 - 1 = 0$입니다. $2 - \lambda = \pm 1$이므로 $\lambda = 3$ 또는 $\lambda = 1$입니다. $\lambda = 3$이면 $(\mathbf{S} - 3\mathbf{I})\mathbf{v} = \mathbf{0}$이 $-v_1 + v_2 = 0$이므로 $\mathbf{v} = (1, 1)^\top$입니다. $\lambda = 1$이면 $v_1 + v_2 = 0$이므로 $\mathbf{v} = (1, -1)^\top$입니다. 두 벡터는 직교합니다.

**2. 특잇값 분해.**

$$
\mathbf{A} = \begin{bmatrix}
3 & 0 \\
4 & 5
\end{bmatrix}, \quad
\mathbf{A}^\top \mathbf{A} = \begin{bmatrix}
25 & 20 \\
20 & 25
\end{bmatrix}
$$

$\mathbf{A}^\top \mathbf{A}$의 고윳값은 45와 5이고, 고유벡터의 방향은 $(1, 1)^\top$과 $(1, -1)^\top$입니다. 따라서 $\sigma_1 = \sqrt{45} \approx 6.71$, $\sigma_2 = \sqrt{5} \approx 2.24$입니다. 고유벡터를 그 길이 $\sqrt{2}$로 나누면 $\mathbf{v}_i$가 되고, $\mathbf{u}_i = \mathbf{A}\mathbf{v}_i / \sigma_i$의 방향은 $(1, 3)^\top$과 $(3, -1)^\top$입니다.

첫째 항 $\sigma_1 \mathbf{u}_1 \mathbf{v}_1^\top$는 다음과 같습니다.

$$
\mathbf{A}_1 = \begin{bmatrix}
1.5 & 1.5 \\
4.5 & 4.5
\end{bmatrix}
$$

랭크가 1이며, 그런 행렬 중 $\mathbf{A}$에 가장 가깝습니다.

**3. 최소제곱법.** 한 직선 위에 있지 않은 점 $(1, 1)$, $(2, 2)$, $(3, 2)$에 $\hat{y} = w_1 + w_2 x$를 맞춥니다. 1로 채운 열이 상수 $w_1$을 담당합니다.

$$
\mathbf{X} = \begin{bmatrix}
1 & 1 \\
1 & 2 \\
1 & 3
\end{bmatrix}, \quad
\mathbf{y} = \begin{bmatrix}
1 \\
2 \\
2
\end{bmatrix}
$$

정규 방정식은 $3 w_1 + 6 w_2 = 5$와 $6 w_1 + 14 w_2 = 11$입니다. 해는 $w_1 = 2/3$, $w_2 = 1/2$입니다. 잔차는 $(-1/6, 1/3, -1/6)^\top$입니다. 성분의 합이 0이므로 1로 채운 열과 직교합니다.

## 기본 원리부터 구현하기

아래 내용을 `decompose.py`로 저장합니다. 03-02처럼 행렬은 행을 담은 리스트입니다. 랭크는 **소거법**(elimination)으로 구합니다. 한 행에서 다른 행의 배수를 빼도 랭크는 변하지 않으므로(Deisenroth et al., 2020, Sec. 2.6.2), 독립인 행을 쉽게 셀 수 있을 때까지 뺍니다.

```python
import math


def dot(u, v):
    return sum(u_j * v_j for u_j, v_j in zip(u, v))


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def matvec(matrix, x):
    return [dot(row, x) for row in matrix]


def matmul(left, right):
    columns = transpose(right)
    return [[dot(row, column) for column in columns] for row in left]


def rounded(values):
    return [round(value, 4) + 0.0 for value in values]  # + 0.0은 -0.0을 0.0으로 바꿉니다


def rank(matrix, tolerance=1e-10):
    rows = [row[:] for row in matrix]  # 복사본에서 작업합니다
    found = 0
    for k in range(len(rows[0])):
        if found == len(rows):
            break
        best = found  # 남은 행 중 k열의 수가 가장 큰 행
        for i in range(found + 1, len(rows)):
            if abs(rows[i][k]) > abs(rows[best][k]):
                best = i
        if abs(rows[best][k]) <= tolerance:
            continue  # 이 열에는 새로운 것이 없습니다
        rows[found], rows[best] = rows[best], rows[found]
        for i in range(found + 1, len(rows)):
            factor = rows[i][k] / rows[found][k]
            rows[i] = [a - factor * b for a, b in zip(rows[i], rows[found])]
        found = found + 1
    return found


def project(x, b):
    step = dot(b, x) / dot(b, b)
    return [step * b_j for b_j in b]


def solve_2x2(matrix, right_side):
    (a, b), (c, d) = matrix
    determinant = a * d - b * c
    assert abs(determinant) > 1e-10  # 열들이 독립이어야 합니다
    return [(d * right_side[0] - b * right_side[1]) / determinant,
            (a * right_side[1] - c * right_side[0]) / determinant]


def symmetric_eigen(matrix):
    (a, b), (c, d) = matrix
    assert b == c and b != 0  # 이 짧은 버전은 둘 다 필요합니다
    middle = (a + d) / 2
    radius = math.hypot((a - d) / 2, b)
    values = [middle + radius, middle - radius]  # 이차방정식의 근
    vectors = []
    for value in values:
        v = [b, value - a]
        length = math.sqrt(dot(v, v))
        vectors.append([v[0] / length, v[1] / length])
    return values, vectors


print("rank", rank([[1.0, 2.0], [2.0, 4.0]]))
print("rank", rank([[1.0, 0.0, 1.0], [0.0, 1.0, 1.0], [1.0, 1.0, 2.0]]))

# 직선 위로의 사영
x = [3.0, 1.0]
b = [2.0, 2.0]
shadow = project(x, b)
residual = [x[0] - shadow[0], x[1] - shadow[1]]
print("projection", rounded(shadow), "residual", rounded(residual))
print("b dot residual", round(dot(b, residual), 4) + 0.0)

# 점 세 개의 최소제곱법
X = [[1.0, 1.0], [1.0, 2.0], [1.0, 3.0]]
y = [1.0, 2.0, 2.0]
XtX = matmul(transpose(X), X)
Xty = matvec(transpose(X), y)
w = solve_2x2(XtX, Xty)
r = [target - guess for target, guess in zip(y, matvec(X, w))]
print("weights", rounded(w))
print("residual", rounded(r))
print("X transposed times residual", rounded(matvec(transpose(X), r)))

# 고윳값과 고유벡터
S = [[2.0, 1.0], [1.0, 2.0]]
values, vectors = symmetric_eigen(S)
print("eigenvalues", rounded(values))
for value, v in zip(values, vectors):
    print("S v equals value times v:",
          rounded(matvec(S, v)) == rounded([value * v_j for v_j in v]))

# A 전치 곱하기 A의 고윳값에서 특잇값 구하기
A = [[3.0, 0.0], [4.0, 5.0]]
values, vectors = symmetric_eigen(matmul(transpose(A), A))
print("singular values", rounded([math.sqrt(value) for value in values]))

pieces = []
for v in vectors:
    Av = matvec(A, v)  # 시그마 곱하기 u와 같습니다
    pieces.append([[Av_i * v_j for v_j in v] for Av_i in Av])
print("first piece", [rounded(row) for row in pieces[0]])
print("second piece", [rounded(row) for row in pieces[1]])
total = [[p + q for p, q in zip(row_p, row_q)]
         for row_p, row_q in zip(pieces[0], pieces[1])]
print("sum of pieces", [rounded(row) for row in total])
```

**예상 출력**

```text
rank 1
rank 2
projection [2.0, 2.0] residual [1.0, -1.0]
b dot residual 0.0
weights [0.6667, 0.5]
residual [-0.1667, 0.3333, -0.1667]
X transposed times residual [0.0, 0.0]
eigenvalues [3.0, 1.0]
S v equals value times v: True
S v equals value times v: True
singular values [6.7082, 2.2361]
first piece [[1.5, 1.5], [4.5, 4.5]]
second piece [[1.5, -1.5], [-0.5, 0.5]]
sum of pieces [[3.0, 0.0], [4.0, 5.0]]
```

03-02 이후 새로 나온 Python 문법이 있습니다.

| 코드 | 뜻 |
|---|---|
| `[u_j * v_j for u_j, v_j in zip(u, v)]` | 반복문으로 만드는 리스트. 쌍마다 항목 하나 |
| `sum(...)` | 모든 항목을 더함 |
| `zip(*matrix)` | `*`는 행을 하나씩 따로 인자로 넘기므로, `zip`이 열을 따라 훑음 |
| `row[:]` | 리스트 `row`의 복사본 |
| `continue`, `break` | 반복문의 다음 차례로 넘어감. 반복문을 빠져나옴 |
| `(a, b), (c, d) = matrix` | 2행 행렬의 원소 네 개에 이름을 붙임 |
| `math.hypot(s, t)` | $\sqrt{s^2 + t^2}$ |

프로그램은 $\mathbf{u}_i$와 $\mathbf{v}_i$를 따로 출력하지 않고 항 $\sigma_i \mathbf{u}_i \mathbf{v}_i^\top$를 출력합니다. $\mathbf{v}_i$의 부호를 바꾸면 $\mathbf{u}_i$의 부호도 바뀌어 곱은 그대로입니다.

실제 작업에서는 검증된 라이브러리 함수를 씁니다. 여기의 짧은 함수는 이 장의 작은 경우만 처리합니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 고유벡터의 부호가 프로그램의 답과 반대임 | 고유벡터에 0이 아닌 수를 곱해도 고유벡터임 | 방향을 비교하거나 $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$를 확인합니다 |
| 0이 아닌 열의 수를 랭크로 셈 | 열은 0이 아니어도 종속일 수 있음 | 독립인 열을 셉니다 |
| `== 0`으로 판정한 랭크가 너무 크게 나옴 | 반올림 오차로 0 대신 아주 작은 수가 남음 | 작은 허용 오차와 비교합니다 |
| 사영 공식에서 $\mathbf{b}^\top \mathbf{x}$로 나눔 | 두 내적을 바꿔 씀 | $\mathbf{b}^\top \mathbf{b}$로 나눕니다 |
| 정규 방정식의 해가 하나로 정해지지 않음 | $\mathbf{X}$의 열이 종속임. 예: 같은 특성을 두 단위로 넣음 | 중복된 열을 없앱니다 |
| 특잇값을 고윳값으로 생각함 | 특별한 행렬에서만 일치함 | 특잇값은 $\mathbf{A}^\top \mathbf{A}$의 고윳값의 제곱근입니다 |

## 요약

- 랭크는 독립인 열의 수이며, 독립인 행의 수이기도 합니다.
- 직교 사영은 가장 가까운 점을 줍니다. 잔차는 직선이나 공간에 직각입니다.
- 최소제곱법은 $\mathbf{y}$를 $\mathbf{X}$의 열공간에 사영하며, $\mathbf{X}^\top \mathbf{X} \mathbf{w} = \mathbf{X}^\top \mathbf{y}$로 이어집니다.
- 고유벡터는 방향이 그대로입니다. $\mathbf{A}\mathbf{v} = \lambda\mathbf{v}$입니다. 대칭행렬에는 서로 직교하는 고유벡터가 빠짐없이 있습니다.
- 모든 행렬에는 특잇값 분해 $\mathbf{U}\mathbf{\Sigma}\mathbf{V}^\top$가 있습니다. 큰 특잇값만 남기면 저랭크 근사가 됩니다.

## 연습 문제

1. ★ 행이 $(1, 2, 3)$과 $(2, 4, 6)$인 행렬의 랭크는 얼마입니까?
2. ★ $(2, 3)^\top$을 $(1, 1)^\top$ 방향의 직선에 사영하고 잔차를 구하십시오.
3. ★★ 행이 $(4, 1)$과 $(2, 3)$인 행렬의 고윳값과 각각의 고유벡터 하나를 구하십시오.
4. ★★ 점 $(1, 2)$와 $(2, 3)$에 원점을 지나는 직선 $\hat{y} = w x$를 최소제곱법으로 맞추십시오.
5. ★★ 행이 $(0, 2)$와 $(1, 0)$인 행렬의 특잇값을 구하십시오.
6. ★★★ 행렬 $\mathbf{P} = \mathbf{b}\mathbf{b}^\top / (\mathbf{b}^\top \mathbf{b})$를 생각합니다. $\mathbf{P}\mathbf{x}$가 $\mathbf{x}$를 $\mathbf{b}$의 직선에 사영한 것이고 $\mathbf{P}\mathbf{P} = \mathbf{P}$임을 보이십시오. $\mathbf{b} = (1, 1)^\top$에 대해 `decompose.py`에서 확인하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

랭크는 1입니다. 둘째 행이 첫째 행의 두 배입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

$\mathbf{b}^\top \mathbf{x} = 5$, $\mathbf{b}^\top \mathbf{b} = 2$이므로 사영은 $2.5 \times (1, 1)^\top = (2.5, 2.5)^\top$입니다. 잔차는 $(-0.5, 0.5)^\top$이며 $\mathbf{b}$와의 내적은 0입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

방정식은 $(4 - \lambda)(3 - \lambda) - 2 = 0$, 즉 $\lambda^2 - 7\lambda + 10 = 0$이므로 $\lambda = 5$ 또는 $\lambda = 2$입니다. 5에는 $-v_1 + v_2 = 0$에서 $(1, 1)^\top$, 2에는 $2 v_1 + v_2 = 0$에서 $(1, -2)^\top$입니다. 이 행렬은 대칭이 아니며 두 고유벡터는 직교하지 않습니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$\mathbf{X}$는 열 하나 $(1, 2)^\top$이므로 정규 방정식은 $(\mathbf{x}^\top \mathbf{x}) w = \mathbf{x}^\top \mathbf{y}$, 즉 $5 w = 8$이고 $w = 1.6$입니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

$\mathbf{A}^\top \mathbf{A}$는 대각선의 값이 1과 4인 대각행렬입니다. 큰 것부터 쓰면 특잇값은 2와 1입니다. 이 행렬 자체의 고윳값은 $\pm\sqrt{2}$로, 특잇값과 다릅니다.

</details>

<details markdown="1">
<summary>풀이 6</summary>

행렬 곱셈은 묶는 순서를 바꿀 수 있으므로 $\mathbf{P}\mathbf{x} = \mathbf{b}(\mathbf{b}^\top \mathbf{x}) / (\mathbf{b}^\top \mathbf{b})$이며, 이는 사영 공식입니다. $\mathbf{P}\mathbf{P}$에서는 가운데의 $\mathbf{b}^\top \mathbf{b}$가 나누는 수 둘 중 하나와 약분되어 $\mathbf{P}$가 남습니다. 프로그램에서는 다음과 같습니다.

<!-- ci: continues -->
```python
b = [1.0, 1.0]
P = [[b_i * b_j / dot(b, b) for b_j in b] for b_i in b]
print(P)
print(matmul(P, P))
```

**예상 출력**

```text
[[0.5, 0.5], [0.5, 0.5]]
[[0.5, 0.5], [0.5, 0.5]]
```

</details>

## 참고 문헌

- Deisenroth, M. P., Faisal, A. A., and Ong, C. S. (2020). *Mathematics for machine learning*. Cambridge University Press. https://doi.org/10.1017/9781108679930 · https://mml-book.github.io/book/mml-book.pdf
  - Supports: 선형 독립(Sec. 2.5), 랭크와 소거법(Sec. 2.6.2), 직선과 부분공간으로의 직교 사영과 정규 방정식(Sec. 3.8), 고윳값, 고유벡터, 스펙트럼 정리(Sec. 4.2), 고유분해와 그 존재 조건(Sec. 4.4), 특잇값 분해(Sec. 4.5), 저랭크 근사와 Eckart–Young 정리(Sec. 4.6). 무료 PDF, 2024-01-15 초안.

## 관련 장

- [03-02 벡터와 행렬](02-vectors-and-matrices.md)
- [03-04 텐서](04-tensors.md)
- [03-10 수치 안정성](10-numerical-stability.md)
- 05-02 선형 회귀

[← 03-02 벡터와 행렬](02-vectors-and-matrices.md) · [03부](README.md) · [03-04 텐서 →](04-tensors.md)
