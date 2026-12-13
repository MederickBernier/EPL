---
name: ai-requirements-validation
description: Assess whether an AI-generated solution satisfies the original requirements and acceptance criteria. Use to detect omissions, invented requirements, scope drift, and implementation that passes tests while solving a different problem.
---

# AI Requirements Validation

## Objective and Boundaries

Compare the delivered solution with authoritative task intent and confirmed requirements. Focus on requirements satisfaction rather than general code quality; do not allow generated plans or tests to silently replace the original request.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Read the original request, confirmed clarifications and decisions, acceptance criteria, applicable constraints, final implementation, and actual verification records. Identify requirement changes with authority and chronology; distinguish a proposal from an accepted amendment.

## Method

1. Build a bounded requirement set preserving functional outcomes, exclusions, compatibility, security, operational constraints, and requested deliverable format where applicable.
2. Separate confirmed requirements, reasonable implementation choices, unsupported assumptions, and unresolved policy. Do not invent expected behavior where the original task is ambiguous.
3. Map each requirement to the actual implementation path and relevant evidence. Identify missing behavior, partial coverage, unreachable implementations, or demonstrations that do not exercise the requested workflow.
4. Examine generated additions and changes to tests, defaults, interfaces, configuration, and documentation. Determine whether they implement intent or redefine acceptance to fit the produced solution.
5. Walk representative success, failure, and boundary cases derived from requirements rather than solely from generated tests. Use independently justified expected outcomes.
6. Execute authorized focused checks where needed and feasible. Distinguish implementation presence, observed satisfaction, unavailable verification, and contradicted behavior.
7. Assess scope expansion and unnecessary constraints. Explain concrete user or compatibility consequences rather than treating every extra helper as a requirement violation.
8. Classify satisfaction per requirement and identify blocking clarifications, corrections, and evidence gaps. Keep validation separate from stakeholder acceptance or release approval.

## Deliverable

Provide a requirement-to-implementation-to-evidence mapping, satisfied and unsatisfied outcomes, unsupported assumptions, scope drift, executed checks, and precise next actions.

## Verification and Completion

Check that the requirement source remains authoritative and tests have not redefined it. Complete when scoped requirements have supported dispositions. Passing generated tests alone does not establish that the original problem was solved.

## Operating Rules

Default to inspection and authorized checks. Do not change requirements, weaken tests, approve delivery, or implement corrections without task authorization. Protect source data and never invent agreement or validation results.

## Initial Evaluation Cases

Exercise omitted failure behavior, invented restrictions, tests rewritten to match a defect, and a genuinely ambiguous request. Verify original-intent traceability and explicit uncertainty.
