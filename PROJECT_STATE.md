# Project State — Software Engineering Lifecycle (SEL)

> Living continuity snapshot. Record verified facts only.

## Project identity
- **Name:** Software Engineering Lifecycle (SEL)
- **Purpose:** Reusable, tool-agnostic prompts, Agent Skills, lifecycle gates, and templates for software engineering work.
- **Scope:** Greenfield, existing systems, refactors, migrations, maintenance, optimization, and incident-driven work.
- **Status:** Agent Skills implementation prepared on an independent feature branch; awaiting review.

## Repository conventions
- `skills/<skill-name>/SKILL.md`: open Agent Skills format (YAML frontmatter + Markdown instructions).
- `skills/_shared/references/`: shared engineering principles, quality gates, and stage routing.
- `prompts/`: original full reference prompts retained for compatibility and manual use.
- `templates/`: reusable project artifacts.
- Project-specific facts belong in the consuming project's own state/documentation.

## Skills
1. `sel-orchestrator`
2. `discovery`
3. `architecture`
4. `technical-planning`
5. `implementation`
6. `quality-assurance`
7. `optimization`
8. `documentation-maintenance`

## Decisions
- Adopt the open Agent Skills directory format: each skill has a matching directory and `SKILL.md` with required `name` and `description` frontmatter.
- Keep the eight original prompts intact as reference material.
- The orchestrator routes adaptively; all stages are not mandatory for every request.
- Skills are portable instructions; automatic discovery/activation and nested invocation depend on the host client.
- Shared principles and gates are centralized to reduce duplicated instructions.
- No tool-specific `allowed-tools` are declared; host support for that optional field varies.
- Preserve explicit authorization boundaries for destructive, publishing, merge, and release actions.

## Verification
- Source prompts and templates inspected from `main`.
- Skill files authored to the Agent Skills format.
- Structural validation is performed by `scripts/validate_skills.py`.
- No application source code is included; validation is documentation/format validation, not software behavior testing.

## Current work
- **Base:** `main`
- **Working branch:** `feature/sel-agent-skills`
- **Next:** Run structural validation, inspect branch diff, and open a PR to `main`.
- **Merge status:** Not merged; requires review/approval.

## Handoff
This branch adds eight Agent Skills, three shared reference documents, a validator, and updated repository guidance. Original prompts and templates remain unchanged.
