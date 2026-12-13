---
name: unit-testing
description: Implement or improve focused unit tests for software behavior and invariants. Use to test isolated logic, reproduce a defect, strengthen assertions, or reduce brittle coupling to implementation details while keeping test dependencies controlled.
---

# Unit Testing

## Objective and Boundaries

Create focused tests that verify a bounded unit's observable contract and expose relevant defects. Define the unit boundary explicitly; do not assume that every class requires its own test class or that every collaborator must be mocked.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Inspect the target behavior, requirements, code, existing tests, framework versions, build commands, and repository conventions. Establish the relevant public or internal contract and available test seams. Preserve unrelated working-tree changes.

Ask about unresolved behavior that changes assertions. Continue inspecting and testing confirmed paths; do not freeze an apparent defect into the expected result without identifying the conflict.

## Method

1. Define the behavior boundary and independent expected outcomes. For a bug fix, identify the failing condition and, when feasible, demonstrate that a regression test fails for the relevant reason before the fix.
2. Choose meaningful normal, boundary, invalid, and failure cases. Derive assertions from contracts or independently reasoned examples rather than reproducing the implementation algorithm.
3. Keep inputs and fixtures minimal and readable. Control relevant time, randomness, identifiers, and scheduling. Avoid dependence on execution order, shared mutable fixtures, arbitrary sleeps, or machine-specific state.
4. Use real lightweight collaborators where practical. Use stubs or fakes to control relevant behavior and mocks when interactions are part of the contract. Do not let permissive doubles silently stand in for unverified external behavior.
5. Assert observable values, state transitions, errors, and forbidden side effects. Check relevant state after rejection. Avoid asserting private call sequences unless ordering itself is a requirement.
6. Keep tests independently executable and ensure resources are released on failure. Make failures explain which behavior is violated without printing sensitive values.
7. Run focused tests and applicable build or type checks. Confirm test discovery, relevant test counts, and failures rather than assuming a successful runner exercised the new tests.
8. Review whether a plausible wrong result would fail the test. Remove brittle or duplicated assertions that add maintenance cost without distinct behavioral evidence.

## Deliverable

Provide test changes and a concise explanation of covered behaviors, choice of doubles, executed commands and results, and unverified assumptions. Identify integration behavior deliberately excluded from the unit boundary.

## Verification and Completion

Check that tests fail when the targeted behavior is wrong, using a known defect, a safe temporary perturbation, or reasoned assertion inspection appropriate to scope. Do not leave perturbations in the working tree. Use stronger experiments only when their cost is justified.

Complete when the requested tests are implemented and executed with results disclosed. If execution is blocked, report the tests as unverified. Passing unit tests do not establish external integration correctness.

## Operating Rules

Modify tests and necessary test seams within the authorized task. Do not change production semantics merely to satisfy tests, weaken assertions to obtain green results, or expose secrets in fixtures. Run checks in authorized environments and report actual results separately from proposed checks.

## Initial Evaluation Cases

Exercise deterministic logic, a rejected operation with no side effect, a clock-dependent rule, and an over-mocked test that passes a wrong implementation. Verify meaningful assertions, isolation, and discovery.
