---
name: quality-assurance
description: Design and execute software tests, verify acceptance criteria, investigate regressions, assess compatibility, and provide evidence-based release recommendations. Use after behavior changes, defect fixes, migrations, or when test confidence is needed.
---

# Quality Assurance & Regression Testing

## Trigger

Use for behavior changes, defect fixes, migrations, compatibility concerns, release readiness, or explicit testing requests. For documentation-only changes, validate document structure and links rather than inventing software tests.

## Procedure

1. Confirm environment, versions, configuration, fixtures, baseline, and known limitations.
2. Convert acceptance criteria into positive, negative, boundary, and failure-path cases.
3. Select appropriate unit, component, integration, contract, system, end-to-end, compatibility, security, performance, and exploratory tests.
4. Cover state transitions, ordering, repeated operations, concurrency, persistence/reopen/restart, and recovery when relevant.
5. Add regression cases for reproduced defects.
6. Run targeted checks first, then the broadest feasible suite.
7. Inspect logs and artifacts; separate product failures from setup/environment failures.
8. Track flaky tests; do not silently retry until green.
9. Record gaps and provide a risk-based release disposition.

## Test case fields

ID; requirement/defect; objective; preconditions; steps/input; expected result; actual result; environment; evidence; status.

## Deliverables

Traceability matrix; tests/fixtures added or updated; exact commands and environment; counts of passed/failed/skipped/blocked/not-run where available; defect reports with reproduction and severity; residual risks; release recommendation.

## Exit gate

A test is passed only with observed evidence. Blocked, skipped, and unrun tests are not passes. Build success does not imply functional success. Do not recommend release while critical criteria remain unverified; state justified exceptions explicitly.

## Templates and shared guidance

Use `../../templates/TESTING.md`. Consult `../_shared/references/quality-gates.md` and the original prompt at `../../prompts/05-quality-assurance.md`.
