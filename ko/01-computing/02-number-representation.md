# 수의 표현

**한국어** · [English](../../en/01-computing/02-number-representation.md)

[← 01-01 컴퓨터의 작동 원리](01-how-computers-work.md) · [01부](README.md) · [01-03 병렬 처리와 가속기 →](03-parallelism-and-accelerators.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 작은 정수를 이진수와 십진수로 서로 바꾸기
- 8비트 2의 보수 수를 읽고 쓰며, 정수 오버플로 설명하기
- 이진 부동소수점 수의 세 부분 이름을 말하고 간단한 예를 해석하기
- `0.1 + 0.2 == 0.3`이 거짓인 까닭을 설명하고 부동소수점 수를 안전하게 비교하기
- fp32, fp16, bf16, int8을 크기, 범위, 정밀도로 비교하고 몇 개의 값을 int8로 양자화하기

## 선수 지식

- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽는 데 약 35분, 각 프로그램은 1초 안에 실행됨 | Python만. 패키지와 데이터는 없음 |

Python 3.10 이상을 사용합니다. 설치가 필요하면 [00-02의 설치 절차](../00-orientation/02-how-machines-learn.md#python-설치-필요한-경우만)를 따르십시오.

## 동기와 직관

컴퓨터는 모든 것을 **비트**, 곧 0과 1로 저장합니다. 수는 정해진 개수의 비트에 담아야 하므로 선택이 따릅니다. 비트가 많으면 더 많은 값을 담을 수 있지만, 수 하나가 메모리를 더 차지하고 옮기는 데 시간이 더 걸립니다. AI 모델은 아주 많은 수를 담고 있으므로, 어떤 수 형식을 고르는지에 따라 필요한 메모리와 계산의 정확도가 달라집니다.

자릿수가 세 개뿐인 자동차 주행 거리계를 떠올려 보십시오. 000부터 999까지 보여 줍니다. 999에서 1 km를 더 달리면 다시 000이 됩니다. 폭이 정해진 컴퓨터의 수도 비슷하게 움직입니다.

## 핵심 용어

- 비트(bit)와 바이트(byte)
- 2의 보수(two's complement)
- 오버플로(overflow)
- 부동소수점(floating point)
- 반정밀도(half precision, fp16)
- bfloat16(bf16)
- 양자화(quantization)

## 개념과 정의

### 비트, 바이트, 이진수

> **정의 (Definition): 비트와 바이트**
> 비트는 0 또는 1인 값입니다. 바이트는 비트 8개입니다.

십진수에서는 한 자리가 오른쪽 자리의 10배이고, **이진수**에서는 2배입니다(Matthews et al., 2020). 비트 $n$ 개로는 서로 다른 $2^n$ 가지 배열을 쓸 수 있습니다. 따라서 $n$ 비트 부호 없는(음수가 없는) 정수는 $0$ 부터 $2^n - 1$ 까지를 나타냅니다. 1바이트는 0부터 255까지입니다.

**16진수**(기수 16, 앞에 `0x`를 붙임)는 비트를 더 짧게 쓰는 방법으로, 16진수 한 자리가 비트 4개를 나타냅니다.

### 음의 정수: 2의 보수

> **정의 (Definition): 2의 보수**
> $n$ 비트 2의 보수 수에서 가장 왼쪽 비트의 값은 $-2^{n-1}$ 이고, 나머지 비트는 원래의 양의 값을 가집니다(Matthews et al., 2020).

그래서 8비트는 −128부터 127까지를 나타냅니다. 쓸모 있는 규칙이 있습니다. 8비트를 부호 없는 수로 읽은 값이 128 이상이면, 256을 빼서 부호 있는 값을 얻습니다.

### 오버플로

> **정의 (Definition): 정수 오버플로**
> 결과가 형식이 담을 수 있는 범위를 벗어나는 것을 오버플로라고 합니다. 일반적인 하드웨어의 고정 폭 정수 연산에서는 넘친 비트가 버려지고 값이 한 바퀴 돌아옵니다(Matthews et al., 2020).

Python의 `int`는 필요한 만큼 커지며 정밀도에 제한이 없습니다(Python Software Foundation, n.d.-a). 고정 폭은 데이터를 배열이나 파일에 저장하거나 하드웨어에서 계산할 때 나타납니다.

### 부동소수점

정수만으로는 부족합니다. 0.001이나 3.5 같은 값과 아주 큰 값도 필요합니다. **부동소수점**은 과학적 표기법 $6.5 = 1.625 \times 2^2$ 과 비슷하되, 각 부분의 비트 수가 정해져 있습니다.

> **정의 (Definition): 이진 부동소수점 수**
> **부호**(sign) 비트, 크기의 규모를 정하는 **지수**(exponent), 숫자를 정하는 **유효숫자**(significand), 곧 소수 부분으로 이루어집니다(Matthews et al., 2020).

널리 쓰는 표준은 전기전자공학자협회(Institute of Electrical and Electronics Engineers, IEEE)의 **IEEE 754**입니다. binary32("단정밀도") 형식은 부호 1비트, 지수 8비트, 저장되는 소수 부분 23비트로 이루어지고, binary64("배정밀도")는 더 큽니다(Goldberg, 1991). Python의 `float`는 거의 모든 플랫폼에서 binary64입니다(Python Software Foundation, n.d.-b).

가장 중요한 결과는 두 가지입니다.

- **정밀도에 한계가 있습니다.** binary32는 이진 유효숫자 24자리, binary64는 53자리를 유지합니다(Goldberg, 1991). 더 필요한 결과는 **반올림**됩니다.
- **범위에 한계가 있습니다.** 너무 큰 값은 **무한대**가 되고, 무한대에서 무한대를 빼는 것처럼 성립하지 않는 연산은 **NaN**(not a number, 수가 아님)이 됩니다(Goldberg, 1991).

1/3을 십진수로 정확히 쓸 수 없듯이 0.1은 이진수로 정확히 쓸 수 없으므로, 컴퓨터는 가까운 값을 저장합니다(Python Software Foundation, n.d.-b).

### AI에서 쓰는 더 작은 형식

다음 표는 형식을 비교합니다(Kalamkar et al., 2019; Python Software Foundation, n.d.-c).

| 형식 | 부호, 지수, 소수 비트 수 | 바이트 | 가장 큰 유한값(약) |
|---|---|---|---|
| fp32(binary32) | 1, 8, 23 | 4 | 3.4 × $10^{38}$ |
| fp16(binary16, 반정밀도) | 1, 5, 10 | 2 | 65,504 |
| bf16(bfloat16) | 1, 8, 7 | 2 | 3.4 × $10^{38}$ |

- **fp16**은 fp32보다 범위가 좁고 정밀도가 낮습니다. 아주 작은 값이 0이 될 수 있는데, 모델을 학습할 때 알려진 문제이며 알려진 해결책이 있습니다(Micikevicius et al., 2018).
- **bf16**은 fp32의 지수 8비트를 그대로 가져서 범위가 거의 같지만, 소수 비트가 7개뿐이라 fp16보다 정밀도가 낮습니다(Kalamkar et al., 2019).
- **int8**은 −128부터 127까지의 8비트 정수입니다. 실수를 대신하려면 추가 정보가 필요합니다.

> **정의 (Definition): 양자화**
> 양자화는 실수 값을 비트 수가 적은 정수로 저장하고, 다시 되돌리는 규칙을 함께 두는 방법입니다. 흔한 규칙은 $r = S(q - Z)$ 입니다. 여기서 $r$ 값은 실수, $q$ 값은 정수, 양수인 $S$ 값은 **스케일**(scale), $Z$ 값은 0에 해당하는 정수인 **영점**(zero point)입니다(Jacob et al., 2018).

> **단순화 (Simplification):** 여기서는 미리 살펴보기만 합니다. 학습에 어떤 형식을 쓸지, 정확도를 어떻게 지킬지는 12-07과 14-03에서 다룹니다.

## 수학적 기초

비트가 $b_{n-1} \dots b_1 b_0$ 인 $n$ 비트 부호 없는 수의 값은 다음과 같습니다.

$$
\sum_{i=0}^{n-1} b_i 2^i
$$

말로 풀면, 1이 있는 위치 $i$ 마다 $2^i$ 값을 더합니다. 2의 보수에서는 가장 왼쪽 항을 더하지 않고 뺍니다.

$$
-b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i
$$

부호 비트가 $s$, 저장된 지수가 $e$, 소수 부분이 $f$ 인 보통(정규) binary32 수의 값은 다음과 같습니다.

$$
(-1)^s \times (1 + f) \times 2^{e - 127}
$$

말로 풀면, 부호 곱하기 암묵적인 1로 시작하는 유효숫자 곱하기 2의 거듭제곱입니다. 저장하는 지수를 음수가 아닌 수로 만들려고 127을 뺍니다(Goldberg, 1991; Matthews et al., 2020). 0, 아주 작은 수, 무한대, NaN은 따로 정한 지수 값을 쓰며 이 식을 따르지 않습니다.

0을 포함하고 폭이 있는 범위, 곧 $r_{\min} \le 0 \le r_{\max}$ 이고 $r_{\min} < r_{\max}$ 인 범위의 값을 int8로 양자화할 때, 두 수를 고르는 흔한 방법 하나는 다음과 같습니다.

$$
S = \frac{r_{\max} - r_{\min}}{255}, \qquad Z = \operatorname{round}\left(-128 - \frac{r_{\min}}{S}\right)
$$

$$
q = \operatorname{round}\left(\frac{r}{S}\right) + Z
$$

말로 풀면, 범위를 255개의 같은 간격으로 나누고 각 값이 가장 가까운 간격을 찾습니다. 범위가 0을 포함하므로 영점 $Z$ 값은 −128부터 127 안에 있습니다. 데이터에 0이 들어 있지 않으면 먼저 범위를 0까지 넓힙니다. −128부터 127을 벗어난 양자화 결과는 이 범위로 잘라 냅니다.

## 단계별 설명

### 이진수와 십진수 바꾸기

이진수 `101101`은 $32 + 8 + 4 + 1 = 45$ 입니다. 거꾸로 바꾸려면 2로 반복해서 나누고 나머지를 마지막부터 읽습니다. 45 → 몫 22 나머지 1, 몫 11 나머지 0, 몫 5 나머지 1, 몫 2 나머지 1, 몫 1 나머지 0, 몫 0 나머지 1이며, 거꾸로 읽으면 `101101`입니다.

### 한 바이트, 두 가지 뜻

비트 `11010110`은 부호 없는 수로는 $128 + 64 + 16 + 4 + 2 = 214$ 입니다. 2의 보수로는 $214 - 256 = -42$ 입니다. 어느 뜻인지는 비트만으로는 알 수 없고 프로그램이 정합니다.

### 부동소수점 수 하나

−6.5를 보겠습니다. 음수이므로 $s = 1$ 입니다. 이진수로는 $6.5 = 110.1 = 1.101 \times 2^2$ 입니다. 저장되는 지수는 $2 + 127 = 129$ 로 `10000001`입니다. 소수 부분은 앞의 1 뒤에 오는 `101`이고 그 뒤는 0입니다.

| 부호 | 지수(8비트) | 소수 부분(23비트) |
|---|---|---|
| 1 | 10000001 | 10100000000000000000000 |

### 이웃한 값 사이의 간격

fp16의 소수 부분은 10비트입니다. 2048과 4096 사이에서 이웃한 fp16 값의 간격은 2이므로 2049는 저장할 수 없습니다. 2049는 2048과 2050의 정확히 가운데에 있어 2048로 반올림됩니다("짝수로 반올림" 규칙). 부동소수점 수는 클수록 간격이 넓어집니다.

## 기본 원리부터 구현하기

> **참고:** 프로그램에는 00-02에서 다루지 않는 Python 문법이 있습니다. 02부(프로그래밍 기초, 02-01 파이썬 기초부터)를 아직 공부하지 않았다면 프로그램을 실행해 출력을 예상 출력과 비교하는 것으로 충분합니다. `struct`, 비트 이동, `try`/`except`, 리스트 컴프리헨션 등을 지금 익힐 필요는 없습니다.

### 정수

다음을 `integers.py`로 저장하고 `python3 integers.py`(Windows에서는 `py integers.py`)로 실행합니다.

```python
# 이진수 글자를 정수로 바꾸고 다시 되돌립니다
print(int("101101", 2))
print(bin(45))
print(hex(45))

# 같은 8비트를 두 가지로 읽습니다
bits = 0b11010110
unsigned = bits
signed = bits - 256 if bits >= 128 else bits  # 2의 보수
print("unsigned", unsigned, "signed", signed)


def to_twos_complement(value, width):
    assert -(2 ** (width - 1)) <= value < 2 ** (width - 1)
    return format(value % (2 ** width), "0" + str(width) + "b")


print(to_twos_complement(-42, 8))

# 고정 폭은 한 바퀴 돌아오지만, Python의 int는 그렇지 않습니다
print((127 + 1) % 256, "read as signed:", ((127 + 1) % 256) - 256)
print(2 ** 64 + 1)
```

**예상 출력**

```text
45
0b101101
0x2d
unsigned 214 signed -42
11010110
128 read as signed: -128
18446744073709551617
```

`%`는 나머지를 구하고 `**`는 거듭제곱입니다. 출력의 여섯 번째 줄은 부호 있는 8비트에서 127에 1을 더하면 −128이 됨을 보여 줍니다.

### 부동소수점과 더 작은 형식

`struct` 모듈은 수를 고른 형식의 바이트로 바꿉니다. `f`는 binary32, `e`는 binary16입니다(Python Software Foundation, n.d.-c). `struct`에는 bf16 형식이 없으므로 binary32의 위쪽 16비트를 반올림해 남겨서 만듭니다. 다음을 `floats.py`로 저장합니다.

```python
import struct

# 0.1은 가장 가까운 이진 분수로 저장됩니다
print(format(0.1, ".20f"))
print(0.1 + 0.2 == 0.3, 0.1 + 0.2)


def binary32_fields(x):
    pattern = int.from_bytes(struct.pack(">f", x), "big")
    bits = format(pattern, "032b")
    return bits[0], bits[1:9], bits[9:]


print(binary32_fields(-6.5))


def as_fp16(x):
    return struct.unpack(">e", struct.pack(">e", x))[0]


def as_bf16(x):
    # binary32의 위쪽 16비트를 남기며, 가장 가까운 값으로(가운데면 짝수로) 반올림합니다
    # x 값은 유한하다고 가정합니다
    pattern = int.from_bytes(struct.pack(">f", x), "big")
    kept, dropped = pattern >> 16, pattern & 0xFFFF
    if dropped > 0x8000 or (dropped == 0x8000 and kept % 2 == 1):
        kept += 1
    return struct.unpack(">f", (kept << 16).to_bytes(4, "big"))[0]


for x in [0.1, 2049.0, 1e-8]:
    print(x, "fp16", as_fp16(x), "bf16", as_bf16(x))

try:
    as_fp16(70000.0)
except OverflowError:
    print("70000.0 does not fit in fp16")
print("70000.0 bf16", as_bf16(70000.0))

# int8: 작은 정수와 스케일 하나, 영점 하나를 저장합니다
values = [-1.0, 0.0, 0.5, 2.0]
# 범위는 0을 포함해야 하므로 필요하면 넓힙니다(0이 아닌 값이 있다고 가정합니다)
r_min = min(0.0, min(values))
r_max = max(0.0, max(values))
scale = (r_max - r_min) / 255
zero_point = round(-128 - r_min / scale)
quantized = [max(-128, min(127, round(v / scale) + zero_point)) for v in values]
restored = [scale * (q - zero_point) for q in quantized]
print("scale", round(scale, 6), "zero point", zero_point)
print("int8", quantized)
print("restored", [round(v, 4) for v in restored])
```

**예상 출력**

```text
0.10000000000000000555
False 0.30000000000000004
('1', '10000001', '10100000000000000000000')
0.1 fp16 0.0999755859375 bf16 0.10009765625
2049.0 fp16 2048.0 bf16 2048.0
1e-08 fp16 0.0 bf16 1.0011717677116394e-08
70000.0 does not fit in fp16
70000.0 bf16 70144.0
scale 0.011765 zero point -43
int8 [-128, -43, -1, 127]
restored [-1.0, 0.0, 0.4941, 2.0]
```

눈여겨볼 점은 다음과 같습니다.

- fp16은 소수 비트가 더 많아 bf16보다 0.1에 가깝습니다.
- 아주 작은 값 1e-8은 fp16에서 0이 되지만, 지수 비트가 더 많은 bf16에서는 남습니다.
- 70,000은 fp16에 담기에는 너무 큽니다. bf16은 담을 수 있지만 근삿값입니다.
- int8 양자화 뒤에 0.5는 약 0.4941로 돌아옵니다. 이 차이가 **양자화 오차**입니다.

### 부동소수점 수 비교하기

계산한 float를 `==`로 확인하지 마십시오. 허용 오차를 두고 비교합니다. 예를 들어 `math.isclose(0.1 + 0.2, 0.3)`은 참입니다(Python Software Foundation, n.d.-b). 덧셈 순서에 따라 부동소수점 결과가 달라질 수 있다는 점도 기억하십시오(Goldberg, 1991).

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| `0.1 + 0.2 == 0.3`이 `False` | 십진 소수는 이진수에서 반올림됨 | 허용 오차로 비교합니다(`math.isclose`) |
| 큰 양의 정수가 갑자기 음수가 됨 | 고정 폭 오버플로 | 더 넓은 자료형을 고르거나 범위를 먼저 확인합니다 |
| fp16으로 바꾼 뒤 값이 0이나 무한대가 됨 | fp16 범위를 벗어남 | 범위를 확인하고 bf16이나 fp32를 고려합니다 |
| "bf16은 범위가 넓으니 fp16보다 정확하다"고 생각함 | 범위와 정밀도는 다름 | bf16은 범위가 넓고 정밀도가 낮습니다 |
| int8 값을 실수처럼 읽음 | 스케일과 영점을 버림 | 데이터와 함께 보관합니다 |

## 요약

- 수는 비트로 저장하며, 폭이 정해지면 나타낼 수 있는 값이 제한됩니다.
- 2의 보수는 음의 정수를 나타내고, 고정 폭 정수의 오버플로는 한 바퀴 돌아옵니다.
- 부동소수점 수에는 부호, 지수(범위), 유효숫자(정밀도)가 있습니다.
- 많은 십진 소수는 이진수로 정확하지 않으므로 허용 오차로 비교합니다.
- fp16, bf16, int8은 fp32보다 메모리를 덜 쓰는 대신 범위나 정밀도를 잃습니다.

## 연습 문제

1. ★ `10011010`을 부호 없는 8비트 수로, 그리고 2의 보수로 읽으십시오.
2. ★★ −6을 8비트 2의 보수로 쓰십시오. 부호 없는 200의 비트를 2의 보수로 읽으면 어떤 값입니까?
3. ★★ 수 10,000,000개는 fp32, fp16, int8에서 메모리가 각각 얼마나 필요합니까? 1 MB = 1,048,576바이트로 계산하고, 양자화의 작은 추가 정보는 무시하십시오.
4. ★★★ 값이 0과 10 사이에 있습니다. 위의 int8 규칙으로 $S$ 값과 $Z$ 값을 구한 뒤, 3.3에 해당하는 정수와 되돌린 값을 구하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

부호 없는 수: 128 + 16 + 8 + 2 = 154. 2의 보수: 154 − 256 = −102.

</details>

<details markdown="1">
<summary>풀이 2</summary>

−6 + 256 = 250이므로 `11111010`입니다. 부호 없는 200을 2의 보수로 읽으면 200 − 256 = −56입니다.

</details>

<details markdown="1">
<summary>풀이 3</summary>

fp32는 수 하나에 4바이트를 쓰므로 40,000,000바이트, 약 38.1 MB입니다. fp16은 2바이트를 써서 약 19.1 MB, int8은 1바이트를 써서 약 9.5 MB입니다.

</details>

<details markdown="1">
<summary>풀이 4</summary>

$S = 10/255 \approx 0.039216$ 이고 $Z = -128$ 입니다. $3.3 / S = 84.15$ 를 반올림하면 84이므로 $q = 84 - 128 = -44$ 입니다. 되돌린 값은 $S(-44 + 128) = 84 S \approx 3.2941$ 이고, 오차는 약 0.0059입니다.

</details>

## 참고 문헌

- Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. *ACM Computing Surveys, 23*(1), 5–48. https://doi.org/10.1145/103162.103163 · reprint: https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html
  - Supports: IEEE 754 단정밀도와 배정밀도, 숨은 비트, 바이어스 지수("The IEEE Standard" 절), 무한대와 NaN("Special Quantities" 절), 부동소수점 덧셈이 결합법칙을 따르지 않음(컴파일러 절의 "Optimizers").
- Jacob, B., Kligys, S., Chen, B., Zhu, M., Tang, M., Howard, A., Adam, H., and Kalenichenko, D. (2018). Quantization and training of neural networks for efficient integer-arithmetic-only inference. *2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition*, 2704–2713. https://doi.org/10.1109/CVPR.2018.00286 · https://arxiv.org/abs/1712.05877v1
  - Supports: 아핀 양자화 방식 $r = S(q - Z)$ (2.1절, 식 1).
- Kalamkar, D., Mudigere, D., Mellempudi, N., et al. (2019). *A study of BFLOAT16 for deep learning training* (preprint). arXiv:1905.12322v3. https://arxiv.org/abs/1905.12322v3
  - Supports: FP32, FP16, BFLOAT16의 비트 구성과 가장 큰 값(3절, 표 1).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: 이진수(4.1절), 2의 보수(4.3.2절), 정수 오버플로(4.5절), IEEE 754 32비트 구성(4.8.2절).
- Micikevicius, P., Narang, S., Alben, J., et al. (2018). Mixed precision training. *International Conference on Learning Representations*. arXiv:1710.03740v3. https://arxiv.org/abs/1710.03740v3
  - Supports: FP16의 좁은 범위, 너무 작은 값이 0이 되는 문제, 해결책인 손실 스케일링(3.1–3.3절).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/library/stdtypes.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260913010504/https://docs.python.org/3.14/library/stdtypes.html)
  - Supports: 정수의 정밀도에는 제한이 없음("Numeric Types" 절).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Floating-point arithmetic: Issues and limitations*. https://docs.python.org/3.14/tutorial/floatingpoint.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261021035156/https://docs.python.org/3.14/tutorial/floatingpoint.html)
  - Supports: 0.1은 이진수로 정확하지 않음, Python float는 거의 모든 플랫폼에서 IEEE 754 binary64, `math.isclose`(15장 도입부).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: struct*. https://docs.python.org/3.14/library/struct.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261119202558/https://docs.python.org/3.14/library/struct.html)
  - Supports: 형식 코드 `e`와 `f`는 IEEE 754 binary16과 binary32를 사용함, binary16 구성("Format Characters" 절의 주석).

## 관련 장

- [01-01 컴퓨터의 작동 원리](01-how-computers-work.md)
- [01-03 병렬 처리와 가속기](03-parallelism-and-accelerators.md)
- 12-07 혼합 정밀도와 메모리
- 14-03 양자화

[← 01-01 컴퓨터의 작동 원리](01-how-computers-work.md) · [01부](README.md) · [01-03 병렬 처리와 가속기 →](03-parallelism-and-accelerators.md)
