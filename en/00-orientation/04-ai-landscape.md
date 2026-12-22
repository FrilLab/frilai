# The AI landscape

[한국어](../../ko/00-orientation/04-ai-landscape.md) · **English**

[← 00-03 A first learning algorithm](03-first-learning-algorithm.md) · [Part 00](README.md) · [00-05 How to use this book →](05-how-to-use-this-book.md)

## Learning objectives

After this chapter you will be able to:

- tell training apart from inference;
- say whether a described project trains from scratch, fine-tunes or only runs a pretrained model;
- carry out all three on a very small model and compare them on the same held-out data;
- estimate the space that a model's parameters take from their number;
- say how an educational model differs from an industrial one, and what a small model can and cannot show you.

## Prerequisites

- [00-02 How does a machine learn?](02-how-machines-learn.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 25 minutes of reading and exercises (an estimate) | None beyond the Python interpreter |

## Before you start

If you still need Python, follow the [00-02 setup steps](02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder for this chapter with `mkdir frilai-00-04`, then `cd frilai-00-04`.

## Motivation and intuition

Three people say, "I built an app with AI."

- The first collected data and trained a model that started out knowing nothing.
- The second took a model that someone else had trained, and trained it a little more on their own examples.
- The third took a model that someone else had trained and only sent it inputs.

All three may show a similar screen. The work, the data, the computer and the things that can go wrong are very different.

Think of a jacket. You can cut and sew one from cloth, take a ready-made one to be altered, or wear it as it is. Sewing gives the most control and needs the most material and skill. Wearing it as it is costs the least, and it fits only as well as it happens to fit. The picture is only an intuition: unlike altering a jacket, training a model further can make it worse at things it did well before.

## Key terms

- inference
- training from scratch
- pretraining and pretrained model
- fine-tuning

## Concepts and definitions

### Training and inference

In 00-02 you did two different things with a model. First you **chose** its number using training data. Then you **used** that number to make predictions.

> **Definition: inference**
> Inference is computing a model's output for an input, using parameters that stay fixed.

A **parameter** is a number inside a model that training adjusts. The constant predictor of 00-02 has one. The line $\hat{y} = wx + b$ of 00-03 has two. Training changes parameters; inference only reads them. In statistics the word "inference" also means drawing conclusions about a population from data. This book says which meaning it needs when both could apply.

### Three ways to get a working model

> **Definition: training from scratch**
> Training from scratch starts from parameter values that were not learned from any data, and learns them with your training data.

> **Definition: pretraining and pretrained model**
> Pretraining is training that was done earlier, often on a large and general data set, so that its result can be reused. The resulting model is a pretrained model.

Using a pretrained model **as it is** means that you only run inference. For example, the authors of the GPT-3 language model tested it on many tasks without changing its parameters: they described each task, and sometimes gave a few examples, in the input text (Brown et al., 2020).

> **Simplification:** In this book's introduction, **fine-tuning** means continuing to train a pretrained model on data for your own task, starting from its parameters instead of from scratch. This leaves out which parameters are allowed to change, how to avoid losing earlier abilities, and the many related methods. The full treatment is in chapters 12-04 (Fine-tuning) and 12-06 (Parameter-efficient fine-tuning).

One published example has this shape. Howard and Ruder (2018) pretrain a language model on a large general collection of text, fine-tune it on text from the target task, and then fine-tune a classifier built on it.

```mermaid
flowchart LR
  G["Large general data"] -->|pretraining| P["Pretrained model"]
  P -->|"run as it is"| O1["Outputs"]
  D["Data for your task"] -->|fine-tuning| F["Fine-tuned model"]
  P --> F
  F -->|run| O2["Outputs"]
  D -->|"training from scratch"| S["New model"]
  S -->|run| O3["Outputs"]
```

**Text description of the diagram:** There are three routes to outputs. In the first, large general data produce a pretrained model, which is run as it is. In the second, that pretrained model and data for your task produce a fine-tuned model, which is then run. In the third, data for your task alone produce a new model from scratch, which is then run.

| | From scratch | Fine-tuning | Pretrained inference |
|---|---|---|---|
| Starting parameters | Not learned from data | Learned in pretraining | Learned in pretraining |
| Do you change parameters? | Yes | Yes | No |
| Training data you must supply | All of it | Data for your task | None |
| Computing you must supply | Training and inference | Further training and inference | Inference only |
| What you inherit from others | Nothing in the parameters | Strengths and faults of the pretrained model | Strengths and faults of the pretrained model |

The table does not rank the three. Which works best depends on the task, the data and the computer, so it has to be measured. As one reported result, Howard and Ruder (2018) found in their text classification experiments that their fine-tuned model with 100 labeled examples matched a model trained from scratch on 100 times more data. That result belongs to their tasks and setup, not to every problem.

Even with test data for evaluation, you need examples of your own. "No training data" does not mean "no data".

### Before you use someone else's model

A pretrained model is a file that another person made. Before you use one, check where it came from, what its license allows, and that its file format cannot run code when it is loaded. Chapters 14-01 (Serialization and formats) and 16-08 (Law, licenses and privacy) cover this. You download no model in this chapter.

## Mathematical foundations

The parameters have to be stored. If each parameter takes the same number of bytes,

$$
\text{size in bytes} = \text{number of parameters} \times \text{bytes per parameter}
$$

In words: multiply how many numbers there are by the space each one takes. In this book 1 MB (megabyte) is 1,048,576 bytes.

> **Assumption:** The examples below store each parameter as a 32-bit floating-point number, which takes 4 bytes. Other formats take more or fewer bytes; chapter 01-02 (Number representation) covers them.

> **Simplification:** This counts only the stored parameters. It leaves out the extra memory needed while a model runs, and the much larger amount usually needed while it trains. Chapter 12-10 (Resource estimation) shows how to estimate these.

## Step by step

We use the constant predictor of 00-02, which predicts the same number $c$ for every input and is scored by the mean squared error (MSE). The data are made up for teaching.

| Data | Labels |
|---|---|
| Old, general task (for pretraining) | 4, 5, 6 |
| New task, training | 8 |
| New task, held-out | 6, 7 |

Rules fixed in advance: candidates for $c$ are 0, 0.5, 1, …, 10. Fine-tuning starts at the pretrained value and takes exactly 3 steps. In each step it keeps $c$, or moves it by 0.5 down or up, whichever has the lowest MSE on the new training label.

**1. Pretraining.** On the labels 4, 5 and 6, the candidate with the lowest MSE is $c = 5$.

**2. Pretrained inference.** Use $c = 5$ as it is.

**3. From scratch.** Ignore the old task. On the single label 8, the best candidate is $c = 8$.

**4. Fine-tuning.** Start at 5. The steps go 5 → 5.5 → 6 → 6.5.

**5. Compare on the held-out labels 6 and 7.**

| Route | $c$ | Held-out MSE |
|---|---|---|
| Pretrained inference | 5 | (1 + 4) / 2 = 2.5 |
| From scratch | 8 | (4 + 1) / 2 = 2.5 |
| Fine-tuning | 6.5 | (0.25 + 0.25) / 2 = 0.25 |

Fine-tuning does best **on these made-up numbers**. Change the held-out labels and the order changes (exercise 3). Limiting fine-tuning to 3 steps kept $c$ between the old knowledge and the single new label. That limit was chosen before looking at the held-out labels. Choosing it afterwards to make the score better would use the held-out data to choose.

## Implementation from first principles

Save this as `three_routes.py`.

```python
# Made-up labels; the constant predictor ignores the input
old_task_labels = [4.0, 5.0, 6.0]  # large, general task
new_train_labels = [8.0]  # a little data for the new task
new_heldout_labels = [6.0, 7.0]  # never used to choose

# Fixed before the program runs
step_size = 0.5
fine_tune_steps = 3


def mean_squared_error(c, labels):
    total = 0.0
    for y in labels:
        total = total + (c - y) * (c - y)
    return total / len(labels)


def best_constant(candidates, labels):
    best = candidates[0]  # on a tie, the earlier candidate stays
    for c in candidates:
        if mean_squared_error(c, labels) < mean_squared_error(best, labels):
            best = c
    return best


def fine_tune(start, labels):
    c = start
    for number in range(fine_tune_steps):
        c = best_constant([c, c - step_size, c + step_size], labels)
    return c


candidates = []
for i in range(21):
    candidates.append(i * step_size)  # 0.0, 0.5, ..., 10.0

# Pretraining happens once, on the old task
pretrained = best_constant(candidates, old_task_labels)

from_scratch = best_constant(candidates, new_train_labels)
fine_tuned = fine_tune(pretrained, new_train_labels)

# Inference and evaluation: no parameter changes from here on
for name, c in [("pretrained inference", pretrained),
                ("from scratch", from_scratch),
                ("fine-tuning", fine_tuned)]:
    loss = mean_squared_error(c, new_heldout_labels)
    print(name, "| c =", c, "| held-out MSE =", loss)
```

**Expected output**

```text
pretrained inference | c = 5.0 | held-out MSE = 2.5
from scratch | c = 8.0 | held-out MSE = 2.5
fine-tuning | c = 6.5 | held-out MSE = 0.25
```

`candidates = []` makes an empty list and `append` adds a value to its end. `candidates[0]` is the first value in a list. `range(21)` counts from 0 to 20, and `for name, c in [...]` unpacks each two-item pair into `name` and `c`.

Now the space that parameters take. Save this as `parameter_size.py`.

```python
bytes_per_parameter = 4  # 32-bit floating point
bytes_per_mb = 1048576

models = [("constant predictor", 1),
          ("line y = wx + b", 2),
          ("small model", 5_000_000),
          ("GPT-3", 175_000_000_000)]

for name, parameters in models:
    size = parameters * bytes_per_parameter
    print(name, "|", size, "bytes |", round(size / bytes_per_mb, 1), "MB")
```

**Expected output**

```text
constant predictor | 4 bytes | 0.0 MB
line y = wx + b | 8 bytes | 0.0 MB
small model | 20000000 bytes | 19.1 MB
GPT-3 | 700000000000 bytes | 667572.0 MB
```

The underscores in `5_000_000` only make a long number easier to read. `round(..., 1)` keeps one decimal place, so a very small size shows as 0.0 MB.

### Educational and industrial scale

The last line is a real model: GPT-3 has 175 billion parameters (Brown et al., 2020). The size in MB is our own arithmetic under the assumption above, about 652 GB (1 GB = 1,024 MB). The authors trained it on graphics processing units (GPUs) in part of a high-bandwidth cluster (Brown et al., 2020, Sec. 2.3), and report that pre-training used several thousand petaflop/s-days of computation (Sec. 7.3). A petaflop/s-day is the work of a machine doing $10^{15}$ arithmetic operations per second for one day.

> **Simplification:** We speak of "educational" and "industrial" scale as two ends of one range. There is no official border between them, and much research and many products lie in between.

| | Educational scale | Industrial scale |
|---|---|---|
| Goal | Understand how it works | Serve real users or push what is possible |
| Data | Small enough to read by eye or to check with a script | Too large for people to read all of it |
| Hardware | One ordinary computer | Many accelerators (chips such as GPUs built for this kind of arithmetic) |
| A full run | Short enough to repeat many times | Costly to repeat |

A small model lets you see every number, rerun an experiment and find your own mistakes. The same basic ideas, such as a loss, training data and held-out data, apply to large ones. But a small model does not show you how a large one will behave, or the engineering needed to train it. Do not judge what large models can do from a toy, and do not assume a toy result carries over.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| "I trained a model" when you only sent it inputs or examples in a prompt | Inference is confused with training | Ask whether any parameter changed |
| Assuming fine-tuning is always better than the pretrained model | Further training can also make results worse | Compare both on the same held-out data |
| Assuming from scratch is the "real" way and the others are not | The goal is confused with the method | Choose the route that fits the task, data and computer |
| Treating the stored size as the memory needed to train | Only parameters were counted | Remember that training usually needs much more |
| Using a downloaded model without reading its license | "Publicly available" is read as "free to use for anything" | Check the license and source first |

## Summary

- Training changes a model's parameters. Inference uses them without changing them.
- You can train from scratch, fine-tune a pretrained model, or only run a pretrained model.
- A pretrained model brings both its strengths and its faults.
- Which route is best has to be measured on held-out data for your task.
- Stored size is roughly the number of parameters times the bytes for each.
- A small model teaches the ideas. It does not predict how a very large one behaves.

## Exercises

1. ★ For each, say which route it is: (a) a student writes a few examples into a chatbot's input and asks it to answer in the same style; (b) a team continues training a downloaded model on their customer questions; (c) you choose $w$ and $b$ from $w = 0$, $b = 0$ by gradient descent.
2. ★★ How many MB do 1,500,000,000 parameters take at 4 bytes each? At 2 bytes each?
3. ★★ Keep the three values of $c$ from "Step by step", but let the held-out labels be 8 and 8. Compute the three MSE values. Which route wins now?
4. ★★ In the program, what value would fine-tuning reach with `fine_tune_steps = 6`? With `20`? Explain.
5. ★★★ A small shop wants to sort Korean customer messages into "delivery" and "payment". Describe how you would compare pretrained inference with fine-tuning. Say what you would decide before seeing any result, and name one risk.

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

(a) Pretrained inference: the examples are part of the input, and no parameter changes. (b) Fine-tuning. (c) Training from scratch: the starting values were not learned from data.

</details>

<details markdown="1">
<summary>Solution 2</summary>

At 4 bytes: 6,000,000,000 bytes / 1,048,576 ≈ 5,722 MB. At 2 bytes: half of that, about 2,861 MB.

</details>

<details markdown="1">
<summary>Solution 3</summary>

Pretrained inference: (5 − 8)² = 9. From scratch: (8 − 8)² = 0. Fine-tuning: (6.5 − 8)² = 2.25. Training from scratch wins, because the new task turned out to be exactly like its one training label.

</details>

<details markdown="1">
<summary>Solution 4</summary>

With 6 steps: 5 + 6 × 0.5 = 8. With 20 steps it is also 8: once $c = 8$, moving either way raises the training MSE, so $c$ stays. With many steps and this one label, fine-tuning ends where training from scratch ends, and the pretrained value no longer shows.

</details>

<details markdown="1">
<summary>Solution 5</summary>

Example answer. Remove personal details from the messages, or write made-up ones. Before any result, set aside held-out messages, choose the measure (the share sorted correctly, also reported for each of the two groups), and fix a simple baseline, such as always answering with the more common group in the training messages. Run the pretrained model as it is and the fine-tuned model on the same held-out messages. Tune any settings with other data, not the held-out messages. Risks: the pretrained model may be weaker in Korean than its English results suggest; its license may not allow this use; customer messages may contain personal data that you may not send to a service.

</details>

## References

- Brown, T. B., Mann, B., Ryder, N., Subbiah, M., et al. (2020). Language models are few-shot learners. *Advances in Neural Information Processing Systems 33*. https://proceedings.neurips.cc/paper_files/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261105081918/https://proceedings.neurips.cc/paper_files/paper/2020/hash/1457c0d6bfcb4967418bfb8ac142f64a-Abstract.html))
  - Supports: 175 billion parameters and testing without gradient updates or fine-tuning, with tasks and examples given as text (Abstract); training on V100 GPUs in part of a high-bandwidth cluster (Sec. 2.3); compute of pre-training (Sec. 7.3).
- Howard, J., & Ruder, S. (2018). Universal language model fine-tuning for text classification. *Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 328–339. https://doi.org/10.18653/v1/P18-1031 · https://aclanthology.org/P18-1031.pdf
  - Supports: pretraining, fine-tuning on the target task and classifier fine-tuning as stages (Sec. 3 and Figure 1); the reported comparison with 100 labeled examples (Abstract).

## Related chapters

- [00-01 What is artificial intelligence?](01-what-is-ai.md)
- [00-03 A first learning algorithm](03-first-learning-algorithm.md)
- [00-05 How to use this book](05-how-to-use-this-book.md)
- 12-01 Training regimes
- 12-04 Fine-tuning

[← 00-03 A first learning algorithm](03-first-learning-algorithm.md) · [Part 00](README.md) · [00-05 How to use this book →](05-how-to-use-this-book.md)
