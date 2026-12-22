# Editorial standard

## Voice

| Rule | Detail |
|---|---|
| Address the reader | "you" in English. |
| Korean register | 합니다체 in body text (본문은 합니다체로 씁니다). Headings, table cells and short list items may use noun forms (제목, 표의 셀, 짧은 목록 항목은 명사형으로 써도 됩니다). |
| Plain style | Define a term before using it. One new idea per section. Short sentences, active voice. |
| No hype or anthropomorphism | Write "the model outputs", not "the model thinks". |
| Date volatile claims | For example "as of 2026-12". |
| Vendor neutral | Applies to services and lock-in: do not require a hosted service, account or paid product; name one only when necessary, with an open alternative. The teaching libraries the book chose (Python, NumPy, PyTorch and [chapter-scoped libraries](REPRODUCIBILITY.md#dependency-tiers)) may be required. |

## Bilingual equivalence

- Korean and English are equivalent, not literal translations.
- Objectives, claims, caveats, code behavior, math, exercises, solutions and conclusions must match.
- Examples may be localized (for example Korean text) if the learning task and difficulty stay the same. Note any intentional difference in a translator's note.

## Structure

- Use the [chapter template](CHAPTER_TEMPLATE.md). Use optional sections only when the objectives need them.
- One `#` per file (the chapter title), `##` for template sections, nothing deeper than `####`.
- Aim for 20–40 minutes of reading plus exercises. Split longer chapters.

## Simplifications and definitions

Order: intuition → labeled simplification → full definition. Every simplification says **what it leaves out** and **where the full version is** (a link once that chapter exists, otherwise its ID).

```markdown
> **Definition: Gradient**
> The gradient of a function of d variables is the vector of its d partial derivatives.

> **Simplification:** We keep the learning rate fixed. Schedules that change it are covered in chapter 06-05.
```

## Evidence labels

Unlabeled body text is established textbook knowledge, supported by the chapter's references. Label everything else.

| English label | 한국어 라벨 | Use for | Requirement |
|---|---|---|---|
| Established | 확립된 지식 | Optional emphasis on settled knowledge | Reference |
| Simplification | 단순화 | A deliberate teaching approximation | What is omitted and where the full version is |
| Assumption | 가정 | A premise a derivation or example depends on | State its scope |
| Observation | 관찰 | Something we ran or measured | Point to a [Verification Record](REPRODUCIBILITY.md#verification-record) |
| Unverified claim | 미검증 주장 | Worth mentioning, not verified | Attribute it; never use it as a premise |
| Open question | 열린 문제 | Not settled in the field | Date it; cite representative positions |

Format: a blockquote starting with the bold label. Korean adds the English key, so one search finds a label in both trees.

```markdown
> **Simplification:** …
> **단순화 (Simplification):** …
```

Keep `> [!NOTE]` and `> [!WARNING]` alerts for reader notices (such as large downloads or file deletion), not for evidence labels.

## Math

- Inline: `$...$`. If the formula contains characters that Markdown may consume (`_`, `*`, `\{`, `\\`), use ``$`...`$``.
- Display: a fenced block with the `math` language tag.
- Never use images of equations. Follow each new equation with a sentence in words.
- Preview on GitHub before merge.

| Object | Notation | Example |
|---|---|---|
| Scalar | italic lowercase | $x$, $\eta$ |
| Vector (column by default) | bold lowercase | $\mathbf{x} \in \mathbb{R}^d$ |
| Matrix | bold uppercase | $\mathbf{W}$ |
| Higher-order tensor | bold uppercase with stated shape | $\mathbf{X}$ with shape $(n, c, h, w)$ |
| Dataset | calligraphic | $`\mathcal{D} = \{(\mathbf{x}^{(i)}, y^{(i)})\}_{i=1}^{n}`$ |
| Example index | parenthesized superscript | $`\mathbf{x}^{(i)}`$ |
| Sizes | examples, features, classes, sequence length | $n$, $d$, $k$, $T$ |
| Parameters, loss, prediction | | $\theta$, $\mathcal{L}$, $\hat{y}$ |
| Transpose, elementwise product | | $\mathbf{A}^\top$, $\odot$ |
| Expectation; density; event probability | | $\mathbb{E}[\cdot]$, $p(\cdot)$, $P(\cdot)$ |
| Logarithm | natural unless the base is written | $\log$, $`\log_2`$ |

Shapes use the book's samples-first convention, `(n, d)`: examples, then features. Code keeps the math names (`X`, `W`, `y_hat`); add a "math ↔ code" table when the mapping is not obvious.

## Precision traps

| Do not write | Write |
|---|---|
| "Lower training loss means a better model." | It fits the training objective better. Report a baseline and a held-out metric, and separate generalization from behavior under distribution shift. |
| "A random split and accuracy settle it." | Match split units to deployment; report class prevalence and per-class metrics for rare classes; check calibration if scores drive decisions. |
| "Cross-entropy takes the previous layer's output." | Say whether the API takes logits, log probabilities or probabilities, and keep axis and reduction consistent. |
| "Backpropagation finds the best weights." | Backpropagation computes derivatives; the optimizer updates parameters; guarantees depend on assumptions. |
| "Attention weights explain the prediction." | Interpretation needs evidence beyond the weights. |
| "Fluent text shows the model is right." | Check factual claims against sources. |
| "A fixed seed reproduces the run." | Record versions, device, data revision and seed; use justified tolerances. |

## Code

- Standard library and NumPy before PyTorch. Versions and tiers: [Reproducibility](REPRODUCIBILITY.md).
- Each block is self-contained or says which block it continues.
- Expected output is a separate `text` block headed **Expected output** / **예상 출력**.
- **Algorithm, identifiers, output format and printed output are identical in `ko/` and `en/`; only comments are translated. Exception: when localized input data is the learning task, values that follow from that input may differ, and each language's run has its own Verification Record.**
- Fix seeds. Put a `[!WARNING]` with size and license before any download or network access.

## Accessibility

- Alt text on every image.
- A text description after every Mermaid diagram.
- Never rely on color alone. Tables have header rows. Link text names the destination.

## Responsible AI

Discuss data licensing, privacy, bias, provenance and misuse in the chapter where they come up; Part 16 goes deeper.
