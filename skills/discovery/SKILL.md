---
name: discovery
description: Inspect an unfamiliar or existing software system, reverse engineer workflows, clarify requirements, identify risks, or investigate a defect before changing code. Use when repository behavior or project constraints are not sufficiently understood.
---

# Discovery & Reverse Engineering

## Trigger

Use for unfamiliar repositories, greenfield discovery, unclear requirements, root-cause investigations, behavior mapping, migrations, and changes whose impact is not yet understood. Skip a full audit for a tiny, well-understood change when existing evidence is sufficient.

## Procedure

1. Classify the project as greenfield, existing, or hybrid.
2. Read project instructions, state files, README, architecture, requirements, ADRs, build/test configuration, CI, and relevant history.
3. Inventory the repository: entry points, modules, dependencies, integrations, platform-specific code, persistence, data formats, external contracts, and runtime lifecycle.
4. Trace critical workflows end-to-end, including ownership, state transitions, failure paths, retries, and recovery.
5. Identify shared logic, duplicated behavior, coupling, extension points, and conventions worth preserving.
6. Inspect tests and CI as evidence; identify gaps, flaky tests, and environment limitations.
7. For defects, preserve reproduction evidence and distinguish symptom, trigger, root cause, and contributing conditions.
8. For greenfield work, discover users, outcomes, workflows, functional/non-functional requirements, constraints, integrations, data sensitivity, and acceptance criteria.
9. Do not edit during an audit unless implementation is explicitly authorized.

## Evidence discipline

Label findings as verified fact, user-provided fact, hypothesis, assumption, or unknown. Static inspection is not runtime proof. Never expose secrets in reports.

## Deliverables

- Project classification and concise system summary.
- Evidence inventory and confidence.
- Component/architecture map and critical workflow descriptions.
- Requirements or behavior inventory with acceptance criteria.
- Risks ranked by impact and likelihood.
- Unknowns and questions requiring user input.
- Recommended next stage and exit criteria.

## Exit gate

Critical workflows, constraints, assumptions, major risks, and acceptance criteria are documented. For existing systems, explain how critical behavior can be reproduced or tested; for greenfield work, define the smallest useful validated scope.

## Shared guidance

Consult `../_shared/references/engineering-principles.md` and the original prompt at `../../prompts/01-discovery-and-reverse-engineering.md` when deeper detail is needed.
