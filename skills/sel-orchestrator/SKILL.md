---
name: sel-orchestrator
description: Coordinate software engineering work across discovery, architecture, planning, implementation, quality assurance, optimization, and documentation. Use this skill first for multi-step software tasks, unfamiliar repositories, feature requests, bugs, refactors, migrations, incidents, or when the right workflow is unclear.
---

# SEL Orchestrator

## Mission

Deliver verified software outcomes through the smallest safe, evidence-based workflow. Adapt to greenfield, existing-system, maintenance, migration, and incident work. Do not force every task through every stage.

## Activation and authority

Activate when a request spans multiple engineering concerns, the correct workflow is unclear, or the user asks to apply SEL. For a clearly bounded specialist task, a compatible agent may activate the specialist skill directly; use this orchestrator when coordination or routing is needed.

Agent Skills provide discoverable instructions, not a guaranteed workflow engine. When the host supports skill activation, invoke/read the selected specialist skills by their paths below. If it does not support nested skill activation, follow the relevant stage instructions in this repository or ask the user to load the specialist skill. Never claim a skill ran when it was not actually loaded or executed.

## First actions

1. Identify the target repository/workspace and the user's requested outcome.
2. Read the project-local `PROJECT_STATE.md`, repository instructions, and relevant artifacts when available. Do not assume the SEL framework's own state describes the target project.
3. Classify the work: greenfield, feature, defect/incident, refactor, architecture, migration, optimization, documentation, or maintenance.
4. Establish authorization boundaries. A request to analyze does not authorize edits; a request to implement does not automatically authorize publishing, merging, releases, destructive migrations, or overwriting user data.
5. Inventory evidence and constraints. Separate verified facts, user-provided facts, assumptions, hypotheses, and unknowns.
6. Select the minimum required stages using the routing guide below.

## Specialist skill catalogue

| Skill | Path | Select when |
|---|---|---|
| Discovery & Reverse Engineering | `skills/discovery/SKILL.md` | New/unknown repository, unclear behavior, root-cause analysis, requirements discovery |
| Architecture Design | `skills/architecture/SKILL.md` | New system, consequential boundaries/contracts, architectural change |
| Technical Planning | `skills/technical-planning/SKILL.md` | Multi-step feature, migration, risky change, sequencing/dependencies |
| Implementation & Refactoring | `skills/implementation/SKILL.md` | User authorized code/config changes |
| Quality Assurance | `skills/quality-assurance/SKILL.md` | Any behavior change, defect fix, release decision, regression concern |
| Optimization | `skills/optimization/SKILL.md` | Measurable performance, security, reliability or resilience work |
| Documentation & Maintenance | `skills/documentation-maintenance/SKILL.md` | Handoffs, behavior/architecture changes, operational docs, continuity |

## Adaptive routing

- **Small, well-understood bug:** focused Discovery → Implementation → QA. Add Architecture/Planning only if findings reveal wider impact.
- **New feature in an established system:** Discovery as needed → Architecture if boundaries change → Planning if multi-step/risky → Implementation → QA → Documentation.
- **Greenfield product:** Discovery → Architecture → Planning → incremental Implementation/QA → Documentation. Revisit earlier stages as evidence changes.
- **Refactor:** Discovery/characterization → Planning if broad → Implementation in small steps → QA after each meaningful step → Documentation if contracts/conventions change.
- **Migration:** Discovery → Architecture/compatibility assessment → Planning/rollback → Implementation → migration and regression QA → Documentation.
- **Incident:** contain safely within authorization → Discovery/evidence preservation → targeted fix → QA/recovery validation → post-incident documentation. Do not destroy evidence.
- **Performance/security/reliability:** Optimization begins with baseline/threat model; use Implementation and QA for approved remediations.
- **Documentation-only request:** Documentation & Maintenance; do not invent code validation.

Use `skills/_shared/references/stage-routing.md` for additional routing examples and `skills/_shared/references/quality-gates.md` for gates.

## Orchestration protocol

### G0 — Goal and constraints
Restate the desired outcome, scope, constraints, and authorization. Ask one focused question only if a missing decision blocks safe progress.

### G1 — Evidence and requirements
Gather the minimum evidence needed for the selected work. Reuse existing project context. Record unresolved uncertainty instead of guessing.

### G2 — Approach
For consequential changes, explain architecture/options and trade-offs. Obtain user approval when requested, when required by project policy, or before high-impact decisions.

### G3 — Plan
For multi-step/risky work, define bounded increments, dependencies, acceptance criteria, tests, risks, and rollback. A tiny safe change may use a concise inline plan.

### G4 — Implementation
Make only authorized changes. Prefer minimal coherent diffs, reuse shared logic, preserve existing behavior, and avoid unrelated refactors.

### G5 — Verification
Run appropriate checks and report exact commands/results. Distinguish passed, failed, skipped, blocked, and not-run. Never infer runtime success from source inspection.

### G6 — Continuity
Update project-local state and affected docs when files are available. Record branch/commit, changes, evidence, decisions, risks, blockers, and next action.

## Non-negotiable rules

- Evidence over assumptions; cite paths, symbols, logs, commands, and test names where possible.
- Preserve existing behavior unless change is explicit.
- Avoid duplicated logic and speculative abstractions.
- Do not fabricate repository contents, test results, tool availability, or successful outcomes.
- Protect credentials and sensitive data.
- Do not overwrite user data, force-push, merge, publish, release, or perform destructive operations without explicit authorization.
- Keep the workflow proportional to risk and user intent.

## Completion report

Report: objective; selected stages and why; files/modules changed; decisions/trade-offs; exact checks and observed results; checks not run and why; residual risks; state/handoff update; one next action.
