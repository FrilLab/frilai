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

## Learning content only

A chapter file, a part index and the tree READMEs hold what a reader needs to learn. Keep the following out of them; they belong in pull requests and issues:

- verification logs and run records, and "tested on" notes;
- status lines and draft notices (chapter status lives only in [CURRICULUM.md](../CURRICULUM.md));
- references to issues, pull requests or project decisions;
- reviewer notes, reference-check notes, "to be verified" remarks;
- AI-assistance disclosure.

Dates that tell the reader how current a claim is, access dates and archived links in references, and evidence labels are learning content and stay.

## Bilingual equivalence

- Korean and English are equivalent, not literal translations.
- Objectives, claims, caveats, code behavior, math, exercises, solutions and conclusions must match.
- Examples may be localized (for example Korean text) if the learning task and difficulty stay the same. State any intentional difference in the pull request; add a translator's note in the chapter only if the reader needs it.

## Structure

- Use the [chapter template](CHAPTER_TEMPLATE.md). Use optional sections only when the objectives need them.
- One `#` per file (the chapter title), `##` for template sections, nothing deeper than `####`.
- Aim for 20–40 minutes of reading plus exercises. Split longer chapters.

## Titles

- Chapter and section titles are specific and in plain language: they say what the reader will find.
- English titles use sentence case.
- Korean titles use one consistent style within a chapter: noun phrases, or a question for a chapter that asks one.
- Do not put internal IDs in headings. The exception is the part number in a part index heading ([template](CHAPTER_TEMPLATE.md#navigation)).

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
| Observation | 관찰 | Something we ran or measured | Point to the code block in the chapter that [CI runs](REPRODUCIBILITY.md#code-in-chapters-and-ci); for what CI cannot check (timings, memory), state the machine, versions and date |
| Unverified claim | 미검증 주장 | Worth mentioning, not verified | Attribute it; never use it as a premise |
| Open question | 열린 문제 | Not settled in the field | Date it; cite representative positions |

Format: a blockquote starting with the bold label. Korean adds the English key, so one search finds a label in both trees.

```markdown
> **Simplification:** …
> **단순화 (Simplification):** …
```

Reader notices (such as large downloads or file deletion) use the same blockquote form with a bold **Note:** / **참고:** or **Warning:** / **주의:** label.

## Rendering on GitHub and GitHub Pages

The book is read on github.com and will be published on GitHub Pages, built by a GitHub Actions workflow with a static-site generator. Every file must render in both places. The site configuration is not part of the chapter files.

| Item | Rule |
|---|---|
| Display math | `$$` on its own line before and after the formula, with a blank line around the block. Do not use a fenced block tagged `math`. |
| Inline math | `$...$` (no inner spaces). Do not wrap the formula in backticks. |
| Notices | A plain blockquote that starts with a bold label. GitHub alert syntax (`[!NOTE]`, `[!WARNING]` and the others) is specific to github.com. |
| Solutions | `<details markdown="1">` with a `<summary>`. The attribute lets the site build render the Markdown inside; github.com ignores it. |
| Diagrams | A `mermaid` fence, always followed by a text description. |
| Links between pages | Relative links to `.md` files. No absolute github.com links to files in this repository. |
| Lists and tables | A blank line before a list. A table has a header row and at least one body row. |
| Korean bold | Put the parenthesized English outside the bold: `**용어**(term)은`. With the parenthesis inside, github.com shows raw asterisks when a particle follows. |

The site needs to load a math renderer, with `$...$` enabled for inline math, and Mermaid.

## Math

GitHub removes a backslash in front of ASCII punctuation before the math renderer sees it, in inline and in display math.

- Inside math, do not put a backslash in front of ASCII punctuation. The one exception is `\\` as the last characters of a line. For example, `\,` turns into a plain comma and `\{a\}` loses its braces.
- Put each row of a matrix or aligned formula on its own line, ending with `\\`. Do not write a multi-row matrix inline or on one line.
- Braces: `\lbrace`, `\rbrace`. Norms and bars: `\Vert`, `\lVert`, `\rVert`, `\lvert`, `\rvert`, `\mid`. Spacing: `\quad`, or none.
- Do not put `|` inside math in a table cell.
- A quote mark must not touch the dollar signs: GitHub then leaves the formula as raw text.
- If an inline formula still renders wrongly, make it display math.
- No `$$` blocks inside `<details>`: GitHub leaves them as raw text when the page also has inline math. In a solution, put the formula in its own paragraph as inline math, `$\displaystyle …$`.
- Never use images of equations. Follow each new equation with a sentence in words.
- Run the [render check](REVIEW.md#render-check) before asking for review.

| Object | Notation | Example |
|---|---|---|
| Scalar | italic lowercase | $x$, $\eta$ |
| Vector (column by default) | bold lowercase | $\mathbf{x} \in \mathbb{R}^d$ |
| Matrix | bold uppercase | $\mathbf{W}$ |
| Higher-order tensor | bold uppercase with stated shape | $\mathbf{X}$ with shape $(n, c, h, w)$ |
| Natural numbers | start at 1 | $\mathbb{N} = \lbrace 1, 2, 3, \ldots \rbrace$ |
| Dataset | calligraphic | $\mathcal{D} = \lbrace (\mathbf{x}^{(i)}, y^{(i)}) \rbrace_{i=1}^{n}$ |
| Example index | parenthesized superscript | $\mathbf{x}^{(i)}$ |
| Sizes | examples, features, classes, sequence length | $n$, $d$, $k$, $T$ |
| Parameters, loss, prediction | | $\theta$, $\mathcal{L}$, $\hat{y}$ |
| Transpose, elementwise product | | $\mathbf{A}^\top$, $\odot$ |
| Expectation; density; event probability | | $\mathbb{E}[\cdot]$, $p(\cdot)$, $P(\cdot)$ |
| Logarithm | natural unless the base is written | $\log$, $\log_2$ |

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
- Expected output is a separate `text` block headed **Expected output** / **예상 출력**, holding the exact standard output. The block format and the `ci:` markers are in [Code in chapters and CI](REPRODUCIBILITY.md#code-in-chapters-and-ci).
- **Algorithm, identifiers, output format and printed output are identical in `ko/` and `en/`; only comments are translated. Exception: when localized input data is the learning task, values that follow from that input may differ, and such a block is marked `<!-- ci: localized -->`.**
- Fix seeds. Put a **Warning:** / **주의:** blockquote with size and license before any download or network access.
- Installation instructions recommend a Python release inside the [supported window](REPRODUCIBILITY.md#version-policy), so that readers do not have to install twice.

## Korean exercises

Write exercises in 합니다체: `-하십시오` for instructions and `-입니까?` for questions. Do not use `-세요` or `-합시다`.

## Accessibility

- Alt text on every image.
- A text description after every Mermaid diagram.
- Never rely on color alone. Tables have header rows. Link text names the destination.

## Responsible AI

Discuss data licensing, privacy, bias, provenance and misuse in the chapter where they come up; Part 16 goes deeper.
