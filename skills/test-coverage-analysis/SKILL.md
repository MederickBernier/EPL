---
name: test-coverage-analysis
description: Assess test coverage against requirements, behavior, risk, and instrumented code execution. Use to interpret coverage reports, identify weak assertions and untested paths, and prioritize verification gaps without treating percentages as correctness evidence.
---

# Test Coverage Analysis

## Objective and Boundaries

Explain what current tests demonstrate, what they merely execute, and which material behaviors lack evidence. Combine code-execution metrics with contract and risk analysis; keep their meanings distinct.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the analysis scope, baseline revision, requirements, critical behaviors, relevant tests, test-run results, and available coverage reports. Inspect instrumentation, test filters, environment, generated-code handling, and exclusions.

Check report freshness and source correspondence before using metrics. Ask for missing requirements only where they prevent a behavioral judgment; continue analyzing confirmed contracts and label incomplete scope.

## Method

1. Inventory applicable verification: unit, integration, contract, end-to-end, manual, property-based, or mutation evidence where available. Record what actually ran, skipped, failed, or was blocked.
2. Validate each coverage report's revision, instrumentation scope, execution environment, included suites, filters, and exclusions. Do not attribute an old or partial report to the current change.
3. Interpret line, statement, branch, condition, or function coverage according to the tool. Distinguish executing a branch from checking its result and avoid equating branch coverage with all condition combinations.
4. Map important requirements and invariants to tests and assertions. Examine whether assertions check outcomes, state transitions, errors, and forbidden side effects, or merely confirm that execution returns.
5. Investigate relevant uncovered and weakly asserted behavior: boundary values, rejection, authorization, recovery, partial side effects, concurrency, configuration, and consumer compatibility where applicable.
6. Evaluate uninstrumented components and exclusions explicitly. Generated or external code may reasonably be excluded from a metric while its integration contract still needs evidence. Do not improve scores by hiding material paths.
7. Prioritize gaps by consequence, exposure, uncertainty, and cost of verification. Recommend the smallest meaningful checks and identify legitimate cases where extra tests would add little value.
8. Summarize coverage with separate views of instrumented execution, behavioral evidence, and remaining uncertainty. Avoid unsupported global completion or effectiveness percentages.

## Deliverable

Provide report provenance, metric definitions and exclusions, a behavior-to-evidence mapping, prioritized gaps, and focused recommendations. Distinguish no test, a test not run, executed but unasserted behavior, and a failing or inconclusive check.

## Verification and Completion

Sample important covered and uncovered paths against source and assertions. Check whether suite filtering, skipped tests, stale artifacts, or instrumentation gaps change conclusions. Report any inability to reproduce the metrics.

Complete when the scoped evidence and gaps are explained to a disclosed depth. Passing tests and high code coverage do not establish complete behavior coverage, security, or correctness.

## Operating Rules

Default to inspection and reporting; execute authorized test and coverage commands only in suitable environments. Do not change thresholds, exclusions, tests, or production code unless the task authorizes changes. Protect sensitive reports and never invent missing measurements.

## Initial Evaluation Cases

Exercise high line coverage with weak assertions, a stale report, a justified exclusion with integration risk, and a critical uncovered failure path. Verify that prioritization follows behavior and risk rather than percentage alone.
