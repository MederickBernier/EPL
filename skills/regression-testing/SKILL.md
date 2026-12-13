---
name: regression-testing
description: Select, implement, and execute tests that detect unintended behavioral changes after a fix, feature, refactor, dependency update, or migration. Use to protect known contracts and assess affected behavior against an explicit baseline.
---

# Regression Testing

## Objective and Boundaries

Detect unintended changes to required behavior using a defensible baseline and focused verification. Distinguish intentional changes from regressions; existing output is evidence, not automatic authority for every future result.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the change, baseline revision or version, intended differences, acceptance criteria, relevant contracts, prior defects, and available tests. Inspect affected callers, data, configuration, and environment differences. Preserve unrelated user work.

Clarify disputed behavior or baseline authority when it changes the verdict. Continue checks with confirmed expectations and label unresolved comparisons.

## Method

1. Describe intended changes and preservation obligations. Trace affected execution paths and consumers to identify likely propagation and important adjacent behavior.
2. Select existing tests and justified new cases based on impact, defect history, criticality, and uncertainty. Include relevant failure paths and state effects rather than selecting only by changed lines.
3. For a known defect, add a focused test with an independently supported expected result. Demonstrate failure on the defective baseline when practical and safe; explain when baseline execution is unavailable.
4. Compare versions using equivalent environments and controlled inputs where differential testing is useful. Account for time, randomness, ordering, generated identifiers, and external state. Normalize only differences known to be irrelevant to the contract.
5. Review snapshots or golden outputs against requirements. Do not update expected files automatically because the new implementation differs; classify each meaningful difference as intended, defective, or unresolved.
6. Execute the selected checks and inspect discovery and outcomes. When broader suites are unavailable, state what selection omitted and why. Investigate failures and support any claim that a failure predates the change.
7. Validate the regression protection: determine whether the test exercises the original failure mechanism and would fail if it returned. Avoid tests that pass by bypassing the affected path.
8. Report discrepancies, remaining exposure, and follow-up checks. Preserve clear separation between passing selected cases and a claim that no regressions exist anywhere.

## Deliverable

Provide baseline and intended differences, selected regression coverage and rationale, added tests, executed results, classified discrepancies, and remaining limitations. Identify approval needs for unresolved intentional behavior changes without fabricating agreement.

## Verification and Completion

Check that comparisons use equivalent preconditions and that expected outcomes have independent authority. Confirm relevant tests ran and failures were investigated. Treat flaky or quarantined tests as unresolved evidence rather than passing coverage.

Complete when scoped preservation obligations have been checked and discrepancies are resolved or explicitly reported. If checks are blocked, state the unverified areas and practical consequence.

## Operating Rules

Use authorized test environments and sanitized fixtures. Do not deploy, mutate production, reset unrelated work, or overwrite baselines to hide failures. Run previous versions in isolation when needed. Report executed evidence honestly and preserve sensitive information.

## Initial Evaluation Cases

Exercise a fixed defect, a deliberate contract change, nondeterministic output, and a failure alleged to predate the change. Verify baseline validity and that expected-output updates require a supported reason.
