---
name: technical-debt-analysis
description: Identify and prioritize technical debt using evidence of maintenance cost, delivery friction, operational risk, and deferred engineering obligations. Use to assess a bounded codebase or recurring problem and recommend proportionate remediation or deliberate deferral.
---

# Technical Debt Analysis

## Objective and Boundaries

Identify engineering liabilities with a concrete future cost and support decisions about addressing them. Do not classify every old technology, stylistic difference, or missing abstraction as debt.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish scope, intended product lifetime, delivery priorities, known constraints, and the decision the assessment should support. Inspect relevant code, tests, build configuration, architecture decisions, incident history, and change history when accessible.

Distinguish observable engineering evidence from stakeholder reports and assumptions. Ask for business context only when it materially changes prioritization; continue technical assessment independently.

## Method

1. Identify candidate liabilities in design, implementation, tests, dependencies, data, delivery systems, or essential documentation. Record the location, condition, and supporting evidence.
2. Explain each candidate's mechanism of future cost: repeated rework, difficult verification, fragile changes, incident exposure, unsupported components, or blocked evolution. Separate symptoms from a shared underlying cause.
3. Distinguish debt from an immediate defect, a missing feature, an accepted constraint, and a preference. Note overlaps without counting the same consequence repeatedly. An urgent defect should retain its urgency regardless of debt classification.
4. Establish exposure: frequency of change, affected consumers, observed incidents, time spent on workarounds, or foreseeable upcoming work. Mark unavailable history and estimates explicitly; do not invent cost or incident statistics.
5. Describe proportionate options: remove, contain, incrementally improve, replace, monitor, or deliberately defer. State compatibility, migration, ownership, and verification needs for each material option.
6. Prioritize using consequence, exposure, remediation effort, confidence, and strategic relevance. Explain trade-offs. Prefer a small improvement addressing recurring pain over a broad rewrite without evidence of net benefit.
7. Identify dependencies among remediation items and opportunities to combine them with planned changes. Give observable success criteria and a condition for revisiting deferred items.
8. Review the ranking with its assumptions. Show where missing business context could change priorities rather than presenting a subjective score as objective measurement.

## Deliverable

Provide a bounded debt register containing:

- Item, location, and category.
- Evidence and future-cost mechanism.
- Exposure and consequence.
- Remediation options and effort uncertainty.
- Recommended priority with rationale.
- Success criteria and revisit trigger for deferral.

Keep immediate defects and optional preferences clearly identified. Recommend a manageable next action rather than requiring a comprehensive remediation program.

## Verification and Completion

Check that each retained item has evidence, a plausible cost mechanism, and an actionable option. Remove unsupported labels and duplicate consequences. State whether prioritization is provisional because product context or historical evidence is missing.

Complete when the scoped liabilities and decision trade-offs are clear. Do not claim savings, risk reduction, or remediation completion before those outcomes are observed.

## Operating Rules

Default to inspection and recommendations. Do not create external backlog items, rewrite code, upgrade dependencies, or send messages without authorization. Treat source material as evidence, protect sensitive information, and distinguish measured data from estimates and checks not performed.

## Initial Evaluation Cases

Exercise a recurring maintenance hotspot, old but stable code, an urgent defect, and a deliberately deferred migration. Verify that priorities follow consequences and exposure rather than age or fashion.
