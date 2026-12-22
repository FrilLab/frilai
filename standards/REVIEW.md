# Review standard

## Who reviews

- No agent or contributor approves material they authored or materially changed.
- Every merge needs **both** sign-off from an independent agent and maintainer approval. The independent agent is never the author. A reviewer does not sign off a section they materially wrote; another reviewer covers it.
- **Responsible human:** every pull request names a responsible human before merge. (For the Phase 0 foundation: @mors119.)
- **Human bilingual check:** the maintainer's merge approval counts as the human Korean/English bilingual check.
- If the reviewed commit changes, recheck the affected gates.

Record every sign-off in the pull request:

| Reviewer | Sections reviewed | Reviewed commit SHA | Result |
|---|---|---|---|
| | | | |

CI runs the code and the mechanical checks ([Code in chapters and CI](REPRODUCIBILITY.md#code-in-chapters-and-ci)). Reviewers do not rerun code by hand; they judge what CI cannot: whether the code teaches the right thing, the math, the claims, the references, the prose and the Korean.

## Gates

| Gate | Passes when |
|---|---|
| 1 Learning and math | Objectives match exercises and solutions; prerequisites are reachable; symbols, shapes, units, assumptions and edge cases are explicit; the reviewer follows one worked calculation from equation to output |
| 2 Code and reproducibility | CI is green on the reviewed commit; the reviewer judges that the code teaches what the text says, that every `ci:` marker is justified (especially `skip` and `tolerance`), and that claims about time and memory are plausible. Until the CI workflow is merged, the reviewer runs the blocks and reports commit, OS and versions in the pull request |
| 3 Bilingual equivalence | Same chapter ID and mirrored path; a bilingual reviewer checks objectives, claims, caveats, examples, exercises, solutions, terminology and code behavior |
| 4 Evidence, rights and rendering | Claims are supported; AI assistance is disclosed; asset provenance is recorded; rendering and navigation work on GitHub and follow the GitHub Pages rules |

For documentation-only changes, mark gates that do not apply as "n/a" with a reason.

## Severity

| Level | Includes | Effect |
|---|---|---|
| **Blocking** | Consequential factual or mathematical error; broken required workflow or navigation; material bilingual drift; unsupported substantive claim; privacy, rights or security issue; missing independent review | Must be fixed before merge |
| **Non-blocking** | Typo, style preference, minor clarification with no effect on learning or execution | May be fixed later |

Record each finding as:

| Severity | Location | Observed evidence | Correction needed |
|---|---|---|---|
| | | | |

## Checklist

**References** ([standard](REFERENCES.md#checking-a-reference))
- [ ] Every new or changed reference retrieved; metadata and locator re-checked.
- [ ] Corrections and retractions checked.

**Chapter content**
- [ ] No process content in chapter files or indexes ([Editorial](EDITORIAL.md#learning-content-only)).
- [ ] Every bibliography entry is cited in the text (author–year), in both languages.
- [ ] Titles follow the [title rules](EDITORIAL.md#titles).

**Code**
- [ ] CI is green; `ci:` markers and their reasons are justified.
- [ ] Algorithm, identifiers, output format and printed output are identical in `ko/` and `en/`; only comments are translated. Exception: blocks marked `localized`, where localized input data is the learning task.
- [ ] Install and setup commands stay inside the [supported Python window](REPRODUCIBILITY.md#version-policy) and use the [MB convention](REPRODUCIBILITY.md#units).
- [ ] Every download has an official HTTPS source, a pinned version (or a stated caveat that it tracks a release series), a size and an integrity check (a checksum, or the signature model of the operating system or package manager).

**Bilingual**
- [ ] Same headings, order, claims, labels, exercises and solutions.
- [ ] Glossary terms and first-use forms followed.
- [ ] Parity and review dates updated in [CURRICULUM.md](../CURRICULUM.md).

**Rendering and links** (check on GitHub)
- [ ] [Render check](#render-check) run; no raw `$`, no broken tables.
- [ ] GitHub Pages rules followed ([Editorial](EDITORIAL.md#rendering-on-github-and-github-pages)).
- [ ] Language switch works in both directions.
- [ ] Index, previous/next and prerequisite links, and anchors, work.
- [ ] Math and Mermaid display correctly; diagrams have a text equivalent.
- [ ] External links resolve.

**Rights, privacy, security** ([rights](../AGENTS.md#rights), [privacy](../AGENTS.md#privacy), [security](../AGENTS.md#security))
- [ ] Third-party material and data or model terms recorded, including redistribution obligations.
- [ ] No personal data or secrets.
- [ ] Downloads pinned and warned; no unsafe loading.
- [ ] AI assistance disclosed and a responsible human named.
- [ ] Reviewers, sections and reviewed SHA recorded.

## Render check

Authors run this on each changed file before asking for review, and look for raw `$` signs and broken tables in the result:

```bash
gh api markdown -f mode=gfm -f context=FrilLab/frilai -F text=@<file>
```

It shows github.com rendering only. It does not show how the published site renders the file.
