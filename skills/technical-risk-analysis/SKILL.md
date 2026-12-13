---
name: technical-risk-analysis
description: Identify and prioritize engineering risks affecting correctness, delivery, compatibility, maintainability, or operations. Use to assess uncertain technical outcomes, dependencies, mitigations, and decision exposure across a bounded project or change.
---

# Technical Risk Analysis

## Objective and Boundaries

Support engineering decisions under uncertainty with concrete scenarios and evidence. Distinguish risks from current defects, assumptions, and general concerns; retain their relationships without counting the same consequence repeatedly.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish objectives, baseline, scope, architecture, dependencies, constraints, upcoming decisions, and available evidence. Inspect existing issues, measurements, incidents, and plans. Clarify business consequence or acceptance authority when it materially affects prioritization.

## Method

1. Describe risks as conditions or events leading through a plausible mechanism to an outcome that threatens an objective. Identify triggering conditions and exposed components.
2. Separate observed problems, uncertain future events, and unsupported speculation. Trace each material risk to evidence or an explicit assumption.
3. Assess consequence, exposure, plausibility, detectability, and uncertainty using established criteria where available. Do not invent probabilities or make ordinal scores appear precise.
4. Examine dependency and common-cause relationships. Identify where several apparent risks share a cause, where one mitigation transfers exposure, and where timing makes a decision expensive to reverse.
5. Compare prevention, containment, contingency, further investigation, and proposed acceptance. State effort uncertainty, side effects, dependencies, and evidence needed to establish benefit.
6. Prioritize the next decisions and low-cost uncertainty reduction. Identify responsible roles when known and review triggers; do not invent assignments, deadlines, or accepted residual risk.
7. Check sensitivity to material assumptions and report how priorities could change. Separate current risk from forecast residual exposure after unimplemented controls.

## Deliverable

Provide a risk register with scenario, evidence, consequence, exposure rationale, uncertainty, dependencies, treatment options, verification, and decision status. Highlight immediate defects and blockers separately from longer-term risks.

## Verification and Completion

Check that priorities have causal justification and treatment addresses the stated mechanism. Complete when scoped risks support reviewable decisions or explicit investigation needs. A completed register does not establish mitigated or accepted risk.

## Operating Rules

Default to assessment. Do not change systems, accept organizational risk, assign external work, or publish sensitive findings without authorization. Report actual evidence and preserve uncertainty.

## Initial Evaluation Cases

Exercise an uncertain dependency, a current defect mislabeled as risk, correlated risks, and a proposed mitigation counted as already effective. Verify consistent scope and status.
