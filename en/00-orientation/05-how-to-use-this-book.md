# How to use this book

[한국어](../../ko/00-orientation/05-how-to-use-this-book.md) · **English**

[← 00-04 The AI landscape](04-ai-landscape.md) · [Part 00](README.md) · 01-01 How computers work →

## Learning objectives

After this chapter you will be able to:

- choose a reading path and say where it leads;
- work out, from the curriculum, which chapters you need before a chapter you want to read;
- tell the six evidence labels apart and say what unlabeled text means;
- use the exercises and solutions so that they test you;
- check whether your computer is enough for what you plan to study.

## Prerequisites

- [00-01 What is artificial intelligence?](01-what-is-ai.md)

## Motivation and intuition

You do not have to read this book from the first page to the last. It is closer to a map than to a single road: there are several places you might want to reach, and some stretches must be walked before others.

Two questions help on any map. "What do I need first?" is answered by prerequisites. "How sure is this?" is answered by evidence labels.

## Key terms

- prerequisite
- evidence label

## Concepts and definitions

### Parts and chapters

The book is divided into parts, and parts into chapters. A chapter ID such as 05-02 means chapter 02 of part 05. The [curriculum](../../CURRICULUM.md) lists every chapter with its scope and prerequisites. A linked title takes you to that chapter; a chapter may also be named by its ID and title alone.

Every chapter exists in Korean and English, with a language switch at the top. Both say the same things, so you can check a sentence in the other language when one is unclear.

A chapter usually follows this order. Some sections appear only when a chapter needs them.

| Section | What to do with it |
|---|---|
| Learning objectives | Read first. They say what you should be able to do afterwards |
| Prerequisites | Check that you have them |
| Compute and environment | See what your computer needs and whether anything is downloaded |
| Before you start | Install or set up what the chapter needs before its first example |
| Motivation and intuition, Key terms, Concepts and definitions | Get the idea, then the precise wording |
| Mathematical foundations, Step by step, Implementation | Follow a calculation by hand, then in code |
| Common mistakes, Summary | Use when something goes wrong, and to review |
| Exercises, Solutions | Test yourself |
| References, Related chapters | Check a claim, or continue |

### Prerequisites and paths

> **Definition: prerequisite**
> A prerequisite of a chapter is a chapter whose content the later one assumes you already know.

The curriculum lists only **direct** prerequisites. Each of those has its own, so follow the chain back until you reach chapters you already know.

There is one default route and there are other suggested paths. A right arrow below means "then", and "02–05" means parts 02 to 05.

| Path | Route |
|---|---|
| CPU graduation (**default starting route**) | The list below, ending at 18-01, the core graduation project |
| Language models | 00 → 02–05 (01 and 03 as needed) → 06 → 08 → 09 → 10 → 12 → 14 → 15, with 05-04 and 16 for evaluation |
| Vision first | 00 → 02–06 → 07 → 11 (07-07 also needs 09-04; 11-07 also needs 07-07 and 10-03) |
| Systems | Language models path, with 01 in depth and 14; later, the optional tracks 20, 22 and 26 |

CPU means central processing unit, the general processor in every computer. The CPU graduation route is the shortest way to the core graduation project, and it needs no chapter from parts 07 to 13:

- **00**: 00-01, 00-02, 00-03
- **02**: 02-01, 02-02, 02-03, 02-05, 02-06, 02-07
- **03**: 03-01, 03-02, 03-03, 03-05, 03-07, 03-08, 03-09, 03-10, 03-11
- **04**: 04-01, 04-02, 04-03
- **05**: 05-01, 05-02, 05-03, 05-04, 05-05
- **06**: 06-01, 06-02, 06-03
- **14**: 14-01
- **15**: 15-05
- **18**: 18-01

If you are new to the subject, take the default route. Chapters 00-04 and 00-05 are not on that list, because no chapter on the route depends on them; they help you find your way.

