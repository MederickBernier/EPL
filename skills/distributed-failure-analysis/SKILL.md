---
name: distributed-failure-analysis
description: Investigate failures spanning services, devices, brokers, or storage boundaries. Use to analyze timeouts, partitions, retry amplification, ambiguous completion, stale state, and cascading effects with evidence from multiple participants.
---

# Distributed Failure Analysis

## Objective and Boundaries

Explain how a bounded cross-component failure occurred or could propagate and what completion and recovery evidence is available. Do not impose a single timeline on unsynchronized clocks or assume a failed response means no work occurred.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish incident or scenario, topology, participants and versions, contracts, state ownership, deployment changes, and authorized traces, logs, metrics, and queue or database evidence. Distinguish actual events from modeled failure conditions.

## Method

1. Define expected end-to-end behavior and observed deviations. Identify user impact and known, partial, or unknown completion at each participant.
2. Reconstruct causal relationships using correlation, message identity, sequence, and state evidence. Record clock offsets, missing traces, sampling, and incompatible baselines rather than assuming timestamp order is reliable.
3. Trace timeouts, cancellations, retries, acknowledgment, commits, and side effects. Distinguish transport failure from provider rejection and business failure.
4. Evaluate partition, delay, reordering, duplication, overload, and dependency unavailability where relevant. Examine retry feedback, queue growth, exhausted pools, and cascading resource contention.
5. Assess containment and consistency boundaries, including circuit behavior, isolation, durable handoff, and deduplication. Check real configuration and enforcement rather than relying on pattern names.
6. Compare competing mechanisms and investigate counterevidence. Use isolated reproductions or targeted observations only within authorized scope; a symptom disappearing after restart does not prove its cause.
7. Recommend containment, reconciliation, replay, correction, and diagnostic improvements separately. Account for irreversible effects, duplicate processing, and failed recovery actions.
8. State confidence and missing participant evidence. Identify which further observation could resolve material uncertainty.

## Deliverable

Provide participant and causal views, evidence-backed failure sequence, propagation and state outcomes, competing explanations, recovery options, verification status, and gaps. Separate confirmed mechanisms from plausible alternatives.

## Verification and Completion

Check conclusions against relevant participants and final state rather than only caller logs. Complete when scoped failure paths are explained or unknowns precisely localized. Do not claim recovery without evidence for affected state and consumers.

## Operating Rules

Do not partition production networks, replay messages, restart services, alter live state, or publish incident details without authorization. Bound experiments, protect distributed diagnostics, and never fabricate correlations or traces.

## Initial Evaluation Cases

Exercise timeout after remote commit, unsynchronized clocks, retry overload, and incomplete tracing. Verify causal ordering and explicit unknown completion.
