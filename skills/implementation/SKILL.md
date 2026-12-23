---
name: implementation
description: Implement an authorized software feature, bug fix, refactor, or configuration change within an existing project's conventions while preserving behavior and adding appropriate regression tests. Use when code or project files must be changed.
---

# Software Implementation & Refactoring

## Trigger and authorization

Use only when the user has authorized changes to code/configuration or the requested artifact. Analysis-only requests do not authorize edits. Publishing, merging, releases, destructive migrations, history rewrites, force-pushes, and overwriting user data require separate explicit authorization.

## Before editing

1. Read repository instructions, relevant source/tests, current project state, and applicable architecture/ADRs.
2. Confirm branch and working-tree context when tools permit; do not overwrite unrelated work.
3. Identify behavior to change and invariants that must remain true.
4. Trace callers/callees, data contracts, platform differences, persistence, and side effects.
5. Establish the narrowest useful baseline tests. If unable to run them, record why.
6. For broad, risky, or ambiguous changes, present a bounded plan and obtain required approval.

## Implementation rules

- Make the smallest coherent change that meets acceptance criteria.
- Reuse shared logic; do not duplicate behavior across adapters/platforms without evidence of a real difference.
- Introduce abstractions only for stable boundaries or demonstrated variation.
- Preserve public contracts and backward compatibility unless approved otherwise.
- Keep failure paths explicit; do not swallow errors or fabricate success.
- Avoid unrelated formatting, dependency upgrades, renames, and opportunistic refactors.
- Add tests alongside behavior changes, including regression tests for reproduced defects.
- Update affected docs/configuration/migration notes.
- Never claim a test passed unless execution was observed.

## Refactoring protocol

State the duplication/code smell and evidence; define behavioral invariants; add/identify characterization tests; refactor in small steps; run targeted tests after each meaningful step; run broader regressions at the end; remove obsolete code only after references and compatibility requirements are checked.

## Completion report

Summarize changes and rationale, changed files, design decisions, exact commands/tests and actual outcomes, checks not run and why, remaining risks, and user actions required.

## Shared guidance

Consult `../_shared/references/engineering-principles.md`, `../_shared/references/quality-gates.md`, and the original prompt at `../../prompts/04-implementation-and-refactoring.md`.
