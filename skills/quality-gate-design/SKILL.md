---
name: quality-gate-design
description: Design measurable verification and acceptance gates for changes or releases. Use to define meaningful pass, fail, inconclusive, and exception behavior tied to requirements and risks rather than arbitrary metrics or tool success alone.
---

# Quality Gate Design

## Objective and Boundaries

Define gates that provide useful decision evidence without obstructing work through irrelevant checks. Separate gate design, implementation, effective enforcement, and final release authority.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish change or release scope, requirements, risks, existing checks, CI capabilities, failure history, execution cost, and decision authority. Inspect actual test discovery, tool configuration, and current enforcement where accessible.

## Method

1. State the decisions each gate supports and the defect or unmet obligation it should detect. Reject checks whose metric has no defensible relationship to the decision.
2. Define evidence source, scope, baseline, freshness, environment, expected outcome, and applicability. Specify what passing demonstrates and what it leaves unverified.
3. Select thresholds from established requirements or justified evidence. Mark proposed limits; do not invent coverage, performance, or vulnerability thresholds as approved policy.
4. Define pass, fail, skipped, unavailable, stale, and inconclusive outcomes. Prevent missing tests, empty reports, path filters, or analyzer failures from silently producing successful evidence.
5. Specify trigger conditions, dependency ordering, trusted execution, artifact identity, and enforcement location. Distinguish a workflow check from an effective merge or release requirement.
6. Define exception authority, rationale, scope, review conditions, and retained evidence. Keep authorized acceptance distinct from disabling a gate or declaring a finding fixed.
7. Balance signal quality, runtime, false failures, maintainability, and risk. Use layered checks and targeted execution where supported; do not weaken a useful gate merely because it discovers defects.
8. Validate the design with passing, failing, missing-evidence, bypass, and exception scenarios. Define monitoring and revision triggers for ineffective or obsolete gates.

## Deliverable

Provide a gate table with purpose, applicability, evidence, decision rules, enforcement needs, exception process, cost, and limits. Include validation scenarios and unresolved policy decisions.

## Verification and Completion

Check that proposed gates detect relevant failure and cannot pass through absent evidence. Complete when gate decisions are reviewable and implementable in principle. Do not claim enforcement or quality improvement before implementation and observation.

## Operating Rules

Do not change CI, repository protections, thresholds, approvals, or releases without authorization. Protect sensitive reports and distinguish proposed policy from accepted policy and observed enforcement.

## Initial Evaluation Cases

Exercise zero discovered tests, a stale report, a justified exception, and a high metric masking weak evidence. Verify decision semantics and explicit authority.
