---
name: assumption-analysis
description: Identify and evaluate assumptions underlying a design, implementation, plan, or technical conclusion. Use to expose implicit dependencies, determine which claims need validation, and prioritize assumptions whose failure would materially change behavior or decisions.
---

# Assumption Analysis

## Objective and Boundaries

Make consequential assumptions explicit and assess their support and failure consequences. Do not turn every unknown into a blocker or relabel established requirements as optional beliefs.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Read the target decision, design, code, plan, or claim and its supporting sources. Establish scope, baseline, constraints, authoritative requirements, and available verification methods.

Inspect accessible evidence before asking questions. Clarify assumptions requiring business or authority decisions; continue evaluating independent technical assumptions.

## Method

1. Identify explicit and implicit claims on which the result depends: input properties, identity, uniqueness, ordering, timing, ownership, capacity, external behavior, and environment where applicable.
2. Separate facts with evidence, mandated constraints, design choices, assumptions, and unknowns. Preserve source and scope; a fact from one deployment may be an assumption in another.
3. State each material assumption precisely, including where and when it must hold. Replace vague claims such as always available with testable conditions or unresolved scope.
4. Trace dependent behavior and decisions. Describe what breaks if the assumption fails and whether the system detects, tolerates, or silently propagates the failure.
5. Assess support, fragility, consequence, and verification cost. Prioritize assumptions whose failure changes safety, security, data integrity, feasibility, or expensive design decisions; avoid invented probability scores.
6. Choose validation through source inspection, authoritative contracts, representative measurement, isolated experiments, or domain confirmation. State what each method can establish and its limitations.
7. Recommend confirming, constraining, monitoring, eliminating, or deliberately retaining the assumption. Identify enforcement or revisit triggers and decision authority where relevant.
8. Update the assessment using actual evidence and preserve unresolved items. Do not silently promote a convenient assumption to a confirmed requirement.

## Deliverable

Provide an assumption register scaled to the task: statement, source, scope, dependent decisions, failure consequence, evidence, validation or mitigation, and current status. Highlight blocking assumptions separately from manageable uncertainty.

## Verification and Completion

Check whether critical conclusions still hold when material assumptions vary or fail. Complete when the scoped dependencies and their treatment are explicit. Label unvalidated assumptions rather than claiming the design is fully established.

## Operating Rules

Default to analysis and authorized checks. Do not change policy, run production experiments, or declare risk accepted without authority. Protect sensitive evidence and distinguish confirmed observations from expectations and proposed validation.

## Initial Evaluation Cases

Exercise assumed uniqueness, undocumented ordering, an authoritative requirement, and a low-impact uncertainty. Verify prioritization and avoidance of unnecessary blockers.
