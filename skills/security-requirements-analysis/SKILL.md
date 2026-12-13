---
name: security-requirements-analysis
description: Derive testable product security requirements from assets, threats, business rules, lifecycle behavior, and applicable obligations. Use to specify control objectives and acceptance criteria without confusing proposed safeguards with confirmed requirements or compliance proof.
---

# Security Requirements Analysis

## Objective and Boundaries

Translate supported security needs into bounded, verifiable requirements with clear ownership. Keep required outcomes distinct from implementation options and unconfirmed regulatory interpretations.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect product behavior, assets, trust boundaries, threats, existing controls, stakeholder needs, deployment constraints, and authoritative obligation sources when provided or needed. Establish baseline, applicable environments, and policy authority.

Clarify conflicting policy, assurance level, or product behavior where it changes acceptance. Continue work on confirmed objectives and identify proposed derivations explicitly.

## Method

1. Identify security objectives and their sources: business policy, threat or risk scenario, contractual obligation, or applicable authoritative requirement. Record source version and applicability conditions where relevant.
2. Derive requirements for affected operations and lifecycle stages, including provisioning, identity, authorization, data handling, updates, recovery, maintenance, and retirement as applicable. Avoid importing an entire generic checklist without relevance analysis.
3. State each requirement with actor or responsible component, triggering condition, required behavior, prohibited outcomes, scope, and measurable acceptance criteria where established. Mark unagreed thresholds instead of inventing limits.
4. Assign authoritative enforcement boundaries and relevant dependencies. Address consistency across alternate interfaces, offline operation, concurrent changes, and partial failure where these affect the security objective.
5. Separate outcome requirements from mandated mechanisms, recommendations, assumptions, and design alternatives. Specify a mechanism only when a supported constraint requires it or the decision is explicitly accepted.
6. Define verification for both legitimate and denied behavior, including observable side effects. Identify evidence type, environment, and expected result; do not label planned checks as completed evidence.
7. Reconcile conflicts with usability, compatibility, safety, operations, and existing contracts. Escalate consequential policy choices to the appropriate authority while continuing independent analysis.
8. Review traceability in both directions: each requirement has a supported source and each material in-scope objective has requirements or an explicit gap.

## Deliverable

Provide requirements with identifiers where useful, sources, applicability, enforcement owners, acceptance criteria, verification needs, assumptions, conflicts, and decision status. Identify proposed requirements awaiting confirmation separately from established obligations.

## Verification and Completion

Walk through representative success, rejection, bypass, and failure scenarios. Check testability and contradictory requirements. Complete when scoped requirements support implementation and acceptance, or state precise blocking decisions.

## Operating Rules

Do not invent legal applicability, approve policy, implement controls, or publish obligations without authorization. Verify current authoritative sources when relying on external requirements. Protect sensitive product details and report evidence and assumptions honestly.

## Initial Evaluation Cases

Exercise an ambiguous access rule, a threat-derived requirement, an unmeasurable availability statement, and conflicting recovery requirements. Verify source traceability and explicit policy decisions.
