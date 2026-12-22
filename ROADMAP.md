# Roadmap

The chapter list lives only in [CURRICULUM.md](CURRICULUM.md). This file covers phases and their exit criteria. There are no dates.

| Phase | Goal | State |
|---|---|---|
| 0 Foundation | Curriculum, standards, chapter template | in progress |
| 1 Pilot | Chapters 00-01, 00-02, 00-03 in both languages | not started |
| 2 and later | Core parts 00–18, in prerequisite order | not planned in detail |
| After v1 | Optional tracks 20–26 | reserved |

## Phase 0: Foundation

Exit criteria:
- [ ] Foundation pull request reviewed by agents other than its author ([Review](standards/REVIEW.md)).
- [ ] Open decisions below recorded.
- [ ] Small, prioritized backlog of issues with dependencies, owners and acceptance criteria.
- [ ] Maintainer approval before merge.

## Phase 1: Pilot

| Chapter | Scope |
|---|---|
| 00-01 | Definitions and history; what today's AI systems can and cannot do |
| 00-02 | On-ramp (interpreter install, terminal, running a script, loop, function), then the constant predictor: loss, a baseline declared in advance, held-out evaluation (arithmetic only) |
| 00-03 | `y = wx + b` by gradient descent, stdlib only, with a finite-difference check and a comparison against the 00-02 baseline on the same held-out inputs; full derivation in 05-02 |

Exit criteria:
- [ ] All three chapters exist in both languages and pass every gate in [Review](standards/REVIEW.md).
- [ ] Required code runs with the standard library only, with no dependency or data downloads after interpreter setup, and has Verification Records.
- [ ] The on-ramp comes before the first runnable example.
- [ ] Measured runtime and memory recorded; the provisional 5-minute ceiling revisited.
- [ ] Proposed: a first-time reader in each language runs the code and explains the result.

## Later

- Each milestone M0–M6 in [Reproducibility](standards/REPRODUCIBILITY.md) records measured results before a topic is called CPU-ready.
- Once more than 5 runnable chapters exist, decide whether to add an automated smoke-test runner.
- Nothing is scheduled on optional tracks before core v1.

## Open decisions

| Decision | Current state |
|---|---|
| Responsible human for originality, evidence, both languages and reproducibility | **To be named** by the maintainer, before merge. |
| Glossary terms marked † in [Terminology](standards/TERMINOLOGY.md) | Contested; awaiting maintainer confirmation. |

## Decided (2026-12-22)

| Decision | Outcome |
|---|---|
| License | Code MIT ([LICENSE](LICENSE)); prose, figures and diagrams [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Korean register | 합니다체 for body text ([Editorial](standards/EDITORIAL.md#voice)) |
| Human bilingual check | The maintainer's merge approval counts as that check ([Review](standards/REVIEW.md#who-reviews)) |
