# SEL Quality Gates

Gates are proportional controls, not a mandatory waterfall. Combine gates for low-risk work only when the reason and evidence are clear.

| Gate | Question | Minimum evidence |
|---|---|---|
| G0 — Goal | Is the requested outcome and authorization clear? | Goal, scope, constraints, authority |
| G1 — Evidence | Is there enough evidence to act safely? | Relevant source/docs/logs/tests; unknowns recorded |
| G2 — Approach | Is the solution proportionate and understood? | Design/rationale and trade-offs for consequential changes |
| G3 — Plan | Is the work bounded and verifiable? | Tasks, dependencies, acceptance criteria, tests, risks |
| G4 — Change | Was the authorized change implemented coherently? | Diff/files and implementation notes |
| G5 — Verification | Is the outcome supported by observed evidence? | Commands, environment, actual results, residual gaps |
| G6 — Continuity | Can the next contributor continue accurately? | Updated state/docs and handoff |

## Status vocabulary

- **Passed:** check executed and expected result observed.
- **Failed:** check executed and result did not meet expectation.
- **Blocked:** could not execute due to a dependency, environment, permission, or prerequisite.
- **Skipped:** deliberately not run, with rationale.
- **Not run:** no execution occurred; do not imply otherwise.

## Risk escalation

Increase discovery, review, test breadth, approval, and rollback rigor for changes affecting data integrity, security, privacy, public APIs, persistence, file formats, platform integrations, deployment, or user data.

## Approval boundaries

A request to analyze is not authorization to edit. A request to implement is not blanket authorization to publish, merge, release, force-push, rewrite history, delete, or overwrite user data. Obtain explicit authorization before high-impact or irreversible actions.
