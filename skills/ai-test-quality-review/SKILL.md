---
name: ai-test-quality-review
description: Evaluate AI-generated tests for meaningful assertions, valid oracles, real behavior coverage, isolation, and reproducibility. Use to detect tautological checks, excessive mocking, vacuous passes, brittle fixtures, and tests that legitimize the implementation's defects.
---

# AI Test Quality Review

## Objective and Boundaries

Determine whether generated tests provide useful independent evidence for the intended behavior. Evaluate observed test design rather than assuming AI authorship makes tests weak or a large test count makes them effective.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish original requirements, target behavior, implementation baseline, generated test diff, test framework and configuration, and actual run records. Inspect fixtures, doubles, helper assertions, and discovery rules, not only individual test names.

## Method

1. Map important tests to requirements or risks and identify the independent basis of expected results. Look for the implementation algorithm copied into the oracle or snapshots accepted without review.
2. Trace setup and execution to the relevant behavior. Check whether mocks, direct state injection, alternate code paths, or premature failures bypass the mechanism the test claims to verify.
3. Examine assertions for meaningful outputs, state changes, errors, and forbidden side effects. Flag tests that merely assert non-null, no exception, or a mock's own configured response when those do not establish the contract.
4. Assess normal, boundary, invalid, and failure coverage according to actual scope. Identify redundant cases and absent material behaviors without demanding an arbitrary count or coverage percentage.
5. Review isolation, deterministic inputs, clocks, randomness, scheduling, resource cleanup, and shared fixtures. Distinguish legitimate bounded asynchronous observation from arbitrary sleeps and order dependence.
6. Check discovery, skips, configuration, and execution results. A passing runner with no relevant discovered tests is not behavioral evidence.
7. Evaluate sensitivity to plausible defects through reasoned inspection or safe temporary perturbations when justified and authorized. Restore any changes; do not require mutation testing for every small review.
8. Recommend targeted improvements tied to the missing property. Keep test defects, product defects, and disputed requirements separate rather than changing expected results to make the suite pass.

## Deliverable

Provide prioritized findings with test location, claimed property, actual evidence, plausible missed defect, correction direction, executed checks, and unexamined behavior. Recognize sound tests as such when supported.

## Verification and Completion

Confirm findings against fixture and helper behavior and actual discovery. Complete when scoped test quality and limits are clear. Passing tests support only their effective assertions and exercised conditions.

## Operating Rules

Default to inspection and authorized isolated execution. Do not weaken assertions, edit production semantics, leave deliberate defects, or access live external resources without authorization. Protect fixtures and never fabricate failing or passing runs.

## Initial Evaluation Cases

Exercise a mock asserting its own response, a duplicated faulty oracle, a skipped test suite, and a well-designed independent test. Verify defect sensitivity without authorship bias.
