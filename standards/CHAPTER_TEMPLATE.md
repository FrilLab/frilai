# Chapter template

One template for both languages. Chapter files have **no front matter**: ID, slug, prerequisites, status and review dates live in [CURRICULUM.md](../CURRICULUM.md).

## Sections

Headings are fixed and appear in this order. **Required** sections are in every chapter. **If needed** sections are used only when the objectives call for them, and then in both languages.

| # | English heading | 한국어 제목 | Use | Contents |
|---|---|---|---|---|
| — | `# <Title>` | `# <제목>` | Required | Title, language line, navigation |
| 1 | `## Learning objectives` | `## 학습 목표` | Required | 3–6 verifiable "you will be able to…" items |
| 2 | `## Prerequisites` | `## 선수 지식` | Required | Chapter IDs, matching the registry; "none" for 00-01 |
| 3 | `## Compute and environment` | `## 실행 환경과 계산 자원` | Required if there is code | Tier (plus any [chapter-scoped libraries](REPRODUCIBILITY.md#dependency-tiers) and their pinned versions), CPU/GPU, RAM, disk, time, OS notes, downloads |
| 4 | `## Motivation and intuition` | `## 동기와 직관` | Required | Why it matters |
| 5 | `## Key terms` | `## 핵심 용어` | Required if new terms | Glossary terms with first-use form |
| 6 | `## Concepts and definitions` | `## 개념과 정의` | Required | Labeled definitions and simplifications |
| 7 | `## Mathematical foundations` | `## 수학적 기초` | If needed | Derivations |
| 8 | `## Step by step` | `## 단계별 설명` | If needed | Worked example by hand |
| 9 | `## Implementation from first principles` | `## 기본 원리부터 구현하기` | If needed | Code, expected output, Verification Record |
| 10 | `## Practical implementation` | `## 실전 구현` | If needed | Library version mapped to section 9 |
| 11 | `## Common mistakes` | `## 자주 하는 실수` | If needed | Symptom → cause → fix |
| 12 | `## Summary` | `## 요약` | Required | 3–7 bullets |
| 13 | `## Exercises` | `## 연습 문제` | Required | ★ recall, ★★ apply, ★★★ extend |
| 14 | `## Solutions` | `## 풀이` | Required | One `<details>` per exercise, in the same file |
| 15 | `## References` | `## 참고 문헌` | Required | Per [REFERENCES.md](REFERENCES.md) |
| 16 | `## Related chapters` | `## 관련 장` | If needed | Links by ID |
| — | Footer navigation | 하단 탐색 | Required | Same as the top |

Link only to files that exist. For a chapter not yet written, give its ID as plain text.

## Skeleton: English

Replace everything in `<...>`.

````markdown
# <Title>

[한국어](../../ko/<PP-part>/<CC-chapter>.md) · **English**

[← Previous](<previous>.md) · [Part index](README.md) · [Next →](<next>.md)

## Learning objectives

After this chapter you will be able to:
- <verifiable action>

## Prerequisites

- <PP-CC title, or "none">

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| <T0> | <CPU, RAM> | <estimate or measured> | <none> |

## Motivation and intuition

## Key terms

- <English term (ABBR)>

## Concepts and definitions

> **Definition: <term>**
> <full definition>

> **Simplification:** <what is simplified, what is left out, where the full version is>

## Mathematical foundations

## Step by step

## Implementation from first principles

```python
# <comment>
```

> **Verification Record** · `status: unverified` · `<YYYY-MM-DD>`
> - **Env**: Python `<X.Y.Z>`, `<libraries and versions, or stdlib only>` · **OS**: `<OS version> (<arch>)`
> - **Hardware**: `<CPU model> (<N> cores, <N> GB RAM), CPU only`
> - **Seed and determinism**: `<seed and settings>` or `Seed: none (deterministic)`
> - **Command**: `python3 <script_name>.py`
> - **Acceptable variation**: `<what may differ>`

## Practical implementation

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|

## Summary

- <point>

## Exercises

1. ★ <question>

## Solutions

<details>
<summary>Solution 1</summary>

<answer>

</details>

## References

- <entry>
  - Supports: <claim and locator>
  - Verified: <date, who>

## Related chapters

- <PP-CC title>

[← Previous](<previous>.md) · [Part index](README.md) · [Next →](<next>.md)
````

An `unverified` block shows no output. Field meanings: [Verification Record](REPRODUCIBILITY.md#verification-record).

### Verified block (only after a real run)

Replace the unverified record with this:

````markdown
**Expected output**

```text
<output copied from the run>
```

> **Verification Record** · `status: verified` · `<YYYY-MM-DD>`
> - **Env**: Python `<X.Y.Z>`, `<libraries and versions, or stdlib only>` · **OS**: `<OS version> (<arch>)`
> - **Hardware**: `<CPU model> (<N> cores, <N> GB RAM), CPU only`
> - **Seed and determinism**: `<seed and settings>` or `Seed: none (deterministic)`
> - **Command**: `python3 <script_name>.py`
> - **Observed**: `<key output lines, verbatim; wall time; peak memory>`
> - **Acceptable variation**: `<what may differ>`
````

## Skeleton: 한국어

`<...>` 부분을 모두 바꿉니다.

````markdown
# <제목>

**한국어** · [English](../../en/<PP-part>/<CC-chapter>.md)

[← 이전](<previous>.md) · [목차](README.md) · [다음 →](<next>.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.
- <확인할 수 있는 행동>

## 선수 지식

- <PP-CC 제목 또는 "없음">

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| <T0> | <CPU, RAM> | <추정값 또는 측정값> | <없음> |

## 동기와 직관

## 핵심 용어

- <한국어 용어(English term, ABBR)>

## 개념과 정의

> **정의 (Definition): <용어>**
> <완전한 정의>

> **단순화 (Simplification):** <단순화한 내용, 생략한 내용, 전체 설명이 있는 곳>

## 수학적 기초

## 단계별 설명

## 기본 원리부터 구현하기

```python
# <주석>
```

> **Verification Record** · `status: unverified` · `<YYYY-MM-DD>`
> - **Env**: Python `<X.Y.Z>`, `<libraries and versions, or stdlib only>` · **OS**: `<OS version> (<arch>)`
> - **Hardware**: `<CPU model> (<N> cores, <N> GB RAM), CPU only`
> - **Seed and determinism**: `<seed and settings>` or `Seed: none (deterministic)`
> - **Command**: `python3 <script_name>.py`
> - **Acceptable variation**: `<what may differ>`

## 실전 구현

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|

## 요약

- <핵심>

## 연습 문제

1. ★ <문제>

## 풀이

<details>
<summary>풀이 1</summary>

<답>

</details>

## 참고 문헌

- <항목>
  - Supports: <뒷받침하는 주장과 위치>
  - Verified: <날짜, 확인자>

## 관련 장

- <PP-CC 제목>

[← 이전](<previous>.md) · [목차](README.md) · [다음 →](<next>.md)
````

`unverified` 블록에는 출력을 싣지 않습니다. 각 항목의 뜻은 [Verification Record](REPRODUCIBILITY.md#verification-record)를 참고합니다.

### 검증된 블록 (실제로 실행한 뒤에만 사용)

`unverified` 기록을 다음으로 바꿉니다.

````markdown
**예상 출력**

```text
<실행에서 복사한 출력>
```

> **Verification Record** · `status: verified` · `<YYYY-MM-DD>`
> - **Env**: Python `<X.Y.Z>`, `<libraries and versions, or stdlib only>` · **OS**: `<OS version> (<arch>)`
> - **Hardware**: `<CPU model> (<N> cores, <N> GB RAM), CPU only`
> - **Seed and determinism**: `<seed and settings>` or `Seed: none (deterministic)`
> - **Command**: `python3 <script_name>.py`
> - **Observed**: `<key output lines, verbatim; wall time; peak memory>`
> - **Acceptable variation**: `<what may differ>`
````
