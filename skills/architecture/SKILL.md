---
name: architecture
description: Design or evaluate software architecture, module boundaries, interfaces, data ownership, runtime flows, quality attributes, and migration strategies. Use for greenfield systems or consequential architectural changes, not merely because a design pattern is mentioned.
---

# Software Architecture Design

## Trigger

Use when requirements imply new system boundaries, significant module/interface changes, data ownership decisions, deployment topology changes, or architecture evaluation. Do not invoke for a local implementation detail with no architectural impact.

## Preconditions

Use validated discovery findings, requirements, constraints, risks, and current project state. If these are absent, request or perform the minimum discovery first.

## Procedure

1. Rank architectural drivers and quality attributes (correctness, compatibility, security, performance, reliability, operability, testability, maintainability).
2. State constraints, assumptions, and unresolved decisions.
3. Define components, responsibilities, ownership, dependency direction, interfaces, and contracts.
4. Describe critical runtime workflows, data flows, state transitions, concurrency, and failure recovery.
5. Evaluate credible alternatives for consequential decisions; explain costs and trade-offs.
6. Assess security/privacy boundaries, deployment, observability, performance, testability, and backward compatibility.
7. For existing systems, define incremental migration and coexistence rather than assuming a clean rewrite.
8. Record consequential choices as ADRs using `../../templates/ADR-template.md`.

## Deliverables

Architecture overview and rationale; component/dependency diagram; component contracts and ownership; data/persistence model; critical sequences; failure/security strategy; test and deployment views; ADRs; known trade-offs and revisit conditions.

## Quality gate

Every critical requirement maps to components/contracts and a verification method. Unclear ownership and circular dependencies are resolved or explicitly recorded. Explain when the design should be revisited.

Do not write implementation code unless requested. A pattern name (Strategy, Adapter, Repository, etc.) is not justification by itself; identify the concrete variation or dependency it manages.

## Shared guidance

Consult `../_shared/references/engineering-principles.md` and the original prompt at `../../prompts/02-architecture-design.md`.
