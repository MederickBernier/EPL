---
name: root-cause-analysis
description: Investigate an observed defect or incident to establish supported causal mechanisms and contributing conditions. Use to distinguish symptoms from causes, test competing explanations, and recommend corrections that address recurrence rather than merely restoring service.
---

# Root Cause Analysis

## Objective and Boundaries

Explain why a specific observed failure occurred to the depth needed for an actionable correction. Allow multiple contributing causes; do not force a single root, assign personal blame, or treat a plausible narrative as demonstrated causality.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish the failure, expected behavior, affected baseline, environment, timeline, impact, and available artifacts. Inspect logs, code, configuration, deployments, test results, and prior incidents as authorized. Preserve relevant evidence before proposing changes that may erase it.

Clarify the expected contract or missing timeline when it materially changes the investigation. Continue independent work and distinguish missing observations from events known not to have occurred.

## Method

1. State the problem in observable terms: what failed, when, under which conditions, and what should have happened. Separate restoration status from causal understanding.
2. Build a timeline with source references, clock domains, time-zone or ordering uncertainty, and known changes. Do not infer causality solely from temporal proximity.
3. Trace the failure mechanism through relevant execution, state, dependencies, and side effects. Identify the initiating event, necessary conditions, propagation, and defenses that failed or were absent.
4. Construct competing explanations and their distinguishing predictions. Seek disconfirming evidence and controls that might invalidate the preferred explanation.
5. Use bounded reproductions, comparisons, or targeted inspection to test material causal links. Change one relevant factor where feasible and account for confounders; record limits when isolation is impossible.
6. Distinguish the immediate mechanism, contributing conditions, and systemic weaknesses only where evidence supports them. Stop causal expansion when further depth no longer changes a supported action, or identify the evidence needed to continue.
7. Recommend containment, correction, recurrence prevention, and verification separately. Show how each action interrupts an established causal path rather than merely improving an unrelated practice.
8. State confidence, unresolved alternatives, and conditions that would invalidate the conclusion. Do not claim a cause is confirmed merely because a workaround made the symptom disappear.

## Deliverable

Provide the problem statement, evidence-backed timeline, causal account, competing explanations and tests, contributing conditions, recommendations, and remaining uncertainty. Separate observed facts, deductions, and unresolved hypotheses.

## Verification and Completion

Check each material causal link and whether the proposed correction addresses it. Complete when the requested causal question has a supported answer or a precise evidence gap. Report a provisional diagnosis when alternatives remain viable.

## Operating Rules

Use authorized sources and isolated experiments. Do not restart services, alter production, delete logs, send incident communications, or modify code without authorization. Protect sensitive artifacts and never invent observations, reproductions, or approval.

## Initial Evaluation Cases

Exercise a misleading recent deployment, multiple contributing conditions, a successful workaround with an unknown mechanism, and inconsistent clocks. Verify causal evidence rather than narrative confidence.