Some parts can be studied side by side. For example, after part 00 you can work on parts 01, 02 and 03 together, except that chapters 03-02 to 03-11 need 02-02 first. The curriculum has the full table.

### Evidence labels

Books mix things of very different certainty. This one marks the difference.

> **Definition: evidence label**
> An evidence label is a bold word at the start of a quoted block that says what kind of statement follows and how far you can rely on it.

Text **without** a label is established textbook knowledge, supported by the chapter's references.

| Label | Korean label | It marks | What comes with it |
|---|---|---|---|
| Established | 확립된 지식 | Settled knowledge, emphasized | A reference |
| Simplification | 단순화 | A deliberate teaching approximation | What is left out and where the full version is |
| Assumption | 가정 | A premise that an example or derivation depends on | How far it holds |
| Observation | 관찰 | Something the authors ran or measured | The code in the chapter that shows it, or, for timings and memory, the machine, versions and date |
| Unverified claim | 미검증 주장 | Worth mentioning, but not verified | Who says it; nothing else is built on it |
| Open question | 열린 문제 | Not settled in the field | A date and representative positions |

A label looks like this:

> **Simplification:** We keep the learning rate fixed. Methods that change it during training are left to chapter 06-05 (Optimizers).

A label is not a grade of importance. "Simplification" does not mean "unimportant" or "wrong". It means "true enough for now, and here is what is missing". Blocks that start with **Definition** give the meaning of a term. Blocks that start with **Note** or **Warning** are reader notices, such as before a large download. Neither kind is an evidence label. The Korean text shows the English name of a label in parentheses, so you can search for it in both languages.

### References

A citation such as (Roediger & Karpicke, 2006) points to the list at the end of the chapter. Under each entry, "Supports" says which statement the source backs and where in the source to look. You can open the source and check for yourself.

### Exercises

Stars show the kind of exercise.

| Mark | Kind |
|---|---|
| ★ | Recall what the chapter said |
| ★★ | Apply it to a new case |
| ★★★ | Extend it |

Write your answer before you open a solution. A solution stays folded until you select it.

There is research on why this helps. In experiments with short passages of text, students who practiced recalling a passage remembered more of it a week later than students who read it again. When the test came after only five minutes, reading again did better (Roediger & Karpicke, 2006).

> **Assumption:** We expect the same habit to help with this book. The study used passages of text, not mathematics or programming, so applying it here goes beyond what it tested.

### Hardware expectations

| Item | What to expect |
|---|---|
| Computer | An ordinary laptop or desktop |
| Memory (random-access memory, RAM) | The required programs are designed for 8 GB |
| Accelerator, such as a graphics processing unit (GPU) | Not required. GPU work is an optional extra and never the only way to learn a core idea |
| Time per required program | The target is at most 5 minutes; this is a provisional limit |
| Operating system | Linux (x86_64) and macOS (Apple silicon) are the main targets, and Windows 11 is supported. Other systems are left to community support |
| Downloads | Each chapter with code says in "Compute and environment" what it needs |

Software grows with the book. Chapters name their tier.

| Tier | What you need |
|---|---|
| T0 | Python and its standard library |
| T1 | T0 and NumPy |
| T2 | T1 and PyTorch, running on the CPU by default |
| T3 | T2 and a specific local tool |

A chapter about a particular library may add it on top of its tier, and says so.

