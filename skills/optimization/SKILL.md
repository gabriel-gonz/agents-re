---
name: optimization
description: Assess and improve measurable software performance, application security, and reliability. Use when a request concerns bottlenecks, threats, resilience, availability, data integrity, or operational risk.
---

# Performance, Security & Reliability Optimization

## Trigger

Use for measured performance problems, security reviews/remediation, reliability incidents, resilience improvements, or explicit optimization work. Do not tune speculatively.

## Procedure

1. Establish workload, environment, SLO/SLI or user-facing targets, and baseline measurements.
2. Profile representative workloads and identify bottlenecks with evidence.
3. Threat-model assets, trust boundaries, entry points, identities, data flows, and abuse cases.
4. Review authentication, authorization, validation, secrets, dependencies, storage, transport, logging, and update mechanisms as relevant.
5. Analyze timeouts, retries, idempotency, resource leaks, crash recovery, data corruption, single points of failure, and external dependency failure.
6. Rank findings by severity, likelihood/frequency, impact, exploitability, and remediation cost.
7. Propose small measurable remediations with trade-offs and rollback.
8. Implement only authorized changes; add tests and observability.
9. Re-measure under comparable conditions and report limitations.
10. Document residual risk and operational response.

## Guardrails

Never expose secrets or sensitive data. Do not disable security controls to improve benchmarks. Use bounded retries/backoff/timeouts only when justified. Preserve correctness and data integrity under failure. Treat dependency/infrastructure upgrades as separate risk-bearing changes. Label theoretical findings; do not claim exploitability without evidence.

## Deliverables and exit gate

Report baseline/methodology, bottleneck and threat/risk register, prioritized remediation, before/after metrics with environment, actual security/reliability test results, residual risks, monitoring and rollback. Success requires measurable improvement under comparable conditions without correctness or safety regression.

## Shared guidance

Consult `../_shared/references/engineering-principles.md`, `../_shared/references/quality-gates.md`, and the original prompt at `../../prompts/06-performance-security-reliability.md`.
