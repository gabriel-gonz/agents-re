---
name: technical-planning
description: Turn approved requirements and architecture into an incremental engineering plan with dependencies, acceptance criteria, tests, migration, rollback, and decision points. Use for multi-step features, refactors, migrations, or risky changes.
---

# Technical Planning & Migration Strategy

## Trigger

Use when work has multiple dependent steps, spans modules/platforms, changes data/API/file formats, has meaningful rollout risk, or needs an implementation roadmap. For a small isolated change, provide a concise plan instead.

## Baseline

Record current branch/commit when available, build/test status, known defects, release constraints, relevant requirements/ADRs, and environmental limitations. Identify missing inputs.

## Procedure

1. Decompose scope into independently reviewable increments, preferably vertical slices.
2. Map tasks to requirements, modules/files/interfaces, dependencies, and risks.
3. Sequence by dependency, value, and uncertainty reduction.
4. Define unit, integration, contract, system, compatibility, and regression tests as appropriate.
5. Plan data/schema/API/file-format migration, coexistence, backward compatibility, backups, rollback, and recovery.
6. Separate mandatory scope from optional improvements.
7. Identify approvals and decisions required before high-impact or irreversible actions.
8. Do not start implementation when user approval was requested or a consequential plan remains unapproved.

## Required task fields

For each task record ID/title, goal, rationale, preconditions/dependencies, expected modules/files, approach, observable acceptance criteria, tests, risk/mitigation, rollback/recovery, and relative size (XS/S/M/L/XL). Do not create false precision in estimates.

## Exit gate

The plan has a clear first task, dependency order, measurable acceptance criteria, adequate verification, and explicit decision points. Flag estimates blocked by unresolved discovery or prototypes.

## Templates and shared guidance

Use `../../templates/ROADMAP.md` and `../../templates/REQUIREMENTS.md`. Consult `../_shared/references/quality-gates.md` and the original prompt at `../../prompts/03-technical-planning.md`.
