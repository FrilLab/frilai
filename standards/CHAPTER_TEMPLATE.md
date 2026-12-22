# Chapter template

One template for both languages. A chapter file holds **learning content only** ([Editorial](EDITORIAL.md#learning-content-only)). Chapter files have **no front matter**: ID, slug, prerequisites, status and review dates live in [CURRICULUM.md](../CURRICULUM.md). Write Markdown that renders on both github.com and GitHub Pages ([Editorial](EDITORIAL.md#rendering-on-github-and-github-pages)).

## Sections

Headings are fixed and appear in this order. **Required** sections are in every chapter. The others are used only when their condition applies, and then in both languages.

| # | English heading | 한국어 제목 | Use | Contents |
|---|---|---|---|---|
| — | `# <Title>` | `# <제목>` | Required | Title, language line, navigation |
| 1 | `## Learning objectives` | `## 학습 목표` | Required | 3–6 verifiable "you will be able to…" items |
| 2 | `## Prerequisites` | `## 선수 지식` | Required | Chapter IDs, matching the registry, linked if the chapter exists; "none" for 00-01 |
| 3 | `## Compute and environment` | `## 실행 환경과 계산 자원` | Required if there is code | What the reader needs and roughly how long it takes: tier (plus any [chapter-scoped libraries](REPRODUCIBILITY.md#dependency-tiers) and their pinned versions), CPU/GPU, RAM, disk, downloads |
| 4 | `## Before you start` | `## 시작하기 전에` | Optional | Setup on-ramp: installing software, using a tool, anything to do before the first example |
| 5 | `## Motivation and intuition` | `## 동기와 직관` | Required | Why it matters |
| 6 | `## Key terms` | `## 핵심 용어` | Required if new terms | Glossary terms with first-use form |
| 7 | `## Concepts and definitions` | `## 개념과 정의` | Required | Labeled definitions and simplifications |
| 8 | `## Mathematical foundations` | `## 수학적 기초` | If needed | Derivations |
| 9 | `## Step by step` | `## 단계별 설명` | If needed | Worked example by hand |
| 10 | `## Implementation from first principles` | `## 기본 원리부터 구현하기` | If needed | Code and expected output |
| 11 | `## Practical implementation` | `## 실전 구현` | If needed | Library version mapped to section 10 |
| 12 | `## Common mistakes` | `## 자주 하는 실수` | If needed | Symptom → cause → fix |
| 13 | `## Summary` | `## 요약` | Required | 3–7 bullets |
| 14 | `## Exercises` | `## 연습 문제` | Required | ★ recall, ★★ apply, ★★★ extend |
| 15 | `## Solutions` | `## 풀이` | Required | One `<details markdown="1">` per exercise, in the same file |
| 16 | `## References` | `## 참고 문헌` | Required | Per [REFERENCES.md](REFERENCES.md) |
| 17 | `## Related chapters` | `## 관련 장` | If needed | Links by ID |
| — | Footer navigation | 하단 탐색 | Required | Same as the top |

Link only to files that exist. For a chapter not yet written, give its ID and title as plain text, without saying that it is unwritten. Link every chapter that already exists, in Prerequisites, Related chapters and navigation.

## Navigation

One format, at the top (under the language line) and at the bottom:

```text
[← PP-CC Title](<previous>.md) · [Part PP](README.md) · [PP-CC Title →](<next>.md)
[← PP-CC 제목](<previous>.md) · [PP부](README.md) · [PP-CC 제목 →](<next>.md)
```

- A neighbor that does not exist yet is plain text: `PP-CC Title →`.
- Omit the previous item in the first chapter of the book.

Each part has an index, `README.md`, in both trees, headed `# Part PP: <Title>` or `# PP부: <제목>` (for example `# Part 00: Orientation` and `# 00부: 오리엔테이션`).

## Skeleton: English

Replace everything in `<...>`.

````markdown
# <Title>

[한국어](../../ko/<PP-part>/<CC-chapter>.md) · **English**

[← PP-CC Title](<previous>.md) · [Part PP](README.md) · [PP-CC Title →](<next>.md)

## Learning objectives

After this chapter you will be able to:

- <verifiable action>

## Prerequisites

- [PP-CC Title](<file>.md) (or "none")

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| <T0> | <CPU, RAM> | <rough time> | <none> |

## Before you start

## Motivation and intuition

## Key terms

- <English term (ABBR)>

## Concepts and definitions

> **Definition: <term>**
> <full definition>

> **Simplification:** <what is simplified, what is left out, where the full version is>

## Mathematical foundations

$$
<formula>
$$

## Step by step

## Implementation from first principles

```python
# <comment>
print("<something>")
```

**Expected output**

```text
<exact stdout of the block>
```

## Practical implementation

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|

## Summary

- <point>

## Exercises

1. ★ <question>

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

<answer>

</details>

## References

- <entry>
  - Supports: <claim and locator>

## Related chapters

- [PP-CC Title](<file>.md)

[← PP-CC Title](<previous>.md) · [Part PP](README.md) · [PP-CC Title →](<next>.md)
````

## Skeleton: 한국어

`<...>` 부분을 모두 바꿉니다.

````markdown
# <제목>

**한국어** · [English](../../en/<PP-part>/<CC-chapter>.md)

[← PP-CC 제목](<previous>.md) · [PP부](README.md) · [PP-CC 제목 →](<next>.md)

## 학습 목표

이 장을 마치면 다음을 할 수 있습니다.

- <확인할 수 있는 행동>

## 선수 지식

- [PP-CC 제목](<file>.md) (또는 "없음")

## 실행 환경과 계산 자원

| 등급 | 하드웨어 | 시간 | 내려받기 |
|---|---|---|---|
| <T0> | <CPU, RAM> | <대략의 시간> | <없음> |

## 시작하기 전에

## 동기와 직관

## 핵심 용어

- <한국어 용어(English term, ABBR)>

## 개념과 정의

> **정의 (Definition): <용어>**
> <완전한 정의>

> **단순화 (Simplification):** <단순화한 내용, 생략한 내용, 전체 설명이 있는 곳>

## 수학적 기초

$$
<수식>
$$

## 단계별 설명

## 기본 원리부터 구현하기

```python
# <주석>
print("<something>")
```

**예상 출력**

```text
<블록의 표준 출력 그대로>
```

## 실전 구현

## 자주 하는 실수

| 증상 | 원인 | 해결 방법 |
|---|---|---|

## 요약

- <핵심>

## 연습 문제

1. ★ <문제>

## 풀이

<details markdown="1">
<summary>풀이 1</summary>

<답>

</details>

## 참고 문헌

- <항목>
  - Supports: <뒷받침하는 주장과 위치>

## 관련 장

- [PP-CC 제목](<file>.md)

[← PP-CC 제목](<previous>.md) · [PP부](README.md) · [PP-CC 제목 →](<next>.md)
````

Keep `## Before you start` / `## 시작하기 전에` and other conditional sections only when they have content. Python blocks and their expected output are checked by CI; the block format and the `ci:` markers are in [Code in chapters and CI](REPRODUCIBILITY.md#code-in-chapters-and-ci).
