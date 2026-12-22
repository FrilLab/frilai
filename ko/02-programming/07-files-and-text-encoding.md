# 파일과 문자 인코딩

**한국어** · [English](../../en/02-programming/07-files-and-text-encoding.md)

[← 02-06 디버깅과 테스트](06-debugging-and-testing.md) · [02부](README.md) · [02-08 성능 기초 →](08-performance-basics.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- 인코딩과 줄 끝 문자를 명시해 텍스트 파일을 쓰고 읽기
- 문자, 코드 포인트, 바이트를 구별하고 UTF-8로 인코딩하고 디코딩하기
- 기록을 CSV(comma-separated values)와 JSON(JavaScript Object Notation)으로 저장하고 불러오기
- 이진 파일 쓰고 읽기
- 똑같아 보이는 한글 문자열 두 개가 왜 다를 수 있는지 설명하고 정규화하기

## 선수 지식

- [02-02 파이썬 자료 구조](02-python-data-structures.md)

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| T0(Python 표준 라이브러리만 사용) | Python 3.10 이상을 실행할 수 있는 컴퓨터, 중앙 처리 장치(central processing unit, CPU)만 사용 | 읽기와 연습 문제에 약 40분(추정) | Python 인터프리터만 |

## 시작하기 전에

[00-02](../00-orientation/02-how-machines-learn.md#터미널을-열고-python-확인하기)의 Python 설정을 사용하십시오. `mkdir frilai-02-07`과 `cd frilai-02-07`을 차례로 입력해 폴더를 만들고, 각 파일을 `python3 <파일 이름>`(Windows에서는 `py <파일 이름>`)으로 실행하십시오. 프로그램은 그 폴더에 작은 파일을 만들며, 같은 이름의 파일이 있으면 덮어씁니다.

## 동기와 직관

프로그램이 끝나면 변수는 사라집니다. **파일**(file)은 데이터를 디스크에 남겨서 다음 실행이나 다른 프로그램이 쓸 수 있게 합니다. 학습 데이터, 모델 설정, 결과는 모두 파일에 담깁니다.

디스크는 바이트라고 부르는 0부터 255까지의 숫자만 저장합니다. 글자는 저장하지 않습니다. 그래서 텍스트를 저장하려면 어떤 숫자가 어떤 글자를 나타내는지 정해야 합니다. 쓰는 쪽과 읽는 쪽이 다르게 정하면 글자가 깨지거나 프로그램이 멈춥니다. 한국어 텍스트에서는 이 문제를 자주 만납니다. 여기에 한 가지가 더 있습니다. 같은 음절을 두 가지 방식으로 저장할 수 있다는 것입니다.

## 핵심 용어

- 바이트(byte)
- 텍스트 파일(text file)
- 이진 파일(binary file)
- 코드 포인트(code point)
- 문자 인코딩(character encoding)
- UTF-8
- CSV
- JSON
- 유니코드 정규화(Unicode normalization, NFC와 NFD)

## 개념과 정의

> **정의 (Definition): 바이트, 텍스트 파일, 이진 파일**
> 바이트(byte)는 8비트 묶음이며 0부터 255까지의 정수 하나를 담습니다. Python은 파일을 문자열을 읽고 쓰는 텍스트 모드나, 바이트를 읽고 쓰는 이진 모드로 엽니다(Python Software Foundation, n.d.-a). 이 책에서 텍스트 파일(text file)은 문자로 읽도록 만든 파일이고, 이진 파일(binary file)은 그 밖의 파일입니다.

### 텍스트 파일 쓰고 읽기

`open`은 `with` 문 안에서 사용합니다. 블록이 끝나면 파일이 자동으로 닫힙니다(Python Software Foundation, n.d.-a). 아래 내용을 `write_read.py`로 저장합니다.

```python
with open("fruits.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("apple\n")
    f.write("banana\n")

with open("fruits.txt", "a", encoding="utf-8", newline="\n") as f:
    f.write("cherry\n")  # "a"는 끝에 덧붙입니다

with open("fruits.txt", "r", encoding="utf-8") as f:
    for line in f:  # 한 줄씩 읽으므로 큰 파일도 괜찮습니다
        print(line.rstrip("\n"))
```

**예상 출력**

```text
apple
banana
cherry
```

`rstrip("\n")`은 줄 끝의 줄바꿈 문자를 없앱니다. 모드 `"w"`는 파일을 새로 만들며, 이미 있으면 **내용을 지웁니다**. `"a"`는 끝에 덧붙이고, `"r"`은 읽습니다.

[02-02](02-python-data-structures.md)에서 배운 `enumerate`는 `enumerate(items, start=1)`처럼 다른 수부터 셀 수도 있습니다.

두 인자는 습관처럼 적어야 합니다.

- `encoding="utf-8"`. 적지 않으면 기본값이 컴퓨터 설정에 따라 달라지므로(Python Software Foundation, n.d.-b), 한 컴퓨터에서 쓴 파일이 다른 컴퓨터에서 제대로 읽히지 않을 수 있습니다.
- 쓸 때의 `newline="\n"`. 기본 설정에서 Windows는 `\n`을 `\r\n` 두 문자로 바꿉니다(Python Software Foundation, n.d.-b). 줄 끝 문자를 적으면 어디에서나 같은 바이트가 됩니다.

```python
with open("unix.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("a\nb\n")
with open("windows.txt", "w", encoding="utf-8", newline="\r\n") as f:
    f.write("a\nb\n")

for name in ["unix.txt", "windows.txt"]:
    with open(name, "rb") as f:  # "rb": 바이트를 그대로 읽습니다
        print(name, f.read())
```

**예상 출력**

```text
unix.txt b'a\nb\n'
windows.txt b'a\r\nb\r\n'
```

### 문자와 코드 포인트

> **정의 (Definition): 코드 포인트**
> 코드 포인트(code point)는 유니코드 표준이 문자나 그 밖의 텍스트 단위에 사용하는 번호입니다. 0부터 16진수 10FFFF까지이며 `U+D55C`처럼 씁니다(Unicode Consortium, 2024).

Python 문자열은 코드 포인트의 나열입니다(Python Software Foundation, n.d.-c). `ord`는 문자의 코드 포인트를 알려 주고 `chr`는 그 반대입니다. 아래 내용을 `code_points.py`로 저장합니다. 위의 `import` 줄과 `reconfigure` 줄은 어느 운영 체제에서나 한글 출력이 같게 동작하도록 합니다(Python Software Foundation, n.d.-d).

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")

for character in ["A", "é", "한", "🙂"]:
    number = ord(character)
    print(character, number, f"U+{number:04X}")

print(chr(0xD55C), chr(65))  # 0x는 16진수를 나타냅니다
```

**예상 출력**

```text
A 65 U+0041
é 233 U+00E9
한 54620 U+D55C
🙂 128578 U+1F642
한 A
```

문자열 안에서 `\u` 뒤에 16진수 네 자리, 또는 `\U` 뒤에 여덟 자리를 쓰면 그 코드 포인트의 문자를 나타냅니다. `"\uac00"`은 `가`입니다.

`f"{number:04X}"`는 수를 16진수로, 최소 네 자리로 씁니다.

### UTF-8

> **정의 (Definition): 문자 인코딩과 UTF-8**
> 문자 인코딩(character encoding)은 코드 포인트를 바이트로, 바이트를 다시 코드 포인트로 바꾸는 규칙입니다. UTF-8(UTF는 Unicode Transformation Format의 약자)은 코드 포인트 하나에 1바이트에서 4바이트를 쓰는 인코딩이며, 0부터 127까지의 코드 포인트는 ASCII(American Standard Code for Information Interchange)와 같은 1바이트로 인코딩합니다(Yergeau, 2003).

| 코드 포인트 | 바이트 수 | 예 |
|---|---|---|
| U+0000–U+007F | 1 | 영문자, 숫자 |
| U+0080–U+07FF | 2 | é, 그리스 문자 |
| U+0800–U+FFFF | 3 | 한글 음절 |
| U+10000–U+10FFFF | 4 | 대부분의 이모지 |

`encode`는 문자열을 바이트로 바꾸고 `decode`는 바이트를 다시 문자열로 바꿉니다. 아래 내용을 `utf8.py`로 저장합니다.

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")

for text in ["A", "é", "한", "🙂"]:
    data = text.encode("utf-8")
    print(text, len(text), len(data), data.hex(" "))

data = "한글".encode("utf-8")
print(data)
print(data.decode("utf-8"))
```

**예상 출력**

```text
A 1 1 41
é 1 2 c3 a9
한 1 3 ed 95 9c
🙂 1 4 f0 9f 99 82
b'\xed\x95\x9c\xea\xb8\x80'
한글
```

문자열의 `len`은 코드 포인트 수를 셉니다. 바이트의 `len`은 바이트 수를 셉니다. 한글 음절은 뒤의 수가 앞의 수의 세 배이며, 크기 제한이 바이트로 주어질 때는 이 차이가 중요합니다.

잘못된 인코딩으로 디코딩하면 실패하거나 엉뚱한 글자가 나옵니다. `cp949`는 예전부터 쓰던 한국어 인코딩입니다. 다음 프로그램은 `cp949`로 쓴 파일을 UTF-8로 읽습니다. `wrong_encoding.py`로 저장합니다.

<!-- ci: expect-error=UnicodeDecodeError -->
```python
with open("old.txt", "w", encoding="cp949", newline="\n") as f:
    f.write("\ud55c\uae00\n")  # "한글"의 두 음절입니다

with open("old.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

보고의 마지막 줄은 다음과 같습니다.

```text
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xc7 in position 0: invalid continuation byte
```

해결 방법은 파일을 쓸 때 사용한 인코딩, 즉 `encoding="cp949"`로 읽은 다음 UTF-8로 다시 저장하는 것입니다. `errors="replace"`를 넘기면 읽지 못한 자리에 `�`를 넣어 오류를 없애지만, 프로그램 안에서는 원래 글자를 잃게 됩니다(Python Software Foundation, n.d.-e).

어떤 프로그램은 UTF-8 파일 맨 앞에 **바이트 순서 표식**(byte order mark, BOM)이라는 3바이트를 덧붙입니다. 인코딩 `"utf-8-sig"`는 읽을 때 이것을 제거합니다(Python Software Foundation, n.d.-e). 아래 내용을 `bom.py`로 저장합니다.

```python
with open("bom.csv", "w", encoding="utf-8-sig", newline="\n") as f:
    f.write("name,count\n")

with open("bom.csv", "rb") as f:
    print(f.read())

with open("bom.csv", "r", encoding="utf-8") as f:
    print(ascii(f.readline()))  # ascii()는 보이지 않는 문자를 드러냅니다

with open("bom.csv", "r", encoding="utf-8-sig") as f:
    print(ascii(f.readline()))
```

**예상 출력**

```text
b'\xef\xbb\xbfname,count\n'
'\ufeffname,count\n'
'name,count\n'
```

표의 첫 번째 열 이름이 맞아 보이는데 일치하지 않는다면 BOM을 확인하십시오.

### CSV

> **정의 (Definition): CSV**
> CSV(comma-separated values)는 표를 위한 텍스트 형식입니다. 한 줄에 기록 하나를 쓰고 필드는 쉼표로 구분합니다. 쉼표, 큰따옴표, 줄바꿈이 든 필드는 큰따옴표로 감쌉니다(Shafranovich, 2005).

`csv` 모듈을 사용하십시오. 쉼표에서 직접 자르면 따옴표로 감싼 필드에서 틀립니다. 모듈이 줄 끝 문자를 직접 관리하도록 파일은 `newline=""`로 엽니다(Python Software Foundation, n.d.-f). 아래 내용을 `table.py`로 저장합니다.

```python
import csv
import sys

sys.stdout.reconfigure(encoding="utf-8")

rows = [
    {"word": "사과", "count": 3, "note": "red, sweet"},
    {"word": "배", "count": 5, "note": 'also means "boat"'},
]

with open("words.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["word", "count", "note"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

with open("words.csv", "r", encoding="utf-8", newline="") as f:
    print(f.read(), end="")

with open("words.csv", "r", encoding="utf-8", newline="") as f:
    for row in csv.DictReader(f):
        print(row["word"], repr(row["count"]), row["note"])
```

**예상 출력**

```text
word,count,note
사과,3,"red, sweet"
배,5,"also means ""boat"""
사과 '3' red, sweet
배 '5' also means "boat"
```

`print(..., end="")`의 `end=""`는 `print`가 줄바꿈을 덧붙이지 않게 하고, `repr`는 값을 따옴표까지 포함해 보여 줍니다. CSV에서 읽은 값은 모두 **문자열**입니다. 개수는 `3`이 아니라 `'3'`으로 돌아옵니다. `int`로 직접 바꾸십시오. 여기서는 `lineterminator="\n"`을 지정했습니다. 모듈의 기본값은 `\r\n`이며(Python Software Foundation, n.d.-f), CSV 설명 문서도 이것을 사용합니다(Shafranovich, 2005).

### JSON

> **정의 (Definition): JSON**
> JSON(JavaScript Object Notation)은 객체, 배열, 문자열, 숫자, `true`, `false`, `null`로 이루어진 중첩 데이터를 위한 텍스트 형식입니다(Bray, 2017).

설정처럼 안에 다른 것이 겹쳐 들어가는 기록에 알맞습니다. 아래 내용을 `settings.py`로 저장합니다.

```python
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")

settings = {"name": "모델", "sizes": (8, 16), "shuffle": True, "seed": None, 1: "one"}

with open("settings.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(settings, f, ensure_ascii=False, indent=2)
    f.write("\n")

with open("settings.json", "r", encoding="utf-8") as f:
    print(f.read(), end="")

with open("settings.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded)
print(json.dumps("모델"))  # 기본값: ASCII가 아닌 문자는 \u 표기로 바뀝니다
```

**예상 출력**

```text
{
  "name": "모델",
  "sizes": [
    8,
    16
  ],
  "shuffle": true,
  "seed": null,
  "1": "one"
}
{'name': '모델', 'sizes': [8, 16], 'shuffle': True, 'seed': None, '1': 'one'}
"\ubaa8\ub378"
```

`settings`와 `loaded`를 비교해 보십시오. 튜플은 리스트가 되어 돌아왔고, 키 `1`은 문자열 `"1"`이 되었습니다(Python Software Foundation, n.d.-g). `True`와 `None`은 `true`와 `null`로 저장됩니다. 시스템 사이에서 주고받는 JSON은 UTF-8이어야 합니다(Bray, 2017).

### 이진 파일

이진 파일에는 프로그램이 뜻을 정한 바이트가 담깁니다. 작고 정확하지만 텍스트 편집기로는 읽을 수 없습니다. `struct` 모듈은 수를 정해진 개수의 바이트로 바꿉니다(Python Software Foundation, n.d.-h).

다음 프로그램은 작은 형식을 하나 만듭니다. 파일을 식별하는 4바이트, 뒤따르는 수의 개수, 그리고 수들입니다. `binary.py`로 저장합니다.

```python
import struct

values = [3, 500, 65535]
with open("values.bin", "wb") as f:  # 이진 모드에는 encoding도 newline도 없습니다
    f.write(b"NUM1")
    f.write(struct.pack("<I", len(values)))  # <: 리틀 엔디언, I: 4바이트
    f.write(struct.pack(f"<{len(values)}H", *values))  # H: 하나에 2바이트

with open("values.bin", "rb") as f:
    data = f.read()
print(len(data), data.hex(" "))

if data[:4] != b"NUM1":
    raise ValueError("not a NUM1 file")
count = struct.unpack("<I", data[4:8])[0]
numbers = struct.unpack(f"<{count}H", data[8:])
print(count, list(numbers))
```

**예상 출력**

```text
14 4e 55 4d 31 03 00 00 00 03 00 f4 01 ff ff
3 [3, 500, 65535]
```

크기는 4 + 4 + 3 × 2 = 14바이트입니다. **리틀 엔디언**(little-endian)은 낮은 자리 바이트가 먼저 온다는 뜻입니다. 그래서 16진수로 `01 f4`인 500이 `f4 01`로 나타납니다. `<`로 바이트 순서를 지정하면 어느 컴퓨터에서나 같은 파일이 됩니다(Python Software Foundation, n.d.-h). `b"NUM1"`처럼 앞에 `b`를 붙인 리터럴은 바이트 값이며, `*values`는 리스트의 항목을 각각의 인자로 넘깁니다.

> **주의:** Python의 `pickle` 모듈은 거의 모든 객체를 이진 파일로 저장합니다. 하지만 pickle 파일을 불러오면 만든 사람이 넣어 둔 코드가 무엇이든 실행될 수 있습니다(Python Software Foundation, n.d.-a). 믿을 수 없는 곳에서 온 파일은 절대 불러오지 마십시오.

### 한글 정규화

유니코드에서는 한글 음절을 두 가지로 쓸 수 있습니다. 완성된 음절 하나로 쓰거나, 음절을 이루는 자음과 모음 글자인 **자모**(jamo)의 나열로 씁니다. 화면에는 똑같이 보이지만 코드 포인트의 나열은 서로 다릅니다.

> **정의 (Definition): 정준 동치와 정규화 형식**
> 두 나열이 같은 텍스트를 나타내어 항상 똑같이 보이고 똑같이 동작해야 하면 정준 동치(canonically equivalent)라고 합니다. 정규화(normalization)는 텍스트를 정한 형식 하나로 고쳐 씁니다. **NFD**(Normalization Form D)는 문자를 분해합니다. **NFC**(Normalization Form C)는 분해한 다음 조합합니다(Unicode Consortium, 2026).

아래 내용을 `normalize.py`로 저장합니다.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

composed = unicodedata.normalize("NFC", "한글")
decomposed = unicodedata.normalize("NFD", composed)

print(composed, decomposed)
print(len(composed), len(decomposed))
print(composed == decomposed)
print([f"U+{ord(c):04X}" for c in composed])
print([f"U+{ord(c):04X}" for c in decomposed])
print(len(composed.encode("utf-8")), len(decomposed.encode("utf-8")))
print(unicodedata.normalize("NFC", decomposed) == composed)
```

**예상 출력**

```text
한글 한글
2 6
False
['U+D55C', 'U+AE00']
['U+1112', 'U+1161', 'U+11AB', 'U+1100', 'U+1173', 'U+11AF']
6 18
True
```

화면에서는 둘이 똑같아 보이지만 `==`은 다르다고 하고, 길이도 크기도 다릅니다. 검색, 딕셔너리 키, 집합은 둘을 서로 다른 단어로 취급합니다. 그러므로 **텍스트는 프로그램에 들어올 때 한 번**, 정해 둔 형식으로 **정규화하십시오**. 저장하는 텍스트에는 NFC를 흔히 씁니다.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

word = "사과"
words = [word, unicodedata.normalize("NFD", word)]
print(len(set(words)))
print(len({unicodedata.normalize("NFC", w) for w in words}))
```

**예상 출력**

```text
2
1
```

`ㄱ`(U+3131)처럼 홀로 쓰는 글자는 호환용 자모(compatibility jamo)라는 세 번째 종류입니다. NFC와 NFD는 이것을 그대로 둡니다. NFKC와 NFKD(Normalization Form KC, KD이며 K는 호환을 뜻합니다)는 호환용 문자까지 바꾸는데(Unicode Consortium, 2026), 원하는 것보다 많이 바뀔 수 있으므로 목적이 분명할 때만 사용하십시오.

## 수학적 기초

완성형 한글 음절은 수식에 따라 배열되어 있습니다(Unicode Consortium, 2024). 초성은 19개, 중성은 21개, 종성 자리는 28가지(자음 27개 또는 없음)입니다. 번호를 $l$은 0부터 18까지, $v$는 0부터 20까지, $t$는 0부터 27까지 붙이며, $t = 0$은 받침이 없다는 뜻입니다. 음절의 코드 포인트 $s$는 다음과 같습니다.

$$
s = 44032 + (21 l + v) \times 28 + t
$$

44032는 첫 음절 `가`의 코드 포인트 U+AC00입니다. 말로 풀면, 초성마다 21 × 28 = 588개 음절의 구역이 있고, 그 안에서 중성마다 28개씩 차지합니다. 모두 19 × 588 = 11172개입니다.

`한`의 경우 초성 ㅎ은 18번, 중성 ㅏ는 0번, 종성 ㄴ은 4번입니다. 따라서 $s = 44032 + (21 \times 18 + 0) \times 28 + 4 = 54620$이며, 이는 U+D55C입니다.

나눗셈과 나머지를 사용하면 수식을 거꾸로 풀 수 있습니다. 아래 내용을 `syllables.py`로 저장합니다.

```python
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")


def split_syllable(syllable):
    index = ord(syllable) - 0xAC00
    lead, rest = divmod(index, 588)  # 몫과 나머지
    vowel, tail = divmod(rest, 28)
    return lead, vowel, tail


for syllable in ["가", "한", "글"]:
    lead, vowel, tail = split_syllable(syllable)
    jamo = chr(0x1100 + lead) + chr(0x1161 + vowel)
    if tail:  # 0은 받침이 없다는 뜻입니다
        jamo = jamo + chr(0x11A7 + tail)
    print(syllable, lead, vowel, tail, jamo == unicodedata.normalize("NFD", syllable))
```

**예상 출력**

```text
가 0 0 0 True
한 18 0 4 True
글 0 18 8 True
```

## 단계별 설명

`가`(U+AC00)를 손으로 UTF-8로 인코딩해 보겠습니다. 3바이트 범위에 속하며 형태는 `1110xxxx 10xxxxxx 10xxxxxx`입니다(Yergeau, 2003).

1. AC00을 2진수 16자리로 씁니다. `1010110000000000`
2. 4자리, 6자리, 6자리로 자릅니다. `1010`, `110000`, `000000`
3. 형태에 끼워 넣습니다. `11101010 10110000 10000000`
4. 16진수로는 `ea b0 80`입니다.

```python
print(format(0xAC00, "016b"))
print("가".encode("utf-8").hex(" "))
```

**예상 출력**

```text
1010110000000000
ea b0 80
```

## 기본 원리부터 구현하기

같은 절차를 모든 코드 포인트에 쓰는 함수로 만듭니다. `>> 6`은 2진수의 아래 6자리를 버리고, `& 0x3F`는 아래 6자리만 남기며, `|`는 정해진 앞부분과 합칩니다. 아래 내용을 `my_utf8.py`로 저장합니다.

```python
def utf8_encode(number):
    if number < 0x80:
        return bytes([number])
    if number < 0x800:
        return bytes([0xC0 | (number >> 6), 0x80 | (number & 0x3F)])
    if number < 0x10000:
        return bytes([0xE0 | (number >> 12),
                      0x80 | ((number >> 6) & 0x3F),
                      0x80 | (number & 0x3F)])
    return bytes([0xF0 | (number >> 18),
                  0x80 | ((number >> 12) & 0x3F),
                  0x80 | ((number >> 6) & 0x3F),
                  0x80 | (number & 0x3F)])


for character in ["A", "\u00e9", "\uac00", "\U0001F642"]:
    mine = utf8_encode(ord(character))
    print(mine.hex(" "), mine == character.encode("utf-8"))
```

**예상 출력**

```text
41 True
c3 a9 True
ea b0 80 True
f0 9f 99 82 True
```

> **단순화 (Simplification):** 이 함수는 UTF-8에서 금지된 코드 포인트 U+D800–U+DFFF를 거절하지 않습니다(Yergeau, 2003). 실제 프로그램에서는 `str.encode`를 사용하십시오.

## 실전 구현

여기서는 조각들을 함께 사용합니다. 두 형식이 섞인 CSV 파일을 읽어 정규화하고, 개수를 세고, 결과를 JSON으로 저장합니다. 데이터는 지어낸 것입니다. 아래 내용을 `count_words.py`로 저장합니다.

```python
import csv
import json
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")

# 입력 파일 만들기: 같은 단어를 두 가지 유니코드 형식으로 넣습니다
raw = ["사과", "바나나", unicodedata.normalize("NFD", "사과"), "바나나 ", "사과"]
with open("input.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f, lineterminator="\n")
    writer.writerow(["word"])
    for word in raw:
        writer.writerow([word])

counts = {}
with open("input.csv", "r", encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        word = unicodedata.normalize("NFC", row["word"].strip())
        counts[word] = counts.get(word, 0) + 1

with open("counts.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(counts, f, ensure_ascii=False)
    f.write("\n")

with open("counts.json", "r", encoding="utf-8") as f:
    print(f.read(), end="")
```

**예상 출력**

```text
{"사과": 3, "바나나": 2}
```

`strip`은 단어 앞뒤의 공백을 없앱니다. `strip`과 `normalize`가 없었다면 다섯 행은 서로 다른 단어 네 개로 세어졌을 것입니다.

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|
| 읽을 때 `UnicodeDecodeError` | 파일이 다른 인코딩으로 저장됨 | 파일을 쓸 때 사용한 인코딩을 찾아 지정하기 |
| 한글이 어떤 컴퓨터에서는 되고 다른 컴퓨터에서는 안 됨 | `encoding` 인자가 없음 | 항상 `encoding="utf-8"` 지정 |
| 파일의 예전 내용이 사라짐 | `"w"`로 열었음 | 끝에 덧붙이려면 `"a"` 사용 |
| `FileNotFoundError` | 이름이나 폴더가 틀림 | 파일이 있는 폴더에서 프로그램 실행 |
| Windows에서 CSV 행 사이에 빈 줄이 생김 | `newline=""` 없이 파일을 열었음 | `newline=""` 지정 |
| CSV에서 읽은 수가 더해지지 않음 | 아직 문자열임 | `int`나 `float`로 변환 |
| 똑같아 보이는 두 단어가 일치하지 않음 | 하나는 조합형, 하나는 분해형 | 둘 다 NFC로 정규화 |

## 요약

- 파일에는 바이트가 담기고, 인코딩은 텍스트를 바이트에 대응시키는 방법을 정합니다. `encoding`과 `newline`을 매번 적습니다.
- 문자열은 코드 포인트의 나열입니다. UTF-8은 코드 포인트마다 1–4바이트를 쓰며, 한글 음절에는 3바이트를 씁니다.
- CSV는 표에 쓰며 문자열을 돌려줍니다. JSON은 중첩 데이터에 쓰며 일부 Python 자료형이 바뀝니다.
- 이진 파일에는 쓰는 쪽과 읽는 쪽이 합의한 형식이 필요합니다. 믿을 수 없는 pickle 파일은 불러오지 않습니다.
- 한글은 조합형(NFC)이거나 분해형(NFD)일 수 있습니다. 텍스트가 프로그램에 들어올 때 정규화합니다.

## 연습 문제

1. ★ 문자열 `"AI 시대"`의 코드 포인트 수와 UTF-8 바이트 수는 각각 몇 개입니까?
2. ★★ 파일에 텍스트 세 줄을 쓴 다음, 각 줄을 1부터 시작하는 줄 번호와 함께 출력하십시오.
3. ★★ 딕셔너리 `{"사과": 3, "배": 5}`를 한글이 읽히는 JSON으로 저장하고, 다시 불러와 두 개수의 합계를 출력하십시오.
4. ★★★ 수식을 사용해 음절을 반환하는 `join_syllable(lead, vowel, tail)`을 작성하십시오. `join_syllable(0, 0, 0)`이 `가`이고 `join_syllable(18, 0, 4)`가 `한`인지 확인하십시오.
5. ★★★ NFC로 정규화한 뒤 두 문자열이 같으면 `True`를 반환하는 `same_text(a, b)`를 작성하십시오. 조합형 단어와 분해형 단어로 시험하십시오.

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

코드 포인트 5개, 9바이트입니다. `A`, `I`, 공백은 1바이트씩이고, 한글 음절 두 개는 3바이트씩입니다.

```python
text = "AI \uc2dc\ub300"
print(len(text), len(text.encode("utf-8")))
```

**예상 출력**

```text
5 9
```

</details>

<details markdown="1">
<summary>풀이 2</summary>

```python
with open("lines.txt", "w", encoding="utf-8", newline="\n") as f:
    f.write("one\ntwo\nthree\n")

with open("lines.txt", "r", encoding="utf-8") as f:
    for number, line in enumerate(f, start=1):
        print(number, line.rstrip("\n"))
```

**예상 출력**

```text
1 one
2 two
3 three
```

</details>

<details markdown="1">
<summary>풀이 3</summary>

```python
import json

counts = {"사과": 3, "배": 5}
with open("fruit.json", "w", encoding="utf-8", newline="\n") as f:
    json.dump(counts, f, ensure_ascii=False)

with open("fruit.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
total = 0
for name, count in loaded.items():
    total = total + count
print(total)
```

**예상 출력**

```text
8
```

</details>

<details markdown="1">
<summary>풀이 4</summary>

```python
import sys

sys.stdout.reconfigure(encoding="utf-8")


def join_syllable(lead, vowel, tail):
    return chr(0xAC00 + (21 * lead + vowel) * 28 + tail)


print(join_syllable(0, 0, 0), join_syllable(18, 0, 4))
```

**예상 출력**

```text
가 한
```

이 함수는 인자를 검사하지 않습니다. 범위를 벗어난 값을 넣으면 다른 음절이나 한글이 아닌 문자가 나옵니다.

</details>

<details markdown="1">
<summary>풀이 5</summary>

```python
import unicodedata


def same_text(a, b):
    return unicodedata.normalize("NFC", a) == unicodedata.normalize("NFC", b)


word = "\ud55c\uae00"
other = unicodedata.normalize("NFD", word)
print(word == other)
print(same_text(word, other))
```

**예상 출력**

```text
False
True
```

</details>

## 참고 문헌

- Bray, T. (Ed.). (2017). *The JavaScript Object Notation (JSON) data interchange format* (RFC 8259). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc8259
  - Supports: JSON의 값 종류(1절, 3절)와 시스템 사이의 UTF-8 요구 사항(8.1절).
- Python Software Foundation. (n.d.-a). *Python 3.14 documentation: Input and output*. https://docs.python.org/3.14/tutorial/inputoutput.html
  - Supports: 텍스트 모드와 이진 모드, `with` 문(7.2절), `pickle`에 대한 경고(7.2.2절).
- Python Software Foundation. (n.d.-b). *Python 3.14 documentation: Built-in functions*. https://docs.python.org/3.14/builtins/functions.html
  - Supports: 플랫폼에 따라 다른 기본 인코딩과 `newline` 인자("open" 항목).
- Python Software Foundation. (n.d.-c). *Python 3.14 documentation: Built-in types*. https://docs.python.org/3.14/builtins/stdtypes.html
  - Supports: 문자열은 유니코드 코드 포인트의 나열이라는 점("Text Sequence Type — str" 절).
- Python Software Foundation. (n.d.-d). *Python 3.14 documentation: io — Core tools for working with streams*. https://docs.python.org/3.14/library/io.html
  - Supports: `TextIOWrapper.reconfigure`가 텍스트 스트림의 인코딩을 바꾼다는 점.
- Python Software Foundation. (n.d.-e). *Python 3.14 documentation: codecs — Codec registry and base classes*. https://docs.python.org/3.14/library/codecs.html
  - Supports: 오류 처리기("Error Handlers" 절), `utf-8-sig`와 바이트 순서 표식("Encodings and Unicode" 절).
- Python Software Foundation. (n.d.-f). *Python 3.14 documentation: csv — CSV file reading and writing*. https://docs.python.org/3.14/library/csv.html
  - Supports: `newline=''`로 파일 열기, 기본 줄 끝 문자 `\r\n`, 행을 문자열로 읽는다는 점.
- Python Software Foundation. (n.d.-g). *Python 3.14 documentation: json — JSON encoder and decoder*. https://docs.python.org/3.14/library/json.html
  - Supports: `ensure_ascii`, 키가 문자열로 바뀐다는 점, Python과 JSON 자료형의 대응표.
- Python Software Foundation. (n.d.-h). *Python 3.14 documentation: struct — Interpret bytes as packed binary data*. https://docs.python.org/3.14/library/struct.html
  - Supports: `pack`과 `unpack`, 형식 문자와 바이트 순서("Byte Order, Size, and Alignment" 절).
- Shafranovich, Y. (2005). *Common format and MIME type for comma-separated values (CSV) files* (RFC 4180). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc4180
  - Supports: 기록, 필드, 따옴표, CRLF 줄바꿈(2절). 이 RFC는 정보 제공용(Informational) 문서입니다.
- Unicode Consortium. (2024). *The Unicode Standard, Version 16.0: Chapter 3, Conformance*. https://www.unicode.org/versions/Unicode16.0.0/core-spec/chapter-3/
  - Supports: 코드 포인트(정의 D9, D10), 한글 음절의 분해와 조합(3.12절).
- Unicode Consortium. (2026). *Unicode normalization forms* (Unicode Standard Annex 15, Revision 58). https://www.unicode.org/reports/tr15/tr15-58.html
  - Supports: 정준 동치와 호환 동치, 네 가지 정규화 형식(1.1절, 1.2절).
- Yergeau, F. (2003). *UTF-8, a transformation format of ISO 10646* (RFC 3629). Internet Engineering Task Force. https://www.rfc-editor.org/rfc/rfc3629
  - Supports: 문자당 1–4바이트, ASCII 호환성, 바이트 형태, 제외 범위 U+D800–U+DFFF(3절).

## 관련 장

- [02-02 파이썬 자료 구조](02-python-data-structures.md)
- [02-06 디버깅과 테스트](06-debugging-and-testing.md)
- 01-02 수의 표현
- 08-02 토큰화

[← 02-06 디버깅과 테스트](06-debugging-and-testing.md) · [02부](README.md) · [02-08 성능 기초 →](08-performance-basics.md)
