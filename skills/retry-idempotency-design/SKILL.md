---
name: retry-idempotency-design
description: Design safe retry and duplicate-handling behavior for operations that may fail or complete ambiguously. Use to define idempotency keys, atomic deduplication, response replay, retry budgets, and recovery across local or distributed side effects.
---

# Retry and Idempotency Design

## Objective and Boundaries

Allow justified retries without unintended repeated effects. Distinguish identical requests, equivalent business intent, delivery duplicates, and naturally idempotent operations; do not promise exactly-once effects across uncoordinated resources.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish operation semantics, callers, side effects, transaction boundaries, error types, transport behavior, storage capabilities, and retention requirements. Clarify business identity, retry horizon, and acceptable duplicate policy where unresolved.

## Method

1. Trace success, rejection, timeout, cancellation, and partial completion. Identify when callers cannot tell whether work committed and which errors are actually safe to retry.
2. Define the identity of an operation and scope of deduplication, including actor or tenant boundaries. Specify key creation, reuse, payload equivalence, and behavior when a reused key carries different intent.
3. Design atomic coordination between reservation, processing state, business effects, and stored result within supported boundaries. Address concurrent duplicates and crashes before or after each durable step.
4. Define in-progress, completed, failed, and unknown states; response replay; conflict behavior; expiry; and cleanup. Account for late duplicates after key retention ends rather than assuming they cannot occur.
5. Address external side effects using their actual deduplication or reconciliation capabilities. Do not treat a local flag as proof that a remote effect occurred exactly once.
6. Define retry ownership, error classification, delay, jitter, attempt or elapsed-time budget, deadlines, and backpressure as appropriate. Prevent nested retry multiplication and unbounded loops.
7. Specify observability and recovery for stuck reservations, failed processing, and expired evidence. Protect keys and results according to their sensitivity and authorization scope.
8. Derive checks for simultaneous duplicates, changed payloads, interruption, unknown completion, expiry, and legitimate distinct operations.

## Deliverable

Provide operation identity rules, processing state machine, atomicity boundary, retry policy, duplicate responses, retention and recovery behavior, external-effect limits, and verification plan. Mark unagreed numeric limits explicitly.

## Verification and Completion

Walk concurrency and crash points through the design and verify actual storage guarantees when needed. Complete when duplicate and retry semantics are coherent within explicit assumptions. Distinguish designed guarantees from executed verification.

## Operating Rules

Do not replay live operations, introduce production retries, change retention, or modify remote systems without authorization. Protect sensitive request and response data and never invent provider guarantees or test results.

## Initial Evaluation Cases

Exercise concurrent identical requests, key reuse with changed intent, a crash after remote effect, and a duplicate after expiry. Verify scoped guarantees and explicit unresolved completion.
