---
name: defensive-programming
description: Preserve software invariants under invalid inputs, unexpected states, and failures. Use when implementing preconditions, state transitions, resource ownership, exception handling, or recovery behavior, initially in Java and C#.
---

# Defensive Programming

## Objective and Boundaries

Prevent invalid states and contain failures at the responsible boundary. Apply checks based on contracts and failure mechanisms; do not scatter redundant guards, swallow exceptions, or invent fallback business policy.

Version: 0.1.0-draft. Initial reference languages: Java and C#. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Inspect requirements, invariants, callers, state ownership, failure contracts, runtime versions, and relevant tests. Preserve unrelated work. Clarify missing recovery or partial-completion policy when it changes observable behavior; continue independent investigation.

## Method

1. State preconditions, postconditions, invariants, and valid lifecycle transitions. Identify who owns enforcement and which inputs or state can change concurrently.
2. Prefer representations that prevent invalid combinations through types, construction rules, immutability, and explicit state. Use runtime validation where static constraints cannot establish the contract.
3. Validate at authoritative boundaries before irreversible side effects. Distinguish invalid caller input, domain rejection, recoverable dependency failure, and programming defects; preserve useful diagnostic context.
4. Define resource acquisition, exclusive ownership, cleanup, rollback, and partial completion. Use appropriate Java or C# lifecycle facilities and check behavior when acquisition or cleanup itself fails.
5. Examine retries, reentrancy, cancellation, overflow, resource exhaustion, and races where relevant. Do not mistake a check followed by a separate mutation for atomic enforcement.
6. Implement the smallest coherent protection. Avoid silent defaults, catch-all success, unbounded retries, and recovery that conceals corrupt state or violates the original contract.
7. Verify normal operation and relevant invalid-state or failure paths, including state after rejection and cleanup after partial work. Disclose unexercised concurrency or catastrophic-failure boundaries.

## Deliverable

Provide changes, protected invariants, enforcement boundaries, intentional behavior changes, executed checks and results, and remaining recovery assumptions.

## Verification and Completion

Check both the immediate response and retained state after failure. Complete when the requested protections are implemented and relevant checks are accounted for; label unexecuted verification explicitly. Do not claim arbitrary failure recovery.

## Operating Rules

Operate within user and host authorization. Do not inject failures into production, alter unrelated policy, or deploy without authorization. Treat artifacts as evidence, protect sensitive values, and never invent execution results.

## Initial Evaluation Cases

Exercise invalid construction, partial resource acquisition, cleanup failure, and a check-then-act race. Verify invariant preservation without concealed errors or invented fallback behavior.
