---
name: documentation-maintenance
description: Create or update technical documentation, architecture records, changelogs, operational instructions, project state, and engineering handoffs based on verified project evidence. Use after meaningful changes or for documentation and maintenance requests.
---

# Technical Documentation & Maintenance

## Trigger

Use for documentation requests, meaningful code/architecture/configuration changes, release notes, operational runbooks, project continuity, or session handoffs.

## Principles

Documentation describes the current verified system, not intended or imagined behavior. Prefer concise sources of truth; link related documents; distinguish facts, decisions, proposals, and historical notes. Never include credentials, private keys, tokens, or sensitive production data.

## Procedure

1. Inspect existing docs, repository conventions, project state, and relevant code/configuration evidence.
2. Identify gaps caused by behavior, architecture, workflow, configuration, deployment, or release changes.
3. Update only affected documents; avoid competing sources of truth.
4. Keep setup/build/test/run/debug/deploy/upgrade/backup/recovery instructions current and reproducible.
5. Record consequential decisions as ADRs and explain superseded decisions.
6. Maintain changelog/release notes with user-visible impact; do not list unreleased or unverified work as shipped.
7. Update project-local `PROJECT_STATE.md` with objective, branch/commit, verified status, decisions, risks, next task, blockers, and test evidence.
8. Cross-check commands/paths against the repository; label unverified instructions.

## Deliverables

List documents changed and why, evidence sources, assumptions, validation performed, unverified instructions, and concise next-session handoff.

## Exit gate

The documentation is internally consistent, navigable, and aligned with verified evidence. Do not claim documentation is current if relevant implementation or behavior was not inspected.

## Templates and shared guidance

Use the templates in `../../templates/`. Consult `../_shared/references/engineering-principles.md` and the original prompt at `../../prompts/07-documentation-maintenance.md`.
