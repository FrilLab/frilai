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
| 00-01 | Definitions and history; what current AI is not |
| 00-02 | Constant predictor: loss, baseline, held-out evaluation (arithmetic only) |
| 00-03 | `y = wx + b` by gradient descent, stdlib only, with a finite-difference check and a held-out comparison |

Exit criteria:
- [ ] All three chapters exist in both languages and pass every gate in [Review](standards/REVIEW.md).
- [ ] Required code runs with the standard library only, with no downloads, and has Verification Records.
- [ ] Measured runtime and memory recorded; the provisional 5-minute ceiling revisited.
- [ ] Proposed: a first-time reader in each language runs the code and explains the result.

## Later

- Each milestone M0–M6 in [Reproducibility](standards/REPRODUCIBILITY.md) records measured results before a topic is called CPU-ready.
- Once more than 5 runnable chapters exist, decide whether to add an automated smoke-test runner.
- Nothing is scheduled on optional tracks before core v1.

## Open decisions

| Decision | Current state |
|---|---|
| License for prose and figures | **Pending.** Recommended CC BY 4.0; code stays MIT. |
| Korean register | **Pending.** Drafts use 합니다체 (recommended). |
| Does maintainer approval count as the human bilingual check? | **Pending.** |
| Glossary terms marked † in [Terminology](standards/TERMINOLOGY.md) | **Pending.** |