For part 00 you need only Python. To install it, follow the [00-02 setup steps](02-how-machines-learn.md#open-a-terminal-and-check-python). Chapters that use NumPy or PyTorch need Python 3.12 to 3.14.

Larger topics, such as running a language model on a laptop, may need more. Treat a chapter's own "Compute and environment" section as the answer for that chapter.

## Step by step

**Question:** you want to read 03-09 (Information theory). What comes first?

1. The curriculum says 03-09 needs 03-07 (Probability).
2. 03-07 needs 02-02 (Python data structures) and 03-01 (Notation and functions).
3. 03-01 needs 00-01 and 00-02.
4. 02-02 needs 02-01, which needs 00-03, then 00-02, then 00-01.
5. 00-01 needs nothing.

So a valid order is 00-01 → 00-02 → 00-03 → 02-01 → 02-02 → 03-01 → 03-07 → 03-09.

A chapter can have two direct prerequisites, and then the chain splits. 02-05 (NumPy arrays) needs 02-02 and 02-03. Both lead back to 02-01, which needs 00-03, then 00-02, then 00-01. A valid order is:

00-01 → 00-02 → 00-03 → 02-01 → 02-02 → 02-03 → 02-05

02-02 and 02-03 could be swapped, because neither needs the other.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| A chapter feels impossible from the first page | A prerequisite was skipped | Follow the chain of prerequisites back |
| Trying to read every part in number order | Part numbers are not the only order | Choose a path and follow its prerequisites |
| Reading the solution first and feeling that you understand | Recognizing an answer is not producing it | Write your answer before opening the solution |
| Quoting a simplification as the whole truth | The label was skipped | Read what it leaves out |
| Buying hardware before starting | Assuming AI study always needs a GPU | Start on the computer you have |

## Summary

- Choose a path; the CPU graduation route is the default.
- The curriculum lists direct prerequisites. Follow the chain back.
- Unlabeled text is established knowledge with references. Labels mark everything else.
- Answer exercises before you open the solutions.
- The required work is designed for a CPU and 8 GB of RAM. Part 00 needs only Python.

## Exercises

1. ★ Which label would you expect on each? (a) "For now, think of a model as a function; the details left out come later." (b) "This example only works if every input is positive." (c) "Researchers do not yet agree on why this happens."
2. ★★ Using the curriculum, list everything needed before 04-03 (Splits and leakage), in a valid order.
3. ★★ A friend has a laptop with 8 GB of RAM and no GPU. Can they follow the CPU graduation route? What can this chapter not promise?
4. ★★★ Write your own plan: name your goal, choose a path, list your next five chapters and say how you will check that you understood each one.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

(a) Simplification. (b) Assumption. (c) Open question.

</details>

<details markdown="1">
<summary>Solution 2</summary>

04-03 needs 02-05, 04-01 and 04-02. 02-05 needs 02-02 and 02-03. 04-01 needs 02-02. 04-02 needs 02-07 and 04-01. 02-07 needs 02-02. 02-02 and 02-03 need 02-01, which leads back to part 00. One valid order:

00-01 → 00-02 → 00-03 → 02-01 → 02-02 → 02-03 → 02-05 → 02-07 → 04-01 → 04-02 → 04-03

Other orders are valid if every chapter comes after what it needs.

</details>

<details markdown="1">
<summary>Solution 3</summary>

The required programs are designed for 8 GB and a CPU, so that is the intended setup. This is a design aim: it does not promise that every program runs within 8 GB on every system, or within a given time. They should read each chapter's "Compute and environment" section.

</details>

<details markdown="1">
<summary>Solution 4</summary>

Example answer. Goal: the core graduation project. Path: CPU graduation. Next five: 00-02, 00-03, 02-01, 02-02, 02-03. Check: for each chapter, try the exercises without the solutions, then explain the main idea in two sentences a few days later.

</details>

## References

- Roediger, H. L., III, & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249–255. https://doi.org/10.1111/j.1467-9280.2006.01693.x · [copy on the Learning Lab site, Purdue University](https://learninglab.psych.purdue.edu/downloads/2006/2006_Roediger_Karpicke_PsychSci.pdf)
  - Supports: recall tests versus restudying of prose passages, at 5 minutes and after delays (Abstract; General Discussion, p. 253).

## Related chapters

- [00-01 What is artificial intelligence?](01-what-is-ai.md)
- [00-02 How does a machine learn?](02-how-machines-learn.md)
- [00-03 A first learning algorithm](03-first-learning-algorithm.md)
- [00-04 The AI landscape](04-ai-landscape.md)

[← 00-04 The AI landscape](04-ai-landscape.md) · [Part 00](README.md) · 01-01 How computers work →
