# Project State — Software Engineering Lifecycle (SEL)

> Living continuity snapshot. Update this file at the end of meaningful work sessions. Record verified facts only.

## Project identity
- **Name:** Software Engineering Lifecycle (SEL)
- **Purpose:** Reusable, tool-agnostic prompts and templates to guide software projects through discovery, architecture, planning, implementation, verification, optimization, and maintenance.
- **Scope:** Greenfield projects, existing systems, refactors, migrations, maintenance, and incident-driven work.
- **Status:** Initial framework baseline.

## Repository conventions
- Specialist prompts live in `prompts/`.
- Reusable project artifacts live in `templates/`.
- The Orchestrator selects stages adaptively; it does not force a linear lifecycle.
- Project-specific facts belong in the consuming project's own state/documentation, not in generic SEL prompts.

## Lifecycle stages
1. Discovery & Reverse Engineering
2. Architecture Design
3. Technical Planning & Migration Strategy
4. Implementation & Refactoring
5. Quality Assurance & Regression Testing
6. Performance, Security & Reliability Optimization
7. Technical Documentation & Maintenance
8. SEL Orchestrator (coordination across stages)

## Current decisions
- Keep prompts technology- and tool-agnostic.
- Require evidence-based reporting; distinguish facts, hypotheses, assumptions, and unknowns.
- Prefer incremental, testable changes and preserve existing behavior.
- Avoid duplicated logic; introduce abstractions only for real boundaries or variation.
- Require explicit authorization for destructive or irreversible actions.
- Use traceability from requirements to implementation and tests.

## Current verification
- Initial documentation structure created.
- No software implementation or automated test suite is part of this documentation-only repository baseline.

## Next steps
- Review the framework and tailor prompt wording to the user's preferred workflow.
- Add examples or domain-specific extensions only when they provide reusable value.
- Version the framework once its first review is complete.

## Session handoff
- **Last updated:** Initial repository setup.
- **Current branch:** `feature/sel-framework` (framework content branch).
- **Next action:** Review the branch contents and open a pull request to `main` when ready.
