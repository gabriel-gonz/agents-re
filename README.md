# Software Engineering Lifecycle (SEL)

A reusable, technology-agnostic engineering framework for greenfield development, reverse engineering, architecture, implementation, refactoring, testing, migrations, optimization, incidents, and maintenance.

SEL is available in two complementary forms:
- **Agent Skills** in `skills/`: portable, progressively disclosed `SKILL.md` workflows for compatible agents.
- **Reference prompts** in `prompts/`: full prompt versions for manual use or environments without Agent Skills support.

The orchestrator selects the stages required for a task. SEL is adaptive, not a mandatory linear checklist.

## Agent Skills quick start

1. Use a client that supports the open Agent Skills format.
2. Make the `skills/` directory available to that client using its documented installation/discovery mechanism. The standard defines skill contents, not a universal installation path.
3. Ensure the client can discover the skill directories and their `SKILL.md` files.
4. Start with `skills/sel-orchestrator/SKILL.md` for multi-step or unclear work; specialist skills can be selected directly for focused tasks.
5. Keep project-specific requirements, architecture, ADRs, tests, and `PROJECT_STATE.md` in the target project—not in this generic framework.

**Automatic activation caveat:** Agent Skills expose a name and description for host-side discovery, then instructions when activated. Whether activation is automatic, whether one skill can invoke another, and where skills must be installed are host-specific. SEL's orchestrator provides explicit routing instructions, but cannot force an incompatible client to load another skill.

## Skills

| Skill | Path | Purpose |
|---|---|---|
| SEL Orchestrator | [skills/sel-orchestrator/SKILL.md](skills/sel-orchestrator/SKILL.md) | Classify work, route stages, coordinate gates and handoffs |
| Discovery | [skills/discovery/SKILL.md](skills/discovery/SKILL.md) | Evidence-based system understanding and reverse engineering |
| Architecture | [skills/architecture/SKILL.md](skills/architecture/SKILL.md) | Boundaries, contracts, quality attributes, ADRs |
| Technical Planning | [skills/technical-planning/SKILL.md](skills/technical-planning/SKILL.md) | Incremental plans, dependencies, migration and rollback |
| Implementation | [skills/implementation/SKILL.md](skills/implementation/SKILL.md) | Authorized changes and behavior-preserving refactoring |
| Quality Assurance | [skills/quality-assurance/SKILL.md](skills/quality-assurance/SKILL.md) | Test design, execution evidence, regression and release risk |
| Optimization | [skills/optimization/SKILL.md](skills/optimization/SKILL.md) | Measured performance, security and reliability |
| Documentation & Maintenance | [skills/documentation-maintenance/SKILL.md](skills/documentation-maintenance/SKILL.md) | Verified docs, project state and handoffs |

Shared references used by multiple skills live in [skills/_shared/references](skills/_shared/references/).

## Reference prompts

| File | Purpose |
|---|---|
| [01 — Discovery & Reverse Engineering](prompts/01-discovery-and-reverse-engineering.md) | Understand a greenfield problem or inspect an existing system |
| [02 — Architecture Design](prompts/02-architecture-design.md) | Define boundaries, contracts, quality attributes, decisions |
| [03 — Technical Planning](prompts/03-technical-planning.md) | Build incremental implementation and migration plans |
| [04 — Implementation & Refactoring](prompts/04-implementation-and-refactoring.md) | Make bounded changes while preserving behavior |
| [05 — Quality Assurance](prompts/05-quality-assurance.md) | Verify acceptance criteria and prevent regressions |
| [06 — Optimization](prompts/06-performance-security-reliability.md) | Improve measurable performance, security, reliability |
| [07 — Documentation & Maintenance](prompts/07-documentation-maintenance.md) | Keep technical knowledge and handoffs accurate |
| [08 — SEL Orchestrator](prompts/08-sel-orchestrator.md) | Coordinate the lifecycle adaptively |

## Templates

- [Architecture](templates/ARCHITECTURE.md)
- [Requirements](templates/REQUIREMENTS.md)
- [Technical roadmap](templates/ROADMAP.md)
- [Testing strategy and evidence](templates/TESTING.md)
- [Changelog](templates/CHANGELOG.md)
- [Architecture Decision Record](templates/ADR-template.md)

## Principles and gates

SEL applies evidence over assumptions, incremental changes, traceability, preservation of existing behavior, shared logic over duplication, proportionate architecture, honest verification, security/privacy, and controlled change. See [quality gates](skills/_shared/references/quality-gates.md).

## Applying SEL to a project

Treat this repository as the generic framework. Copy or adapt the templates into the target software repository and keep its requirements, architecture, ADRs, roadmap, tests, changelog, and project state there. Do not place project-specific secrets or sensitive production data in these documents.

## Current state

See [PROJECT_STATE.md](PROJECT_STATE.md) for verified status and next steps.
