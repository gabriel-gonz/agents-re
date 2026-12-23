# Software Engineering Lifecycle (SEL)

A reusable, technology-agnostic framework of prompts, lifecycle gates, and documentation templates for software projects.

SEL supports greenfield development, reverse engineering, architecture work, implementation, refactoring, testing, migrations, optimization, and maintenance. Its orchestrator selects the stages needed for the task instead of forcing every project through a rigid linear process.

## Quick start

1. Copy the relevant prompt(s) from `prompts/` into your AI-assisted engineering workflow.
2. Start with `08-sel-orchestrator.md` when you need help selecting stages, or invoke a specialist prompt directly.
3. Keep project-specific facts in your project's own documentation, using the templates in `templates/`.
4. Update `PROJECT_STATE.md` (or an equivalent project-local file) at the end of each meaningful work session.

## Prompts

| File | Purpose |
|---|---|
| [01 — Discovery & Reverse Engineering](prompts/01-discovery-and-reverse-engineering.md) | Understand a greenfield problem or inspect an existing system using evidence. |
| [02 — Architecture Design](prompts/02-architecture-design.md) | Define boundaries, contracts, quality attributes, and architectural decisions. |
| [03 — Technical Planning](prompts/03-technical-planning.md) | Build an incremental, testable implementation and migration plan. |
| [04 — Implementation & Refactoring](prompts/04-implementation-and-refactoring.md) | Make bounded changes while preserving behavior and project conventions. |
| [05 — Quality Assurance](prompts/05-quality-assurance.md) | Verify acceptance criteria and prevent regressions. |
| [06 — Optimization](prompts/06-performance-security-reliability.md) | Improve measurable performance, security, and reliability properties. |
| [07 — Documentation & Maintenance](prompts/07-documentation-maintenance.md) | Keep technical knowledge and handoffs accurate. |
| [08 — SEL Orchestrator](prompts/08-sel-orchestrator.md) | Coordinate the lifecycle adaptively and enforce appropriate quality gates. |

## Templates

- [Architecture](templates/ARCHITECTURE.md)
- [Requirements](templates/REQUIREMENTS.md)
- [Technical roadmap](templates/ROADMAP.md)
- [Testing strategy and evidence](templates/TESTING.md)
- [Changelog](templates/CHANGELOG.md)
- [Architecture Decision Record (ADR)](templates/ADR-template.md)

## Lifecycle gates

SEL defines gates from goal clarification through evidence gathering, architecture, planning, implementation, verification, and documentation. Gates can be combined for low-risk work, but material risks must not be skipped without recording the rationale and evidence. High-impact or irreversible actions require explicit authorization.

## Core principles

- Evidence over assumptions; clearly label unknowns and hypotheses.
- Incremental changes with observable acceptance criteria.
- Traceability from goals and requirements to implementation and tests.
- Shared behavior stays shared; avoid duplicated logic across adapters or platforms.
- Preserve existing behavior unless a change is explicitly intended.
- Never report unexecuted tests as passed.
- Keep project state and handoffs current.

## Applying SEL to a project

Treat this repository as the generic framework. Copy or adapt the templates into the target software repository and keep its requirements, architecture, ADRs, roadmap, tests, changelog, and project state there. Do not place project-specific secrets or sensitive production data in these documents.

## Current state

See [PROJECT_STATE.md](PROJECT_STATE.md) for the framework's current status and next steps.
