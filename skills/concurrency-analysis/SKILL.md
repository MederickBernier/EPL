---
name: concurrency-analysis
description: Investigate synchronization, shared-state ownership, race conditions, deadlocks, and concurrent lifecycle behavior. Use to assess thread, task, process, or database interactions using explicit invariants and supported runtime semantics.
---

# Concurrency Analysis

## Objective and Boundaries

Determine whether overlapping operations preserve required invariants and progress. Separate safety, visibility, atomicity, ordering, and liveness rather than assuming a lock or concurrent collection solves all of them.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish execution model, runtime and framework versions, shared resources, ownership, lifecycle contracts, synchronization primitives, and relevant tests. Inspect callers and callbacks, including asynchronous and reentrant paths. Clarify missing ordering or progress obligations.

## Method

1. Identify concurrent actors, shared mutable state, invariants, and operations expected to be atomic. Distinguish thread-local, process-local, shared database, and distributed resources.
2. Map reads, writes, publication, synchronization, callbacks, and resource acquisition. Check actual memory and visibility semantics from authoritative runtime documentation when needed.
3. Construct concrete interleavings for check-then-act, lost update, stale observation, unsafe publication, and lifecycle overlap where applicable. Explain violated outcomes rather than labeling every unsynchronized access a defect.
4. Examine lock order, blocking while holding locks, callbacks, reentrancy, cancellation, and cleanup. Identify deadlock, starvation, livelock, and ownership escape with supported trigger conditions.
5. Check whether existing primitives protect compound invariants and all access paths. Atomic fields or thread-safe containers do not automatically make multi-step operations atomic.
6. Compare containment options such as immutable state, exclusive ownership, serialization, narrow locking, transactions, or conditional updates. State scope and trade-offs without reflexively increasing locking.
7. Validate important cases using deterministic coordination or model-based reasoning where feasible. Treat stress tests as exploration; repeated passing runs do not prove the absence of races.
8. Report findings, counterevidence, required assumptions, and focused verification. Implement changes only when requested.

## Deliverable

Provide actor and ownership mapping, critical invariants, failing interleavings or progress cycles, evidence, correction options, executed checks, and remaining coverage limits.

## Verification and Completion

Check reachability, synchronization boundaries, and failure or cancellation behavior. Complete when scoped concurrency claims are supported or explicitly unresolved. Do not generalize process-local protection to multiple processes or nodes.

## Operating Rules

Default to analysis and isolated checks. Do not induce production races, deadlocks, or unbounded stress without authorization. Preserve user work, protect diagnostic data, and distinguish reasoned schedules from observed executions.

## Initial Evaluation Cases

Exercise compound operations on a concurrent map, reentrant callbacks, reversed lock order, and a process-local lock protecting shared database state. Verify scope-aware conclusions.
