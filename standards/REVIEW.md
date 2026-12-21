# Review standard

## Who reviews

- No agent or contributor approves material they authored or materially changed.
- Every merge needs an independent technical review and maintainer approval. For now the independent review may be done by an agent that did not author the material.
- **Human bilingual check: pending decision.** Whether maintainer approval counts as that check is not yet decided. Until it is, state in the pull request whether a human bilingual check happened.
- If the reviewed commit changes, recheck the affected gates.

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
- [ ] Logic, identifiers and printed output identical in both languages.

**Bilingual**
- [ ] Same headings, order, claims, labels, exercises and solutions.
- [ ] Glossary terms and first-use forms followed.
- [ ] Parity and review dates updated in [CURRICULUM.md](../CURRICULUM.md).

**Rendering and links** (check on GitHub)
- [ ] Language switch works in both directions.
- [ ] Index, previous/next and prerequisite links, and anchors, work.
- [ ] Math and Mermaid display correctly; diagrams have a text equivalent.
- [ ] External links resolve.

**Rights, privacy, security** ([rules](../AGENTS.md#rights))
- [ ] Third-party material and data or model terms recorded.
- [ ] No personal data or secrets.
- [ ] Downloads pinned and warned; no unsafe loading.
- [ ] AI assistance disclosed and a responsible human named.
