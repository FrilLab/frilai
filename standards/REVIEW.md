# Review standard

## Who reviews

- No agent or contributor approves material they authored or materially changed.
- Every merge needs **both** sign-off from an independent agent and maintainer approval. The independent agent is never the author. A reviewer does not sign off a section they materially wrote; another reviewer covers it.
- **Responsible human:** every pull request names a responsible human before merge. (Status note for the Phase 0 foundation draft only: still to be named by the maintainer.)
- **Human bilingual check:** the maintainer's merge approval counts as the human Korean/English bilingual check.
- If the reviewed commit changes, recheck the affected gates.

Record every sign-off in the pull request:

| Reviewer | Sections reviewed | Reviewed commit SHA | Result |
|---|---|---|---|

## Gates

| Gate | Passes when |
|---|---|
| 1 Learning and math | Objectives match exercises and solutions; prerequisites are reachable; symbols, shapes, units, assumptions and edge cases are explicit; the reviewer follows one worked calculation from equation to output |
| 2 Code and reproducibility | Someone other than the author runs required blocks in order in a clean CPU environment with the documented commands, and records reviewed commit, OS, versions, inputs, runtime, peak memory where material, expected outputs and assertions, and platforms exercised |
| 3 Bilingual equivalence | Same chapter ID and mirrored path; a bilingual reviewer checks objectives, claims, caveats, examples, exercises, solutions, terminology and code behavior |
| 4 Evidence, rights and rendering | Claims are supported; AI assistance is disclosed; asset provenance is recorded; rendering and navigation work on GitHub |

For documentation-only changes, mark gates that do not apply as "n/a" with a reason.

## Severity

| Level | Includes | Effect |
|---|---|---|
| **Blocking** | Consequential factual or mathematical error; broken required workflow or navigation; material bilingual drift; unsupported substantive claim; privacy, rights or security issue; missing independent review | Must be fixed before merge |
| **Non-blocking** | Typo, style preference, minor clarification with no effect on learning or execution | May be fixed later |

Record each finding as:

| Severity | Location | Observed evidence | Correction needed |
|---|---|---|---|

## Checklist

**References** ([standard](REFERENCES.md#checking-a-reference))
- [ ] Every new or changed reference retrieved; metadata and locator re-checked.
- [ ] Corrections and retractions checked.

**Code**
- [ ] Verification Records present, current and matching what was run.
- [ ] Algorithm, identifiers, output format and printed output are identical in `ko/` and `en/`; only comments are translated. Exception: when localized input data is the learning task, values that follow from that input may differ, and each language's run has its own Verification Record.

**Bilingual**
- [ ] Same headings, order, claims, labels, exercises and solutions.
- [ ] Glossary terms and first-use forms followed.
- [ ] Parity and review dates updated in [CURRICULUM.md](../CURRICULUM.md).

**Rendering and links** (check on GitHub)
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
