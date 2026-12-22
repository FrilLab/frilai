# NumPy 배열

**한국어** · [English](../../en/02-programming/05-numpy-arrays.md)

[← 02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md) · [02부](README.md) · [02-06 디버깅과 테스트 →](06-debugging-and-testing.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 고정한 버전의 NumPy를 가상 환경에 설치하고, 내려받은 파일을 해시로 확인하기
- 배열을 만들고 모양, 차원 수, 데이터 자료형 읽기
- 배열을 인덱싱하고 슬라이스하며, 뷰와 복사본 구별하기
- 원하는 축을 따라 배열을 축약하기
- 브로드캐스팅 결과의 모양 예측하기
- Python 반복문을 배열 표현식으로 바꾸기

## 선수 지식

- [02-02 파이썬 자료 구조](02-python-data-structures.md)
- [02-03 모듈과 실행 환경](03-modules-and-environments.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T1(표준 라이브러리와 NumPy 2.5.5) | Python 3.12–3.14, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | NumPy 파일 하나, 5.3–15.0 MB |

## 시작하기 전에

NumPy는 이 책에서 처음으로 쓰는, Python에 포함되지 않은 패키지입니다. 운영 체제의 Python이 아니라 [가상 환경](03-modules-and-environments.md#단계별-설명)에 설치하십시오. NumPy 2.5.5에는 Python 3.12 이상이 필요합니다(Python Package Index, n.d.).

> **주의:** 다음 단계는 Python 패키지 색인(Python Package Index, PyPI)에서 소프트웨어를 내려받습니다. 컴퓨터에 따라 5.3–15.0 MB인 파일 하나를 내려받으며(1 MB는 1,048,576바이트), 설치된 크기는 더 큽니다. NumPy는 BSD 3-Clause(Berkeley Software Distribution) 라이선스로 배포되며, 파일에는 다른 공개 라이선스를 따르는 부분도 들어 있습니다(Python Package Index, n.d.).

**1.** 먼저 `python3 --version`(Windows에서는 `py -3 --version`)으로 Python 버전을 확인합니다. 아래의 해시는 Python 3.12–3.14만 지원합니다. 버전이 이 범위를 벗어나면 범위 안의 버전을 설치하고, 가상 환경을 만들 때 `python3`(`py -3`) 대신 `python3.14`(Windows에서는 `py -3.14`)를 사용하십시오. 그런 다음 02-03장에서 한 것처럼 폴더를 만들고, 가상 환경을 만들어 활성화합니다. macOS와 Linux에서는 다음과 같습니다.

```bash
mkdir frilai-02-05
cd frilai-02-05
python3 -m venv .venv
source .venv/bin/activate
```

Windows(PowerShell)에서는 다음과 같습니다.

```powershell
mkdir frilai-02-05
cd frilai-02-05
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
```

**2.** 아래 내용을 그 폴더에 `requirements-numpy.txt`로 저장합니다. 버전을 고정하고, PyPI가 Python 3.12–3.14용으로 게시한 파일 가운데 64비트 Windows(x86_64), macOS(arm64와 x86_64), 일반적인 Linux(x86_64와 arm64)용 파일의 SHA-256(Secure Hash Algorithm, 256-bit) 해시를 적은 것입니다(Python Package Index, n.d.). 그대로 복사하십시오. 줄 끝의 `\`는 다음 줄로 이어진다는 뜻입니다.

```text
numpy==2.5.5 \
    --hash=sha256:7da9a248f149cfbb220c6da964a59c8d051d516704f7758acfb81eb382a05d97 \
    --hash=sha256:b96e9ee49ccbdb5676359f852a4497f7a9c5df6c377d8877f5330d6fd3ff42e4 \
    --hash=sha256:a3856a97e48ed8371c680fb04120b99fbcc29f2076ebe6dc3deb34f77947c5ca \
    --hash=sha256:f5e8603f0892d1b848e12124863b5b29af72383ee9b25ddc6fe4967d4c1ee6ef \
    --hash=sha256:a0750f2156d53446caca85663d0b65d67214e1664b9050454a731ea1418d176a \
    --hash=sha256:704d819265e5d1064d932968e9ee85fff2103ccc78c05b878c06943ba27b8507 \
    --hash=sha256:919eb420662b0b4ba34889df503f3d5329775b0c1d5f7e5f5af4fba8315b1e30 \
    --hash=sha256:228e3d90e967495d61ddc79dd64e95267aae3bcf1b1c516a6186429106a0b444 \
    --hash=sha256:7e71ac4284c700afa654e2d15b1b174166710dca932f24045e5dc92001b5bda0 \
    --hash=sha256:e0cf407a83118faf0463ade48a4533982f1737c7c58aac29e08855f7d9ad2977 \
    --hash=sha256:ac910558645a4b006f70596b450712b8564730c1b2ac10291fcedd656d321ec0 \
    --hash=sha256:ae2b8285d0b4eed24739c3ca9ec0fa424a0247489c01e1d5fe2815a599e11d33 \
    --hash=sha256:824025655df929268bfe6b47ed91a00d14209a6f760847cf150be446829e1ce4 \
    --hash=sha256:e0608d1585557b68dcb6a70a41654f7536567960afad79d91752d2863b242b68 \
    --hash=sha256:ab3ff087826c49d07953d0219eb00663ce5b1a0ef0a6b757e1ac041b09387428 \
    --hash=sha256:7ca51125c76817de53473dae31ddc17213776472761bea9cca68a1a0037a4827 \
    --hash=sha256:229743571f901a082f031f511dc4f926b4b4a714075d98b1ff2af62d836365ac \
    --hash=sha256:1c24be6a82f5f257afc4dbefde4c3b56dee02146dfed2be2811940e79576b237 \
    --hash=sha256:cc6eb7502facce90349b4097a26821af224aaa0ab36e78304711cdb544352882 \
    --hash=sha256:c48960d420e90cf305cb1fde0d4e6082cc90512cda87a9acf0b6e04e91cf4abe \
    --hash=sha256:20145b11776d2f7570cd61351b156a51d3a341822282095baa819d87272bc710
```

**3.** 가상 환경을 활성화한 상태에서 설치합니다.

```bash
python -m pip install --require-hashes --only-binary=:all: -r requirements-numpy.txt
```

`--require-hashes`를 주면 내려받은 파일이 적어 둔 해시 중 하나와 일치하지 않을 때 pip이 멈춥니다. `--only-binary=:all:`은 직접 빌드해야 하는 소스 코드를 거부합니다. 소스를 빌드하면 설치하는 동안 코드가 실행되기 때문입니다(The pip developers, n.d.). 맞는 배포판이나 해시가 없다고 pip이 알리면, 사용 중인 Python 버전이나 컴퓨터가 목록에 없는 것입니다. 검사를 빼지 말고, PyPI의 NumPy 2.5.5 페이지에서 내 컴퓨터용 파일의 해시를 가져와 추가하십시오.

**4.** 설치를 확인합니다. 아래 내용을 `check_numpy.py`로 저장하고 `python check_numpy.py`를 실행하십시오. 이 장의 모든 프로그램은 가상 환경을 활성화한 상태에서 같은 방법으로 실행합니다.

```python
import numpy as np

print(np.__version__)
```

**예상 출력**

```text
2.5.5
```

## 동기와 직관

흑백 이미지는 밝기 값의 표입니다. 데이터셋은 한 행이 예시 하나인 표입니다. 모델의 가중치도 수의 표입니다. 머신러닝은 주로 이런 표의 모든 칸에 같은 산술을 합니다.

리스트를 쓰면 반복문을 직접 써야 합니다. NumPy를 쓰면 표 전체에 대한 산술을 한 번만 쓰고, 반복은 NumPy가 컴파일된 코드 안에서 합니다(Harris et al., 2020). 프로그램이 짧아지고 수학 표현에 가까워지며, 큰 표에서는 대개 훨씬 빠릅니다.

## 핵심 용어

- 배열(array, N-dimensional array, ndarray)
- 모양(shape)
- 축(axis)
- 데이터 자료형(data type, dtype)
- 뷰(view)
- 축약(reduction)
- 브로드캐스팅(broadcasting)
- 벡터화(vectorization)

## 개념과 정의

### 배열, 모양, 데이터 자료형

> **정의 (Definition): 배열**
> NumPy 배열(`ndarray`)은 데이터 자료형이 모두 같은 값을 격자로 담은 것입니다. **모양**(shape)은 각 차원의 항목 수를 담은 튜플입니다. 각 차원을 **축**(axis)이라고 하며 0부터 번호를 매깁니다(NumPy Developers, n.d.-a).

아래 내용을 `arrays.py`로 저장합니다. `np`는 NumPy를 줄여 부르는 관례적인 이름입니다.

```python
import numpy as np

a = np.array([3, 1, 4])  # 리스트로부터
print(a)
print(a.shape, a.ndim, a.dtype)

table = np.array([[1, 2, 3], [4, 5, 6]])  # 2행 3열
print(table)
print(table.shape, table.ndim, table.size)

print(np.zeros((2, 2)))  # 0.0으로 채움
print(np.arange(6).reshape(2, 3))  # 0부터 5까지를 2×3으로 배열
```

**예상 출력**

```text
[3 1 4]
(3,) 1 int64
[[1 2 3]
 [4 5 6]]
(2, 3) 2 6
[[0. 0.]
 [0. 0.]]
[[0 1 2]
 [3 4 5]]
```

`size`는 전체 항목 수입니다. `reshape`는 같은 값들을 크기가 같은 다른 모양으로 배열합니다.

> **정의 (Definition): 데이터 자료형(dtype)**
> 배열의 dtype은 항목 하나를 저장하는 방식입니다. 예를 들어 `int64`(64비트 정수), `float64`(64비트 부동소수점 수)가 있습니다(NumPy Developers, n.d.-b).

Python의 `int`와 달리 NumPy 정수는 크기가 고정되어 있어, 범위를 벗어난 결과는 오류 없이 반대쪽 끝으로 넘어갑니다(NumPy Developers, n.d.-b). 아래 내용을 `dtypes.py`로 저장합니다.

```python
import numpy as np

whole = np.array([1, 2, 3])
real = np.array([1.0, 2.5])
print(whole.dtype, real.dtype)

whole[0] = 7.9  # 정수 배열은 소수 부분을 버립니다
print(whole)
print(real.astype(np.int64))  # 변환한 복사본

small = np.array([127], dtype=np.int8)  # int8은 -128부터 127까지 담습니다
print(small + np.int8(1))
```

**예상 출력**

```text
int64 float64
[7 2 3]
[1 2]
[-128]
```

### 인덱싱, 슬라이스, 뷰

2차원 배열은 축마다 인덱스 하나를 쉼표로 구분해 `[행, 열]`처럼 씁니다. 아래 내용을 `indexing.py`로 저장합니다.

```python
import numpy as np

x = np.arange(12).reshape(3, 4)
print(x)
print(x[1, 2])  # 1행 2열
print(x[0])  # 첫 번째 행
print(x[:, 1])  # ":"는 모든 행을 뜻합니다. 1열
print(x[1:, 2:])  # 1행부터, 2열부터
print(x[x > 8])  # 마스크: 검사가 True인 항목

row = x[0]  # 첫 번째 행의 뷰
row[0] = 100
print(x[0])

separate = x[1].copy()
separate[0] = 100
print(x[1])
```

**예상 출력**

```text
[[ 0  1  2  3]
 [ 4  5  6  7]
 [ 8  9 10 11]]
6
[0 1 2 3]
[1 5 9]
[[ 6  7]
 [10 11]]
[ 9 10 11]
[100   1   2   3]
[4 5 6 7]
```

> **정의 (Definition): 뷰**
> 뷰(view)는 데이터를 복사하지 않고 다른 배열의 데이터를 보여 주는 배열입니다(NumPy Developers, n.d.-c).

수와 슬라이스로 부분 배열을 고르면 뷰가 되고, `x[1, 2]`처럼 항목 하나를 고르면 값 하나가 됩니다. 한편 마스크나 인덱스 리스트로 인덱싱하면 복사본이 됩니다(NumPy Developers, n.d.-c). 슬라이스가 새 리스트를 만드는 리스트와 다른 점입니다. 별도의 데이터가 필요하면 `.copy()`를 쓰십시오.

### 원소별 산술

모양이 같은 배열끼리의 산술은 같은 위치의 항목끼리 계산합니다. 아래 내용을 `elementwise.py`로 저장합니다.

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([10, 20, 30])
print(a + b)
print(a * b)  # 행렬 곱이 아니라 항목끼리의 곱
print(a ** 2)
print(a > 1)

print([1, 2, 3] * 2)  # 리스트는 반복됩니다
print(a * 2)  # 배열은 곱해집니다
```

**예상 출력**

```text
[11 22 33]
[10 40 90]
[1 4 9]
[False  True  True]
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

`@`로 쓰는 행렬 곱셈은 다른 연산이며, 03-02장에서 다룹니다.

### 축을 따라 축약하기

> **정의 (Definition): 축약**
> 축약(reduction)은 `sum`, `mean`, `max`처럼 여러 값을 더 적은 값으로 합치는 연산입니다. `axis` 인자는 어느 축을 합칠지를 정하며, 그 축은 모양에서 사라집니다(NumPy Developers, n.d.-d).

아래 내용을 `reductions.py`로 저장합니다.

```python
import numpy as np

x = np.array([[1, 2, 3], [4, 5, 6]])  # 모양 (2, 3)
print(x.sum())  # 전부
print(x.sum(axis=0))  # 행 방향으로: 열마다 값 하나
print(x.sum(axis=1))  # 열 방향으로: 행마다 값 하나
print(x.mean(axis=0))
print(x.max(axis=1))
print(x.argmax(axis=1))  # 가장 큰 값이 아니라 그 인덱스

kept = x.sum(axis=1, keepdims=True)  # 길이 1인 축으로 남깁니다
print(kept.shape)
print(kept)
```

**예상 출력**

```text
21
[5 7 9]
[ 6 15]
[2.5 3.5 4.5]
[3 6]
[2 2]
(2, 1)
[[ 6]
 [15]]
```

### 브로드캐스팅

> **정의 (Definition): 브로드캐스팅**
> 브로드캐스팅(broadcasting)은 모양이 다른 배열끼리 원소별 산술을 할 수 있게 하는 규칙입니다. NumPy는 모양을 마지막 축부터 거꾸로 비교합니다. 두 길이는 같거나 한쪽이 1이면 호환됩니다. 없는 축은 1로 칩니다. 길이가 1인 축은 필요한 만큼 다시 사용합니다(NumPy Developers, n.d.-e).

아래 내용을 `broadcasting.py`로 저장합니다.

```python
import numpy as np

x = np.array([[1, 2, 3], [4, 5, 6]])  # 모양 (2, 3)
print(x + 10)  # 수 하나가 모든 항목과 만납니다
print(x * np.array([1, 0, -1]))  # 모양 (3,): 모든 행에 적용

column = np.array([100, 200]).reshape(2, 1)  # 모양 (2, 1)
print(x + column)  # 모든 열에 적용
```

**예상 출력**

```text
[[11 12 13]
 [14 15 16]]
[[ 1  0 -3]
 [ 4  0 -6]]
[[101 102 103]
 [204 205 206]]
```

규칙에 맞지 않는 모양은 오류를 냅니다. 여기서는 마지막 길이가 3과 2입니다.

<!-- ci: expect-error=ValueError -->
```python
import numpy as np

np.array([[1, 2, 3], [4, 5, 6]]) + np.array([1, 2])
```

이 프로그램은 `ValueError`를 내며 멈춥니다.

## 수학적 기초

행이 $m$개, 열이 $n$개인 표에서 $i$행 $j$열의 항목을 $x_{ij}$라고 하겠습니다. 축 0을 따라 더하면 행 번호 $i$에 대해 더해서 열 $j$마다 값 하나가 남습니다.

$$
s_j = \sum_{i=1}^{m} x_{ij}
$$

말로 하면, 열 j의 값은 그 열의 합입니다. 축 1을 따라 더하면 열 번호에 대해 더해서 행마다 값 하나가 남습니다.

열을 **표준화**(standardization)한다는 것은 평균을 빼고 표준 편차로 나누는 것입니다. 표준 편차는 평균에서 떨어진 거리를 제곱해 평균한 값의 제곱근입니다.

$$
z_{ij} = \frac{x_{ij} - \mu_j}{\sigma_j}
$$

여기서 $\mu_j$는 $j$열의 평균이고 $\sigma_j$는 표준 편차입니다. 표준화한 열은 평균이 0, 표준 편차가 1입니다($\sigma_j > 0$일 때).

## 단계별 설명

모양 (3, 1)인 배열과 (4,)인 배열을 더해 보겠습니다. 모양을 오른쪽에 맞추어 놓고 없는 축은 1로 채웁니다.

| | 축 0 | 축 1 |
|---|---|---|
| 첫 번째 배열 | 3 | 1 |
| 두 번째 배열 | 1 | 4 |
| 결과 | 3 | 4 |

축마다 한쪽 길이가 1이거나 두 길이가 같으므로 호환되며, 결과는 축마다 더 긴 길이를 가집니다. 세로로 0, 10, 20을, 가로로 0, 1, 2, 3을 놓으면 모든 쌍이 한 번씩 더해집니다. 아래 내용을 `outer.py`로 저장합니다.

```python
import numpy as np

down = np.array([0, 10, 20]).reshape(3, 1)
across = np.array([0, 1, 2, 3])
result = down + across
print(result.shape)
print(result)
```

**예상 출력**

```text
(3, 4)
[[ 0  1  2  3]
 [10 11 12 13]
 [20 21 22 23]]
```

## 기본 원리부터 구현하기

작은 표의 열을 두 번 표준화합니다. 먼저 리스트와 반복문으로, 그다음 NumPy로 합니다. 첫 번째 방식은 항목을 몇 번 방문하는지 셉니다. 데이터는 지어낸 것이며, 결과가 정확히 떨어지는 수를 골랐습니다. 아래 내용을 `standardize_lists.py`로 저장합니다. NumPy는 필요 없습니다.

```python
def standardize(table):
    rows, columns = len(table), len(table[0])
    result = [[0.0] * columns for _ in range(rows)]
    visits = 0
    for j in range(columns):
        total = 0.0
        for i in range(rows):
            total += table[i][j]
            visits += 1
        mean = total / rows
        squares = 0.0
        for i in range(rows):
            squares += (table[i][j] - mean) ** 2
            visits += 1
        std = (squares / rows) ** 0.5  # ** 0.5는 제곱근입니다
        for i in range(rows):
            result[i][j] = (table[i][j] - mean) / std
            visits += 1
    return result, visits


data = [[1, 10], [3, 10], [1, 30], [3, 30]]
result, visits = standardize(data)
for row in result:
    print(row)
print(visits)
```

**예상 출력**

```text
[-1.0, -1.0]
[1.0, -1.0]
[-1.0, 1.0]
[1.0, 1.0]
24
```

이 표는 4행 2열이고 항목마다 3번씩 방문하므로 24번입니다. m행 n열이면 3mn번이므로, 일의 양은 항목 수에 비례해 늘어납니다.

## 실전 구현

> **정의 (Definition): 벡터화**
> 벡터화(vectorization)는 항목 하나씩이 아니라 배열 전체에 대한 연산으로 쓰는 것입니다(Harris et al., 2020).

아래 내용을 `standardize_numpy.py`로 저장합니다.

```python
import numpy as np

data = np.array([[1, 10], [3, 10], [1, 30], [3, 30]])

mean = data.mean(axis=0)  # 모양 (2,): 열마다 하나
std = data.std(axis=0)
result = (data - mean) / std  # 브로드캐스팅: (4, 2)와 (2,)

print(mean)
print(std)
print(result)
print(result.mean(axis=0), result.std(axis=0))
```

**예상 출력**

```text
[ 2. 20.]
[ 1. 10.]
[[-1. -1.]
 [ 1. -1.]
 [-1.  1.]
 [ 1.  1.]]
[0. 0.] [1. 1.]
```

첫 번째 방식의 반복문 하나하나가 표현식 하나가 되었습니다.

| 리스트와 반복문 | NumPy |
|---|---|
| 열을 더하는 반복문과 나눗셈 | `data.mean(axis=0)` |
| 거리의 제곱을 더하는 반복문 | `data.std(axis=0)` |
| 결과를 만드는 중첩 반복문 | `(data - mean) / std` |

산술이 사라진 것은 아닙니다. NumPy도 모든 항목을 방문하지만 컴파일된 코드 안에서 하므로, 내 프로그램이 실행하는 Python 명령은 훨씬 적습니다(Harris et al., 2020).

> **단순화 (Simplification):** 값이 모두 같은 열은 표준 편차가 0이어서, 그 값으로 나누면 쓸 수 있는 수가 나오지 않습니다. 실제 전처리에서는 이 경우를 처리해야 하며, 평균과 표준 편차는 학습 데이터로만 계산해야 합니다. 이유는 04-03장에서 설명합니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | 가상 환경이 활성화되어 있지 않음 | 활성화하거나 가상 환경의 Python으로 실행 |
| 소수 부분이 사라짐 | 정수 배열에 대입함 | `dtype=np.float64`로 만들기 |
| 큰 수가 음수가 됨 | 작은 정수 dtype이 범위를 넘어감 | 더 큰 dtype 사용 |
| 슬라이스를 바꾸니 원본이 바뀜 | 슬라이스는 뷰임 | `.copy()` |
| 합의 길이가 예상과 다름 | `axis`를 잘못 고름 | 지정한 축이 사라진다는 점 기억하기 |
| 결과의 모양이 뜻밖에 큼 | (3, 1)과 (3,)을 브로드캐스팅하면 (3, 3) | 모양을 출력해 보고 의도대로 reshape |
| `if a > 0:`에서 `ValueError` | 참·거짓이 여러 개인 배열은 답이 하나가 아님 | `(a > 0).all()` 또는 `.any()` 사용 |

## 요약

- 배열은 한 dtype의 값을 정해진 모양으로 담으며, 각 차원이 축입니다.
- 정수 dtype은 크기가 고정되어 있어 범위를 넘어갈 수 있습니다.
- 슬라이스는 뷰이고, 마스크와 인덱스 리스트는 복사본을 만듭니다.
- 축약은 지정한 축을 없애며, `keepdims=True`로 남길 수 있습니다.
- 브로드캐스팅은 모양을 오른쪽부터 비교합니다. 같거나 1이어야 합니다.
- 벡터화한 코드는 배열 전체에 대한 산술을 한 번만 씁니다.

## 연습 문제

1. ★ `np.zeros((4, 5))`의 모양과 `size`는 무엇입니까? `sum(axis=0)`의 모양은 무엇입니까?
2. ★★ `x = np.arange(12).reshape(3, 4)`에서 마지막 열과, `x`에 있는 짝수를 구하는 표현식을 쓰십시오.
3. ★★ 실행하지 않고 다음의 결과 모양을 답하십시오. (5, 3)과 (3,), (5, 3)과 (5,), (2, 1, 4)와 (3, 1)
4. ★★ `np.array([[1.0, 3.0], [2.0, 2.0]])`의 각 행을 그 행의 합으로 나누십시오.
5. ★★★ 직선 위의 점 0, 3, 7에 대해, 모든 쌍 사이의 거리 표를 반복문 없이 만드십시오. `np.abs`는 절댓값을 구합니다.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

모양은 (4, 5), `size`는 20입니다. `sum(axis=0)`은 첫 번째 축을 없애므로 모양은 (5,)입니다.

</details>

<details markdown="1">
<summary>풀이 2</summary>

```python
import numpy as np

x = np.arange(12).reshape(3, 4)
print(x[:, -1])
print(x[x % 2 == 0])
```

**예상 출력**

```text
[ 3  7 11]
[ 0  2  4  6  8 10]
```

</details>

<details markdown="1">
<summary>풀이 3</summary>

(5, 3)과 (3,)은 (5, 3)입니다. (5, 3)과 (5,)는 마지막 길이가 3과 5이므로 오류입니다. (2, 1, 4)와 (3, 1)은 (2, 3, 4)입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

합한 축을 남겨 두 모양이 (2, 2)와 (2, 1)이 되게 합니다.

```python
import numpy as np

x = np.array([[1.0, 3.0], [2.0, 2.0]])
print(x / x.sum(axis=1, keepdims=True))
```

**예상 출력**

```text
[[0.25 0.75]
 [0.5  0.5 ]]
```

</details>

<details markdown="1">
<summary>풀이 5</summary>

모양 (3, 1)인 열에서 모양 (3,)인 행을 빼면 모든 차이가 모양 (3, 3)으로 나옵니다.

```python
import numpy as np

points = np.array([0, 3, 7])
print(np.abs(points.reshape(3, 1) - points))
```

**예상 출력**

```text
[[0 3 7]
 [3 0 4]
 [7 4 0]]
```

</details>

## 참고 문헌

- Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, *585*, 357–362. https://doi.org/10.1038/s41586-020-2649-2 · https://www.nature.com/articles/s41586-020-2649-2
  - Supports: 배열, 뷰, 벡터화, 브로드캐스팅, NumPy 내부에서의 반복("NumPy arrays" 절과 Fig. 1).
- NumPy Developers. (n.d.-a). *NumPy 2.5 manual: NumPy: the absolute basics for beginners*. https://numpy.org/doc/2.5/user/absolute_beginners.html
  - Supports: 배열, 모양, 축, 크기, 모양 바꾸기.
- NumPy Developers. (n.d.-b). *NumPy 2.5 manual: Data types*. https://numpy.org/doc/2.5/user/basics.types.html
  - Supports: 수치 자료형("Numerical data types" 절)과 고정 크기 정수의 오버플로("Overflow errors" 절).
- NumPy Developers. (n.d.-c). *NumPy 2.5 manual: Copies and views*. https://numpy.org/doc/2.5/user/basics.copies.html
  - Supports: 기본 인덱싱은 뷰를, 고급 인덱싱은 복사본을 만든다는 점("Indexing operations" 절).
- NumPy Developers. (n.d.-d). *NumPy 2.5 manual: numpy.sum*. https://numpy.org/doc/2.5/reference/generated/numpy.sum.html
  - Supports: `axis`와 `keepdims` 인자.
- NumPy Developers. (n.d.-e). *NumPy 2.5 manual: Broadcasting*. https://numpy.org/doc/2.5/user/basics.broadcasting.html
  - Supports: 브로드캐스팅 규칙("General broadcasting rules" 절).
- Python Package Index. (n.d.). *numpy 2.5.5*. Retrieved December 22, 2026, from https://pypi.org/project/numpy/2.5.5/
  - Supports: 필요한 Python 버전, 라이선스, 파일과 그 크기 및 SHA-256 해시.
- The pip developers. (n.d.). *Secure installs* (pip documentation, version 26.3.1 when retrieved on December 22, 2026). https://pip.pypa.io/en/stable/topics/secure-installs/ (archived: https://web.archive.org/web/20261220112356/https://pip.pypa.io/en/stable/topics/secure-installs/)
  - Supports: 해시 확인 방식과 소스 배포판 거부.

## 관련 장

- [02-03 모듈과 실행 환경](03-modules-and-environments.md)
- [02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md)
- [02-08 성능 기초](08-performance-basics.md)
- 03-02 벡터와 행렬

[← 02-04 알고리즘과 복잡도](04-algorithms-and-complexity.md) · [02부](README.md) · [02-06 디버깅과 테스트 →](06-debugging-and-testing.md)
