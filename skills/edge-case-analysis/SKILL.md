---
name: edge-case-analysis
description: Identify boundary conditions and uncommon state combinations that can violate software contracts. Use to examine input limits, lifecycle transitions, concurrency, partial failures, and environmental assumptions and derive focused examples or verification recommendations.
---

# Edge Case Analysis

## Objective and Boundaries

Find consequential cases missed by the normal workflow and explain the mechanism by which they could fail. Keep analysis grounded in the scoped contract rather than generating an unlimited list of imaginary problems.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect the operation, expected behavior, invariants, types, state transitions, external dependencies, runtime limits, and existing tests. Identify whether the task asks for analysis, test cases, or implementation.

Clarify expected outcomes that cannot be derived from established policy. Continue identifying cases with confirmed contracts and mark ambiguous behavior explicitly.

## Method

1. Partition relevant inputs and states by behavior. Identify actual boundaries such as empty or maximum collections, absent values, numeric limits, exact thresholds, and invalid combinations.
2. Examine immediately before, at, and after meaningful boundaries. Include units, precision, encoding, overflow, and time semantics only where they can affect the operation.
3. Trace lifecycle cases: first use, repeated use, duplicate identity, restart, stale state, cancellation, teardown, and use after failure where applicable.
4. Examine interactions that single-input tests miss, including mutually dependent fields, role-resource combinations, concurrent changes, retry after unknown completion, and partial dependency failure.
5. For each candidate, state preconditions, stimulus, expected behavior or unresolved policy, plausible failure mechanism, and observable consequence. Distinguish a reachable defect from a hypothetical condition with no evidence of relevance.
6. Prioritize by consequence, reachability, novelty relative to existing coverage, and verification cost. Use representative combinations or justified combinatorial techniques rather than claiming exhaustive coverage.
7. Validate material candidates through source tracing or bounded authorized examples. Check existing guards and invariants that may make a proposed case impossible.
8. Recommend focused tests, clarification, or controls and disclose unexplored state regions. Implement changes only when authorized.

## Deliverable

Provide prioritized cases with setup, trigger, expected result, causal mechanism, evidence, and recommended verification. Separate confirmed defects, untested risks, impossible cases, and undefined policy.

## Verification and Completion

Check reachability and oracle support for important cases. Complete when the requested behavior has a useful set of justified boundary and interaction cases with limits disclosed. Do not imply all combinations have been explored.

## Operating Rules

Use authorized isolated resources for dynamic checks. Do not run unbounded load, destructive inputs, production races, or unrelated fuzzing without authorization. Protect sensitive values and report actual checks separately from suggestions.

## Initial Evaluation Cases

Exercise an exact threshold, invalid cross-field combination, retry after timeout, and a case excluded by a proven invariant. Verify relevance and precise expected outcomes.
