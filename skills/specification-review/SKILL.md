---
name: specification-review
description: Review technical specifications for clarity, consistency, completeness within scope, feasibility, and testability. Use to identify ambiguous requirements, contradictory contracts, unsupported assumptions, and acceptance gaps before or during implementation.
---

# Specification Review

## Objective and Boundaries

Determine whether a bounded specification can guide consistent implementation and verification. Review the stated scope rather than requiring a universal design document or silently rewriting unresolved product policy.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish specification version, purpose, intended readers, normative sources, related decisions, implementation context, and requested review depth. Read referenced material needed for interpretation and mark unavailable sources.

## Method

1. Identify scope, terminology, actors, responsibilities, requirement strength, and source authority. Distinguish mandatory behavior, examples, rationale, assumptions, and proposals.
2. Check whether inputs, outputs, preconditions, postconditions, state transitions, errors, and relevant side effects are explicit enough for independent implementation.
3. Examine boundary, invalid, unauthorized, concurrent, timeout, cancellation, and partial-failure cases where they affect the contract. Do not demand unrelated scenarios merely to fill a checklist.
4. Check consistency across clauses, diagrams, examples, schemas, and referenced decisions. Preserve contradictions and identify whether version, terminology, or applicability explains them.
5. Evaluate feasibility against actual platform constraints and available evidence. Separate demonstrated impossibility, unvalidated implementation assumptions, and preference for another design.
6. Assess testability and acceptance criteria. Replace unsupported claims such as seamless or fully secure with precise questions or proposed measurable wording; do not invent accepted thresholds.
7. Identify compatibility, migration, ownership, and authority gaps relevant to implementation. Distinguish blockers from useful clarifications and optional editorial improvements.
8. Recommend precise corrections or decision alternatives with affected clauses and rationale. Keep proposed wording visibly separate from accepted requirements.

## Deliverable

Provide prioritized findings with clause references, ambiguity or contradiction, affected implementation or acceptance behavior, evidence, proposed correction, and decision needs. Include review coverage and inaccessible references.

## Verification and Completion

Walk representative examples through the specified rules and check whether independent readers can determine the same outcome. Complete when scoped defects and limitations are actionable. Do not claim stakeholder acceptance or implementation correctness from a clean review.

## Operating Rules

Default to inspection and recommendations. Do not approve requirements, alter authoritative records, implement code, or publish revisions without authorization. Protect restricted material and never invent source clauses, decisions, or validation results.

## Initial Evaluation Cases

Exercise contradictory error semantics, an untestable quality claim, an example violating its schema, and a feasible but unfamiliar design. Verify precise findings and separation of defects from preferences.
