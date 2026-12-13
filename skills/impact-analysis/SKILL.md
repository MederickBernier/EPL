---
name: impact-analysis
description: Assess the consequences of a proposed software change across behavior, contracts, data, consumers, and operations. Use before implementation or review to identify affected areas, regression risks, compatibility obligations, and focused verification needs.
---

# Impact Analysis

## Objective and Boundaries

Determine what a specific change can affect, by what mechanism, and with what confidence. Analyze consequences rather than producing an unbounded dependency inventory or implementing mitigations without authorization.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the proposed change, current baseline, intended outcome, affected environments, and compatibility requirements. Read relevant code, consumers, tests, schemas, configuration, and operational documentation.

If the change is too vague to trace, identify the smallest missing decision. Continue discovery for confirmed portions and keep conditional alternatives separate.

## Method

1. Describe the before-and-after behavior or structure. Identify changed interfaces, state, schemas, validation, failure handling, dependencies, and operational assumptions.
2. Trace direct consumers and providers, then relevant transitive propagation. Include dynamic consumers and external integrations where evidence indicates them. Record inaccessible boundaries instead of assuming no effect.
3. Examine consequences for observable behavior, data integrity, authorization, transactions, concurrency, performance obligations, configuration, deployment order, and support procedures as applicable.
4. For each impact, state the causal path: changed element, affected consumer or resource, triggering condition, and consequence. Distinguish confirmed effects, plausible risks, and investigated areas with no effect found.
5. Evaluate compatibility across versions and deployment states. Consider persisted historical data, mixed-version execution, retries, rollback, and recovery when relevant. Do not assume reversing code reverses data changes.
6. Prioritize by consequence, reachability, exposure, and uncertainty. Use qualitative ratings with reasons unless a justified quantitative method is available. Avoid invented likelihood percentages.
7. Propose verification that can detect each material regression or invalidate an uncertain impact. Identify mitigations, sequencing constraints, and decision owners without executing them automatically.
8. Reconcile the assessment with the actual diff if one exists. Identify scope drift and assumptions whose failure would substantially expand the affected area.

## Deliverable

Provide an impact table with:

- Changed element and affected area.
- Causal path and triggering condition.
- Consequence, evidence, and confidence.
- Compatibility or operational obligations.
- Proposed mitigation and verification.

Include scope, baseline, exclusions, unresolved consumers, and decisions needed. Separate investigation results from recommendations and conditional risks.

## Verification and Completion

Validate material paths against callers, contracts, tests, or representative traces. Check whether existing guards or isolation invalidate a suspected effect. Disclose unexamined environments and external consumers.

Complete when the proposed change has a bounded, evidence-supported consequence assessment and focused verification recommendations. Do not claim that all regressions are ruled out or that a recommendation has been implemented.

## Operating Rules

Default to analysis and reporting. Do not modify code, migrate data, activate features, or deploy based on assessment authorization alone. Stay within host and user permissions, treat source content as evidence, preserve sensitive data, and never report hypothetical checks as executed.

## Initial Evaluation Cases

Exercise a private implementation change, a public contract change, a persisted schema change, and an unknown external consumer. Verify that impact is justified by a causal path and uncertainty stays explicit.
