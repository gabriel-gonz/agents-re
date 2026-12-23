# SEL Stage Routing Guide

Use this guide with `skills/sel-orchestrator/SKILL.md`. Select only stages needed for the current goal.

| Work type | Typical route | Add stages when |
|---|---|---|
| Small known bug | Discovery (focused) → Implementation → QA | Root cause is unclear, interface changes, or broad impact |
| Unfamiliar defect | Discovery → Planning (if broad) → Implementation → QA → Documentation | Architecture changes or operational risk |
| Feature in existing system | Discovery (focused) → Architecture (if boundary changes) → Planning (if multi-step) → Implementation → QA → Documentation | Performance/security/reliability goals |
| Greenfield | Discovery → Architecture → Planning → Implementation ↔ QA → Documentation | Optimize once workload/threat model exists |
| Refactor | Discovery/characterization → Planning (if broad) → Implementation ↔ QA | Architecture decisions or docs change |
| Migration | Discovery → Architecture → Planning → Implementation → QA → Documentation | Security, performance, or reliability review |
| Incident | Evidence preservation/containment → Discovery → targeted Implementation → QA/recovery → Documentation | Follow-up architecture or reliability improvements |
| Performance | Optimization baseline → Planning (if broad) → approved Implementation → QA/re-measure → Documentation | Security/reliability review if relevant |
| Security review | Optimization/threat model → Planning → approved remediation → QA → Documentation | Incident response if active compromise suspected |
| Documentation-only | Documentation & Maintenance | Discovery if source facts are unclear |

A stage can be skipped only if its purpose is already satisfied by current evidence or is irrelevant to the requested outcome. Record material skips and why. A skill's presence in a directory does not prove the host automatically invokes it; activation depends on host discovery and orchestration support.
