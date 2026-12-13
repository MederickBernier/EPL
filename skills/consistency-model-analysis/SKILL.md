---
name: consistency-model-analysis
description: Assess required and provided consistency guarantees for shared or replicated state. Use to analyze stale reads, ordering, conflict resolution, invariant enforcement, partitions, and convergence without confusing transaction isolation with distributed consistency.
---

# Consistency Model Analysis

## Objective and Boundaries

Determine which observations and state outcomes are allowed, required, or forbidden for a bounded workflow. Distinguish business invariants, database isolation, replication behavior, session guarantees, and cross-system convergence.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish workflows, readers and writers, authoritative state, topology, replication, caches, engine and client versions, existing contracts, and failure assumptions. Clarify acceptable staleness, conflict policy, and availability obligations instead of inventing them.

## Method

1. Express required behavior through concrete histories and invariants: which writes must be visible to whom, in what order, and under which conditions. Separate latency targets from consistency guarantees.
2. Map actual read and write paths through stores, replicas, caches, projections, and synchronization. Identify state ownership, transaction boundaries, session routing, and configuration differences.
3. Determine provided guarantees using authoritative version-specific documentation and actual settings. Do not infer guarantees solely from terms such as transactional, quorum, or eventual.
4. Examine concurrent writes, stale reads, partitions, failover, retries, and recovery. Identify outcomes that violate the business invariant and effective controls that prevent them.
5. Assess conflict detection and resolution, causal or version metadata, duplicate handling, and reconciliation where relevant. State preconditions for convergence and consequences of unresolved or silently discarded updates.
6. Compare stronger coordination, conditional writes, ownership restriction, explicit stale-state UX, or accepted eventual behavior according to actual needs. Explain availability, latency, and operational costs without using generic slogans as a design decision.
7. Define histories, instrumentation, and authorized checks capable of exposing material violations. Record observation limits and distinguish bounded experiments from a proof of all execution histories.

## Deliverable

Provide required and supplied guarantees, state-path map, illustrative allowed and forbidden histories, gaps, configuration evidence, alternatives, and verification needs. Keep unagreed policy and inferred platform behavior explicit.

## Verification and Completion

Check conclusions across relevant failure and deployment modes and validate source applicability. Complete when scoped consistency questions are answered or precise unknowns remain. Do not claim convergence simply because sampled replicas matched once.

## Operating Rules

Do not partition networks, change replication, flush caches, or alter production consistency settings without authorization. Protect state observations and distinguish actual tests from proposed histories.

## Initial Evaluation Cases

Exercise stale reads after a write, conflicting offline updates, quorum settings with misunderstood semantics, and a projection that never converges after a missed event. Verify explicit guarantees and convergence assumptions.
