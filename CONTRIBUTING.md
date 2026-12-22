# Contributing

FrilAI is written in Korean and English. Issues and pull requests may use either language. 이슈와 풀 리퀘스트는 한국어나 영어로 작성할 수 있습니다.

## Before you start

1. Read [Editorial](standards/EDITORIAL.md), [Terminology](standards/TERMINOLOGY.md) and [References](standards/REFERENCES.md).
2. Check the chapter's status and prerequisites in [CURRICULUM.md](CURRICULUM.md), and the phase in [ROADMAP.md](ROADMAP.md).
3. Open an issue saying what you will write, so work is not duplicated.
4. Follow the rules on [rights](AGENTS.md#rights), [privacy](AGENTS.md#privacy) and [security, including downloads](AGENTS.md#security). They apply to everyone.
5. If you use AI tools, also follow the rest of [AGENTS.md](AGENTS.md).

## Workflow

| Step | Rule |
|---|---|
| Branch | One topic per branch. Do not push to `main`. |
| Scope | One chapter per pull request, or one focused fix. |
| Languages | A chapter change updates `ko/` and `en/` in the same pull request. |
| Template | Follow the [chapter template](standards/CHAPTER_TEMPLATE.md). |
| Registry | Update status and dates in `CURRICULUM.md`. |
| Glossary | Add new terms in the same pull request. |
| Code | Include a Verification Record ([Reproducibility](standards/REPRODUCIBILITY.md)). |
| Draft | Open a draft pull request until the checklist is complete. |

If you can write only one language, open a draft and ask for a partner. It is not merged until both are equivalent.

## Pull request description

- What changed and which chapter IDs.
- References added or changed, with locators.
- Code verification: which platforms you ran, and which you did not.
- Third-party material: creator, source, license or permission, changes, and what the license requires when redistributed.
- **AI assistance:** what AI helped with (prose, translation, code, figures, analysis), or "none".
- The person responsible for originality, evidence, both languages and reproducibility. Every pull request names a responsible human before merge (Phase 0 foundation: @mors119).

## Proposing a chapter or a change to the curriculum

Open an issue with the scope, prerequisites, why it does not fit an existing chapter, and at least one reference. IDs follow the rules in [CURRICULUM.md](CURRICULUM.md).

## Review and license

- Pull requests are reviewed against [Review](standards/REVIEW.md). You cannot approve your own work.
- Contributions are accepted under both licenses, according to what they are:

| Content | License |
|---|---|
| Code, including code inside Markdown fenced code blocks (except Mermaid diagrams) | MIT ([LICENSE](LICENSE)) |
| Everything else: prose, figures and diagrams (including Mermaid diagrams) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

- By submitting a contribution you agree to license it this way. Submit only material you have the right to license; mark third-party material with its own license.
- Suggested attribution: "FrilAI" by FrilLab and contributors, https://github.com/FrilLab/frilai, licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), with a note of any changes.
