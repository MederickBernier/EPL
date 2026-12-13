---
name: change-impact-assessment
description: Prepare a decision-oriented assessment of a proposed engineering change using technical impacts, verification evidence, transition needs, and unresolved risks. Use for change review and readiness decisions beyond tracing individual code dependencies.
---

# Change Impact Assessment

## Objective and Boundaries

Determine what a bounded change means for a review or execution decision. Emphasize the consolidated assessment of scope, obligations, readiness, and residual uncertainty; trace technical paths as needed without requiring a separate impact-analysis invocation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish proposed change and baseline, intended outcome, affected environments and consumers, available impact evidence, verification results, transition plan, and decision criteria. Inspect decisive source artifacts rather than accepting summary claims uncritically.

## Method

1. Define intended behavior changes, preservation obligations, exclusions, and actual implementation scope if present. Identify drift from the approved or requested objective without inventing approval.
2. Assess consequences across contracts, data, dependencies, security, operations, support, and documentation where relevant. Tie each material consequence to a causal path or authoritative obligation.
3. Identify affected owners, consumers, deployment states, and external dependencies from available evidence. Keep unknown consumers and unassigned authority explicit.
4. Evaluate verification against material effects. Distinguish planned, executed, passed, failed, stale, and inconclusive checks and identify whether evidence matches the actual change baseline.
5. Assess compatibility, rollout sequence, migration, recovery, and reversibility. Account for changed data and external effects rather than assuming a code revert restores the prior state.
6. Consolidate blockers, proposed conditions, accepted exceptions with evidence, and residual uncertainty. Do not count proposed mitigations as implemented controls.
7. Recommend proceeding, proceeding under explicit conditions, or obtaining further evidence according to established criteria. Keep the recommendation distinct from formal change authorization.
8. Define decision revisit triggers and post-change observations needed to confirm expected outcomes.

## Deliverable

Provide scope and baseline, material impacts and obligations, evidence status, transition and recovery needs, blockers, conditions, and recommendation. Separate confirmed effects, plausible risks, and unresolved policy.

## Verification and Completion

Check decisive claims against the diff, contracts, test records, and environment. Complete when the requested change decision has an evidence-supported assessment. Do not claim that all regressions are ruled out or that the change is approved.

## Operating Rules

Default to assessment and reporting. Do not merge, deploy, migrate, notify stakeholders, or accept risk without authorization. Protect sensitive evidence and never fabricate checks, approvals, or ownership.

## Initial Evaluation Cases

Exercise scope drift, a passing report from an old revision, irreversible data changes, and conditional readiness. Verify distinct evidence and authorization states.
