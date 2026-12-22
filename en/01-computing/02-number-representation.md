# Number representation

[한국어](../../ko/01-computing/02-number-representation.md) · **English**

[← 01-01 How computers work](01-how-computers-work.md) · [Part 01](README.md) · [01-03 Parallelism and accelerators →](03-parallelism-and-accelerators.md)

## Learning objectives

After this chapter you will be able to:

- convert between binary and decimal for small whole numbers
- read and write 8-bit two's complement numbers and explain integer overflow
- name the three fields of a binary floating-point number and decode a simple example
- explain why `0.1 + 0.2 == 0.3` is false, and compare floating-point numbers safely
- compare fp32, fp16, bf16 and int8 by size, range and precision, and quantize a few values to int8

## Prerequisites

- [01-01 How computers work](01-how-computers-work.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python; a central processing unit (CPU) only | About 35 minutes of reading; each program runs in under a second | Python only. No packages and no data |

Use Python 3.10 or later. If you need to install it, follow [the 00-02 setup steps](../00-orientation/02-how-machines-learn.md#install-python-only-if-needed).

## Motivation and intuition

A computer stores everything as **bits**: 0s and 1s. A number has to fit into a fixed number of bits, and that forces a choice. With more bits you can store more values, but each number takes more memory and takes longer to move. AI models hold very many numbers, so the choice of number format changes how much memory a model needs and how accurate its arithmetic is.

Think of a car's mileage counter with only three digits. It can show 000 to 999. Drive one more kilometre after 999 and it shows 000 again. Computer numbers with a fixed width behave in a similar way.

## Key terms

- bit and byte
- two's complement
- overflow
- floating point
- half precision (fp16)
- bfloat16 (bf16)
- quantization

## Concepts and definitions

### Bits, bytes and binary

> **Definition: bit and byte**
> A bit is a value that is 0 or 1. A byte is 8 bits.

In decimal, each position is worth ten times the one to its right. In **binary**, each position is worth twice the one to its right (Matthews et al., 2020). With $n$ bits you can write $2^n$ different patterns. An unsigned (never negative) integer of $n$ bits therefore covers $0$ to $2^n - 1$. One byte covers 0 to 255.

**Hexadecimal** (base 16, written with the prefix `0x`) is a shorter way to write bits: one hex digit stands for four bits.

### Negative integers: two's complement

> **Definition: two's complement**
> In an $n$-bit two's complement number, the leftmost bit is worth $-2^{n-1}$ and the other bits keep their usual positive values (Matthews et al., 2020).

So 8 bits cover −128 to 127. A useful rule: if the unsigned value of 8 bits is 128 or more, subtract 256 to get the signed value.

### Overflow

> **Definition: integer overflow**
> Overflow happens when a result is outside the range that the format can hold. In fixed-width integer arithmetic on typical hardware, the extra bits are lost and the value wraps around (Matthews et al., 2020).

Python's own `int` grows as needed and has unlimited precision (Python Software Foundation, n.d.-a). Fixed widths appear when data is stored in arrays or files, or computed on hardware.

### Floating point

Whole numbers are not enough: we also need values such as 0.001 or 3.5 and very large ones. **Floating point** is like scientific notation, $6.5 = 1.625 \times 2^2$, with a fixed number of bits for each part.

> **Definition: binary floating-point number**
> It has a **sign** bit, an **exponent** that sets the scale, and a **significand** (the fraction part) that sets the digits (Matthews et al., 2020).

The common standard is **IEEE 754**, from the Institute of Electrical and Electronics Engineers (IEEE). Its binary32 ("single precision") format has 1 sign bit, 8 exponent bits and 23 stored fraction bits; binary64 ("double precision") is larger (Goldberg, 1991). Python's `float` is binary64 on almost all platforms (Python Software Foundation, n.d.-b).

Two consequences matter most:

- **Precision is limited.** binary32 keeps 24 significant binary digits and binary64 keeps 53 (Goldberg, 1991). A result that needs more is **rounded**.
- **Range is limited.** A value too large becomes **infinity**, and an invalid operation such as infinity minus infinity gives **NaN** (not a number) (Goldberg, 1991).

The number 0.1 has no exact binary form, just as 1/3 has no exact decimal form, so the computer stores a nearby value (Python Software Foundation, n.d.-b).

### Smaller formats used in AI

The table compares formats (Kalamkar et al., 2019; Python Software Foundation, n.d.-c).

| Format | Sign, exponent, fraction bits | Bytes | Largest finite value (about) |
|---|---|---|---|
| fp32 (binary32) | 1, 8, 23 | 4 | 3.4 × $10^{38}$ |
| fp16 (binary16, half precision) | 1, 5, 10 | 2 | 65,504 |
| bf16 (bfloat16) | 1, 8, 7 | 2 | 3.4 × $10^{38}$ |

- **fp16** has less range and less precision than fp32. Very small values can become zero, which is a known problem when training models and has known remedies (Micikevicius et al., 2018).
- **bf16** keeps fp32's 8 exponent bits, so it has about the same range, but only 7 fraction bits, so it is less precise than fp16 (Kalamkar et al., 2019).
- **int8** is an 8-bit integer, −128 to 127. To stand for real numbers it needs extra information.

> **Definition: quantization**
> Quantization stores real values as integers of few bits, together with the rule that maps them back. A common rule is $r = S(q - Z)$, where $r$ is the real value, $q$ the integer, $S$ a positive **scale** and $Z$ the **zero point**, the integer that stands for 0 (Jacob et al., 2018).

> **Simplification:** This is a preview. Which format to use for training, and how to keep accuracy, are covered in chapters 12-07 and 14-03.

## Mathematical foundations

The value of an $n$-bit unsigned number with bits $b_{n-1} \dots b_1 b_0$ is

$$
\sum_{i=0}^{n-1} b_i 2^i
$$

In words: add $2^i$ for every position $i$ that holds a 1. For two's complement, the leftmost term is subtracted instead:

$$
-b_{n-1} 2^{n-1} + \sum_{i=0}^{n-2} b_i 2^i
$$

For an ordinary (normal) binary32 number with sign bit $s$, stored exponent $e$ and fraction $f$, the value is

$$
(-1)^s \times (1 + f) \times 2^{e - 127}
$$

In words: the sign, times a significand that starts with an implied 1, times a power of two. The 127 is subtracted so that the stored exponent can be a non-negative number (Goldberg, 1991; Matthews et al., 2020). Zero, very tiny numbers, infinity and NaN use reserved exponent values and do not follow this formula.

For int8 quantization of a range from $r_{\min}$ to $r_{\max}$ that includes 0 and has some width ($r_{\min} \le 0 \le r_{\max}$ and $r_{\min} < r_{\max}$), one common way to choose the two numbers is

$$
S = \frac{r_{\max} - r_{\min}}{255}, \qquad Z = \operatorname{round}\left(-128 - \frac{r_{\min}}{S}\right)
$$

$$
q = \operatorname{round}\left(\frac{r}{S}\right) + Z
$$

In words: divide the range into 255 equal steps, and find which step each value is nearest. Because the range includes 0, the zero point $Z$ lies in −128 to 127. If the data does not include 0, first widen the range until it does. Quantized results outside −128 to 127 are clipped to that range.

## Step by step

### Binary to decimal and back

`101101` in binary is $32 + 8 + 4 + 1 = 45$. To go back, divide by 2 repeatedly and read the remainders from last to first: 45 → 22 r 1, 11 r 0, 5 r 1, 2 r 1, 1 r 0, 0 r 1, which reads `101101`.

### One byte, two meanings

The bits `11010110` are $128 + 64 + 16 + 4 + 2 = 214$ as an unsigned number. As two's complement they are $214 - 256 = -42$. The bits do not say which meaning is intended. The program decides.

### A floating-point number

Take −6.5. It is negative, so $s = 1$. In binary, $6.5 = 110.1 = 1.101 \times 2^2$. The stored exponent is $2 + 127 = 129$, which is `10000001`. The fraction is what follows the leading 1: `101` followed by zeros.

| Sign | Exponent (8 bits) | Fraction (23 bits) |
|---|---|---|
| 1 | 10000001 | 10100000000000000000000 |

### Spacing between neighbours

fp16 has 10 fraction bits. Between 2048 and 4096 the neighbouring fp16 values are 2 apart, so 2049 cannot be stored. It lies exactly halfway between 2048 and 2050 and is rounded to 2048 (the rule "round half to even"). The larger a floating-point number, the wider the gaps.

## Implementation from first principles

> **Note:** The programs use some Python that 00-02 does not teach. If you have not studied Part 02 (Programming Fundamentals, starting at 02-01 Python basics), run each program and compare what it prints with the expected output. You do not need to master `struct`, bit shifts, `try`/`except` or list comprehensions yet.

### Integers

Save this as `integers.py` and run it with `python3 integers.py` (on Windows, `py integers.py`).

```python
# Binary text to integer, and back
print(int("101101", 2))
print(bin(45))
print(hex(45))

# The same 8 bits read in two ways
bits = 0b11010110
unsigned = bits
signed = bits - 256 if bits >= 128 else bits  # two's complement
print("unsigned", unsigned, "signed", signed)


def to_twos_complement(value, width):
    assert -(2 ** (width - 1)) <= value < 2 ** (width - 1)
    return format(value % (2 ** width), "0" + str(width) + "b")


print(to_twos_complement(-42, 8))

# Fixed width wraps around; Python's own int does not
print((127 + 1) % 256, "read as signed:", ((127 + 1) % 256) - 256)
print(2 ** 64 + 1)
```

**Expected output**

```text
45
0b101101
0x2d
unsigned 214 signed -42
11010110
128 read as signed: -128
18446744073709551617
```

`%` gives the remainder, and `**` means "to the power of". Line six of the output shows that adding 1 to 127 in 8 signed bits gives −128.

### Floating point and smaller formats

The `struct` module converts numbers to bytes in a chosen format: `f` is binary32 and `e` is binary16 (Python Software Foundation, n.d.-c). There is no bf16 format in `struct`, so we make one from binary32 by keeping its top 16 bits, with rounding. Save this as `floats.py`.

```python
import struct

# 0.1 is stored as the nearest binary fraction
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
    # Keep the top 16 bits of binary32, rounding to nearest, ties to even
    # Assumes x is finite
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

# int8: store small integers plus one scale and one zero point
values = [-1.0, 0.0, 0.5, 2.0]
# The range must include 0, so widen it if needed (assumes some value is not 0)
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

**Expected output**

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

What to notice:

- fp16 is closer to 0.1 than bf16, because it has more fraction bits.
- The tiny value 1e-8 becomes 0 in fp16 but survives in bf16, because bf16 has more exponent bits.
- 70,000 is too large for fp16. bf16 can hold it, but only approximately.
- After int8 quantization, 0.5 comes back as about 0.4941. The difference is **quantization error**.

### Comparing floating-point numbers

Do not test computed floats with `==`. Use a tolerance, for example `math.isclose(0.1 + 0.2, 0.3)`, which is true (Python Software Foundation, n.d.-b). Also remember that the order of additions can change a floating-point result (Goldberg, 1991).

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| `0.1 + 0.2 == 0.3` is `False` | Decimal fractions are rounded in binary | Compare with a tolerance (`math.isclose`) |
| A large positive integer suddenly becomes negative | Fixed-width overflow | Choose a wider type or check the range first |
| Values become 0 or infinity after converting to fp16 | Outside fp16's range | Check the range; consider bf16 or fp32 |
| "bf16 is more accurate than fp16 because it has a wider range" | Range and precision are different | bf16: more range, less precision |
| int8 values are read as real numbers | The scale and zero point were dropped | Keep them with the data |

## Summary

- Numbers are stored as bits, and a fixed width limits which values exist.
- Two's complement represents negative integers; overflow wraps around in fixed-width integers.
- A floating-point number has a sign, an exponent (range) and a significand (precision).
- Many decimal fractions are not exact in binary, so compare with a tolerance.
- fp16, bf16 and int8 use less memory than fp32, at a cost in range or precision.

## Exercises

1. ★ Read `10011010` as an unsigned 8-bit number and as two's complement.
2. ★★ Write −6 in 8-bit two's complement. Which value do the bits of unsigned 200 have when read as two's complement?
3. ★★ How much memory do 10,000,000 numbers need in fp32, fp16 and int8? Use 1 MB = 1,048,576 bytes and ignore the small extra information of quantization.
4. ★★★ Values lie between 0 and 10. With the int8 rules above, find $S$ and $Z$, then the integer for 3.3 and the value you get back.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

Unsigned: 128 + 16 + 8 + 2 = 154. Two's complement: 154 − 256 = −102.

</details>

<details markdown="1">
<summary>Solution 2</summary>

−6 + 256 = 250, which is `11111010`. Unsigned 200 read as two's complement is 200 − 256 = −56.

</details>

<details markdown="1">
<summary>Solution 3</summary>

fp32 uses 4 bytes each: 40,000,000 bytes, about 38.1 MB. fp16 uses 2 bytes: about 19.1 MB. int8 uses 1 byte: about 9.5 MB.

</details>

<details markdown="1">
<summary>Solution 4</summary>

$S = 10/255 \approx 0.039216$ and $Z = -128$. Then $3.3 / S = 84.15$, which rounds to 84, so $q = 84 - 128 = -44$. Restored: $S(-44 + 128) = 84 S \approx 3.2941$. The error is about 0.0059.

</details>

## References

- Goldberg, D. (1991). What every computer scientist should know about floating-point arithmetic. *ACM Computing Surveys, 23*(1), 5–48. https://doi.org/10.1145/103162.103163 · reprint: https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html
  - Supports: IEEE 754 single and double precision, hidden bit, biased exponent (section "The IEEE Standard"); infinities and NaN (section "Special Quantities"); floating-point addition is not associative (section on compilers, "Optimizers").
- Jacob, B., Kligys, S., Chen, B., Zhu, M., Tang, M., Howard, A., Adam, H., and Kalenichenko, D. (2018). Quantization and training of neural networks for efficient integer-arithmetic-only inference. *2018 IEEE/CVF Conference on Computer Vision and Pattern Recognition*, 2704–2713. https://doi.org/10.1109/CVPR.2018.00286 · https://arxiv.org/abs/1712.05877v1
  - Supports: the affine quantization scheme $r = S(q - Z)$ (Sec. 2.1, Eq. 1).
- Kalamkar, D., Mudigere, D., Mellempudi, N., et al. (2019). *A study of BFLOAT16 for deep learning training* (preprint). arXiv:1905.12322v3. https://arxiv.org/abs/1905.12322v3
  - Supports: the bit layouts and largest values of FP32, FP16 and BFLOAT16 (Sec. 3, Table 1).
- Matthews, S. J., Newhall, T., and Webb, K. C. (2020). *Dive into systems*. Dive into Systems, LLC. https://diveintosystems.org/book/index.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260310083111/https://diveintosystems.org/book/index.html)
  - Supports: binary numbers (Sec. 4.1); two's complement (Sec. 4.3.2); integer overflow (Sec. 4.5); the IEEE 754 32-bit layout (Sec. 4.8.2).
- Micikevicius, P., Narang, S., Alben, J., et al. (2018). Mixed precision training. *International Conference on Learning Representations*. arXiv:1710.03740v3. https://arxiv.org/abs/1710.03740v3
  - Supports: the limited range of FP16, values too small becoming zero, and loss scaling as a remedy (Secs. 3.1–3.3).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/library/stdtypes.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20260913010504/https://docs.python.org/3.14/library/stdtypes.html)
  - Supports: integers have unlimited precision (section "Numeric Types").
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Floating-point arithmetic: Issues and limitations*. https://docs.python.org/3.14/tutorial/floatingpoint.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261021035156/https://docs.python.org/3.14/tutorial/floatingpoint.html)
  - Supports: 0.1 is not exact in binary, Python floats map to IEEE 754 binary64 on almost all platforms, and `math.isclose` (Ch. 15, introduction).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: struct*. https://docs.python.org/3.14/library/struct.html (accessed 2026-12-22) · [archived copy](https://web.archive.org/web/20261119202558/https://docs.python.org/3.14/library/struct.html)
  - Supports: format codes `e` and `f` use IEEE 754 binary16 and binary32; the binary16 layout (section "Format Characters", notes).

## Related chapters

- [01-01 How computers work](01-how-computers-work.md)
- [01-03 Parallelism and accelerators](03-parallelism-and-accelerators.md)
- 12-07 Mixed precision and memory
- 14-03 Quantization

[← 01-01 How computers work](01-how-computers-work.md) · [Part 01](README.md) · [01-03 Parallelism and accelerators →](03-parallelism-and-accelerators.md)
