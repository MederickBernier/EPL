---
name: operational-readiness-review
description: Assess whether a bounded product or release has the evidence, capabilities, and ownership needed for operation. Use to review deployment prerequisites, monitoring, recovery, support, capacity assumptions, and unresolved operational blockers before a readiness decision.
---

# Operational Readiness Review

## Objective and Boundaries

Prepare an evidence-based readiness assessment against agreed operating conditions. Separate technical assessment from release authorization; do not infer readiness from completed checklists or claim untested recovery works.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish release baseline, environment, expected load, service and support commitments, acceptance criteria, operational roles, and decision authority. Inspect deployment records, runbooks, monitoring, security evidence, capacity results, backup and recovery records, and known issues.

## Method

1. Define the operating scope, release identity, critical workflows, dependencies, and prerequisites. Separate applicable criteria from irrelevant checklist items and unresolved expectations.
2. Assess deployment and configuration reproducibility, artifact identity, access management, dependency readiness, and mixed-version constraints using actual evidence.
3. Review observability, alert response, diagnostics, support procedures, maintenance, and incident escalation. Distinguish documented roles from available ownership and actual access.
4. Assess capacity and resource assumptions against representative evidence. Identify untested workloads and scaling or saturation behavior without inventing thresholds.
5. Review backups, restoration, rollback or forward recovery, reconciliation, and continuity. Check dates, baseline relevance, and actual rehearsal results; a configured backup is not proof of restoration.
6. Examine known defects, security risks, supplier dependencies, update support, and retirement obligations relevant to operation. Separate technical findings from authorized exceptions and proposed acceptance.
7. Classify criteria as supported, failed, incomplete, or not applicable with reasons. Identify concrete blockers, conditions, and owners when known; do not invent sign-off or turn missing evidence into a pass.
8. Recommend readiness, conditional readiness, or not ready according to established criteria, with explicit limitations and authority needs. Describe what must change before reassessment.

## Deliverable

Provide scope and baseline, criterion-to-evidence mapping, supported capabilities, blockers, proposed conditions, unresolved ownership, and recommendation. Keep formal approval status separate from the assessment conclusion.

## Verification and Completion

Check decisive artifacts for freshness and relevance and walk representative incidents through available procedures. Complete when the requested readiness question has a reviewable evidence-backed assessment. Do not claim operational performance from documents alone.

## Operating Rules

Default to inspection. Do not approve releases, change live access, execute restoration, page teams, or operate production without authorization. Protect runbooks and credentials and never fabricate drills, staffing, or acceptance.

## Initial Evaluation Cases

Exercise untested restoration, unowned alerts, capacity evidence from an irrelevant baseline, and conditional release criteria. Verify honest blockers and distinct approval status.
