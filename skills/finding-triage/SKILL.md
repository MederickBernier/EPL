---
name: finding-triage
description: Validate, deduplicate, classify, and prioritize security or analyzer findings. Use to determine actionable defects, false positives, contextual risk, ownership, and next investigation steps while preserving original evidence and disposition rationale.
---

# Finding Triage

## Objective and Boundaries

Turn incoming findings into justified dispositions and actionable priorities. Triage is an evidence-based decision process; do not equate suppression, risk acceptance, or ticket closure with remediation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Collect finding identifiers, rule or advisory descriptions, locations, report provenance, source revision, affected artifacts, and relevant ownership conventions. Inspect code, configuration, callers, and existing dispositions. Flag stale or incomplete reports.

## Method

1. Normalize essential fields while preserving original evidence, tool severity, and provenance. Reconcile duplicates by shared mechanism and affected behavior without discarding distinct exposures.
2. Validate applicability and reachability. Check data flow, preconditions, platform behavior, configuration, and effective controls. Separate a tool's pattern match from a demonstrated violation.
3. Classify as confirmed, false positive with evidence, duplicate, not applicable, or needing investigation according to local practice. Keep accepted risk and remediation status separate from technical validity.
4. Assess consequence, exposure, actor privileges, operational importance, and uncertainty. Explain contextual priority rather than inheriting tool severity blindly or inventing quantitative likelihood.
5. Identify the responsible component or proposed owner from available evidence. Do not invent an assigned person, approval, deadline, or organizational risk acceptance.
6. Recommend correction, further investigation, monitoring, or a documented acceptance decision. Specify acceptance evidence and revisit triggers for temporary controls or changing assumptions.
7. Check consistency across similar findings and retained exceptions. Do not bulk-dismiss cases solely because one representative item was invalid unless shared applicability is established.

## Deliverable

Provide a triage table with original identifier, location, validation evidence, disposition, contextual priority, owner status, next action, and uncertainty. Clearly separate proposed decisions from approved ones.

## Verification and Completion

Recheck dispositions against source and configuration. Complete when scoped findings have supported outcomes or explicit investigation needs. Unresolved evidence remains unresolved; a quiet queue is not a security metric.

## Operating Rules

Default to analysis and recommendations. Do not close tickets, suppress rules, accept organizational risk, send assignments, or edit external systems without authorization. Protect sensitive evidence and never fabricate validation or approval.

## Initial Evaluation Cases

Exercise a confirmed defect, a guarded false positive, duplicate reports, and a valid finding awaiting risk acceptance. Verify technical status remains distinct from workflow status.
