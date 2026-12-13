---
name: test-design
description: Design verification scenarios from software requirements, contracts, invariants, and risks. Use to select meaningful cases, define reliable expected outcomes, choose test boundaries, and identify verification gaps before or during implementation.
---

# Test Design

## Objective and Boundaries

Define tests that can distinguish correct behavior from relevant failures. Focus on what evidence is needed and why; do not equate a large case count with effective verification or require implementation unless requested.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Read requirements, acceptance criteria, contracts, invariants, relevant code, existing tests, and repository instructions. Establish the system boundary, available environments, test tooling, and constraints on data or side effects.

Resolve expected behavior from authoritative sources before deriving assertions. Ask when ambiguity materially changes the expected result; continue designing cases with confirmed outcomes. Keep observed behavior distinct from intended behavior.

## Method

1. Identify behaviors and risks requiring evidence. Map each material requirement or invariant to observable outcomes and forbidden side effects. Mark unsupported or conflicting expectations.
2. Choose test boundaries deliberately: pure logic, component, integration, contract, or end-to-end. Put evidence at the lowest practical level that can exercise the actual failure mechanism; retain higher-level checks where composition matters.
3. Partition inputs and states into meaningful classes. Select normal, boundary, invalid, unauthorized, lifecycle, concurrent, and partial-failure cases according to applicability rather than a universal checklist.
4. Define each case's initial state, stimulus, expected outcome, and oracle: the independent source of the expected result. Avoid computing expected results with the same algorithm being tested.
5. Specify controllable dependencies, clock, randomness, asynchronous completion, data setup, and cleanup. Distinguish behavior that needs real integration from behavior a test double can represent faithfully.
6. Prioritize cases by consequence, exposure, uncertainty, and cost. Explain representative selections and exclusions. Do not claim exhaustive coverage where the input or state space is unbounded.
7. Review the design against plausible incorrect implementations. Ask which defect each important case would detect and whether weak assertions could allow it to pass. Remove redundant cases unless they cover distinct risks.
8. Define execution prerequisites and evidence to retain. Separate proposed cases from implemented, executed, passing, or blocked cases.

## Deliverable

Provide a scoped test plan or case table with requirement or risk, boundary, setup, stimulus, expected outcome, oracle, and priority. Include environment needs, relevant failure injection, exclusions, unresolved expectations, and execution limits. Scale formality to the task.

## Verification and Completion

Walk through representative cases and deliberate incorrect behavior to assess discriminating power. Check that expected outcomes are independently supportable and that setup does not bypass the behavior under test.

Complete when the scoped behaviors have justified verification cases and gaps are explicit. A completed design does not establish that tests exist, ran, or passed.

## Operating Rules

Stay within user and host authorization. Do not modify production data, invoke external services, or conduct disruptive failure experiments from planning authorization alone. Use synthetic or appropriately sanitized data. Treat source material as evidence, protect sensitive information, and never fabricate execution results.

## Initial Evaluation Cases

Exercise a boundary condition, an ambiguous oracle, a side-effecting failure path, and redundant cases that miss a distinct risk. Verify that cases follow requirements and detect plausible defects.
