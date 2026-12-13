---
name: api-contract-review
description: Review API contracts and implementations for semantic agreement, compatibility, and caller-provider assumptions. Use to assess requests, responses, errors, authorization, side effects, and version changes across HTTP, RPC, or in-process interfaces.
---

# API Contract Review

## Objective and Boundaries

Identify inconsistencies between specified behavior, provider implementation, and consumer expectations. Review existing or changed contracts rather than redesigning the API without a demonstrated need.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish baseline, changed contract, protocol and versions, consumers, compatibility policy, and intended behavior. Inspect schemas, signatures, provider paths, client usage, examples, configuration, and relevant tests. Mark unknown external consumers explicitly.

## Method

1. Identify operations, preconditions, identity and authorization context, required outcomes, and side effects. Separate documented guarantees from accidental implementation behavior.
2. Compare field types, requiredness, null and absent semantics, identifiers, units, encodings, enum values, collections, and ordering across specification, provider, and consumers.
3. Review errors, status or exception mapping, cancellation, timeouts, and unknown completion. Check whether consumers can distinguish rejection from potentially committed work.
4. Assess retries, idempotency, concurrent updates, pagination, filtering, and limits where relevant. Schema validity alone does not establish these behavioral guarantees.
5. Evaluate compatibility for old and new consumers, generated clients, stored payloads, and mixed deployment versions. Consider stricter validation and changed defaults as possible breaking changes, not merely schema additions.
6. Investigate suspected discrepancies using callers, guards, actual framework behavior, and bounded synthetic examples. Distinguish confirmed violations, undefined policy, and optional improvements.
7. Recommend focused corrections and verification, identifying the responsible side and transition needs. Do not assume changing the specification legitimizes an incompatible implementation.

## Deliverable

Provide prioritized findings with operation and location, conflicting expectations, triggering conditions, consequence, evidence, compatibility impact, and recommended checks. Include review scope and unavailable consumer evidence.

## Verification and Completion

Check material findings against actual provider and consumer paths. Complete when scoped contract questions have supported outcomes or explicit gaps. Passing schema validation does not establish end-to-end semantic compatibility.

## Operating Rules

Default to inspection and authorized tests. Do not call production APIs, change published contracts, regenerate externally distributed clients, or post findings without authorization. Protect payloads and credentials and report actual evidence honestly.

## Initial Evaluation Cases

Exercise a changed null default, a new enum breaking a client, an error after commit, and matching schemas with incompatible units. Verify semantic rather than purely structural review.
