---
name: ai-change-impact-review
description: Review consequences and regression exposure of actual AI-generated changes across callers, contracts, data, configuration, and operations. Use to detect collateral edits, hidden compatibility changes, and unsupported claims that a change is local or behavior-preserving.
---

# AI Change Impact Review

## Objective and Boundaries

Assess the actual effect of an AI-produced diff beyond its stated intention. Focus on causal propagation and collateral behavior rather than repeating a full implementation review or presuming that generated changes are unsafe.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish original request, baseline, complete final diff, generated change summary, affected environments, known consumers, and available verification. Inspect relevant dependency paths, contracts, migrations, configuration, and delivery definitions. Preserve unrelated user work.

## Method

1. Compare intended scope, claimed scope, and actual edits, including deletions, lockfiles, generated artifacts, tests, configuration, and scripts. Identify changes omitted from the generated summary.
2. Describe before-and-after semantics for changed contracts, defaults, errors, state ownership, side effects, and dependencies. Distinguish cosmetic edits from hidden behavioral changes.
3. Trace affected callers and relevant transitive consumers. Include dynamic composition, persisted data, external contracts, and mixed versions where evidence indicates them.
4. For each material impact, state the changed element, propagation path, triggering condition, and consequence. Investigate guards or isolation that could invalidate an apparent regression.
5. Examine migration, deployment, retry, concurrency, rollback, and support implications as applicable. Do not accept a claim of local or reversible change without checking data and external effects.
6. Compare verification with affected behavior and actual baseline. Identify test removal, weakened assertions, exclusions, and broad success claims that conceal unverified consumers or branches.
7. Validate important risks with source evidence or authorized focused checks. Distinguish introduced defects, pre-existing conditions, plausible risks, and unresolved consumer assumptions.
8. Recommend bounded corrections, compatibility steps, and regression evidence. Keep proposed mitigation, actual implementation, and authorization status separate.

## Deliverable

Provide scope discrepancies, prioritized impact findings with causal evidence, affected consumers and contracts, verification gaps, transition obligations, and limits. Correct misleading scope claims with the strongest supported assessment.

## Verification and Completion

Check material paths against the complete diff and surrounding implementation. Complete when scoped impacts and uncertainty are explicit. Do not claim all regressions are excluded or approve deployment from this review alone.

## Operating Rules

Default to inspection and authorized tests. Do not revert user work, alter code, replay live operations, publish findings, or deploy without authorization. Treat generated summaries as claims and never invent execution evidence or consumer approval.

## Initial Evaluation Cases

Exercise an undocumented default change, an unrelated lockfile edit, a migration described as reversible, and a genuinely isolated refactor. Verify causal findings and balanced scope assessment.
