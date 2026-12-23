# SEL Shared Engineering Principles

Apply these principles across all SEL skills.

1. **Evidence over assumptions:** distinguish verified facts, user-provided facts, hypotheses, assumptions, and unknowns.
2. **Incremental delivery:** prefer the smallest coherent change with observable acceptance criteria.
3. **Traceability:** connect user goals and requirements to decisions, implementation, and tests.
4. **Preserve behavior:** existing behavior remains invariant unless change is explicit and approved.
5. **Shared logic stays shared:** inspect common modules before adding adapter-, platform-, or product-specific branches. Duplicate only when a real behavioral difference requires it.
6. **Proportionate architecture:** use the simplest design that satisfies verified requirements; avoid speculative abstractions and unnecessary framework churn.
7. **Explicit failure behavior:** do not swallow errors, invent success, or hide uncertainty.
8. **Security and privacy:** protect credentials and sensitive data in files, logs, examples, and reports.
9. **Reproducibility:** record exact commands, environment, versions, and observed results.
10. **Honest verification:** distinguish static inspection from executed tests; report passed, failed, skipped, blocked, and not-run separately.
11. **Controlled change:** avoid unrelated edits; obtain explicit authorization for destructive, irreversible, publishing, merge, release, or data-overwrite actions.
12. **Continuity:** keep project-local state and handoffs concise, current, and evidence-based.
