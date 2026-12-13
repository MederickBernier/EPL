---
name: transaction-design
description: Design transaction and consistency boundaries for state-changing operations. Use to assess atomicity, isolation, concurrent updates, retries, partial completion, and recovery across databases or external effects without assuming distributed atomicity.
---

# Transaction Design

## Objective and Boundaries

Define which state transitions must succeed together and how concurrent or interrupted work preserves required invariants. Distinguish local database guarantees, application behavior, and external effects; a transaction annotation alone does not establish the boundary.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish operation semantics, invariants, authoritative state, engine and framework versions, callers, external effects, concurrency, and recovery policy. Inspect actual transaction configuration, connection or context ownership, and existing tests.

Clarify required consistency and unknown-completion policy where they affect the design. Keep unconfirmed service guarantees and isolation assumptions explicit.

## Method

1. Map reads, decisions, writes, messages, external calls, and irreversible effects in execution order. Identify which resources can participate in the same actual atomic boundary.
2. State invariants and required visibility under concurrent execution. Analyze relevant lost updates, write skew, nonrepeatable reads, phantom effects, and check-then-act races against actual engine semantics.
3. Choose isolation and enforcement mechanisms such as constraints, conditional updates, version checks, or locking according to the invariant. Consider contention, deadlocks, lock duration, and retry behavior rather than selecting maximum isolation blindly.
4. Verify framework boundary behavior, including nested calls, asynchronous work, connection reuse, exception handling, and commit timing. Do not assume source-level annotations apply to every invocation path.
5. Define rollback, cancellation, timeout, and unknown completion. Specify safe retry scope and idempotency where needed; retries can repeat work outside the database transaction.
6. For cross-resource effects, compare supported coordination, an outbox or inbox, staged state, or compensating workflows where appropriate. State delivery, duplicate, ordering, and recovery semantics; do not claim exactly-once effects without a scoped mechanism.
7. Define recovery and reconciliation for partial progress and failed compensation. Identify authoritative owners and intervention requirements without inventing business reversal policy.
8. Derive focused concurrency and failure checks using the actual engine or representative environment. Explain behavior under normal work, conflicting updates, interruption, and replay.

## Deliverable

Provide operation and state sequence, transaction boundaries, invariant enforcement, isolation rationale, retry and completion semantics, external-effect strategy, recovery obligations, verification plan, and unresolved decisions.

## Verification and Completion

Walk competing executions and failure points through the design. Validate version-specific guarantees with authoritative documentation when needed and actual checks when authorized. Complete the requested design with unverified assumptions explicit; do not claim runtime atomicity from diagrams alone.

## Operating Rules

Do not alter isolation, inject faults, hold production locks, replay operations, or implement schema changes without authorization. Protect data and report proposed experiments separately from executed evidence.

## Initial Evaluation Cases

Exercise write skew, timeout after commit, a message sent before rollback, and a retry repeating an external effect. Verify explicit boundaries and invariant-based reasoning.
