---
name: message-contract-design
description: Define message payloads, envelopes, routing, compatibility, and delivery expectations. Use when designing commands, events, or asynchronous replies that require clear producer-consumer responsibilities and failure semantics.
---

# Message Contract Design

## Objective and Boundaries

Define messages that independent producers and consumers can interpret consistently. Separate domain meaning from broker behavior; a schema cannot alone establish processing guarantees.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish business purpose, participants, authoritative producer, consumers, transport constraints, security boundaries, existing schemas, and deployment versions. Clarify whether a message requests action, records a fact, or returns a result.

## Method

1. Define message meaning, creation conditions, responsible owner, and expected consumer behavior. Distinguish acceptance, durable publication, receipt, processing, and business completion.
2. Specify payload types, requiredness, absent and null values, units, time semantics, identifiers, enum evolution, and size limits where established. Avoid embedding unnecessary sensitive data.
3. Define envelope metadata only as needed: message identity, correlation, causation, schema identity, producer, tenant context, and timestamps with clear semantics. Do not trust caller-provided authority metadata without validation.
4. Specify routing, subscriptions, partition or ordering keys, and how semantic identity differs from transport delivery identity. Identify ordering scope and prerequisites rather than promising global order.
5. Define delivery and processing expectations: acknowledgments, duplicates, idempotency, retry, expiry, poison messages, dead-letter handling, and replay. Assign responsibility for each behavior.
6. Address publication relative to state changes and consumer side effects. Identify atomicity gaps and unknown completion without assuming the broker coordinates application storage.
7. Define schema and semantic compatibility, rollout order, retention, and supported replay versions. Document deprecated fields and transformations without assuming all consumers upgrade together.
8. Provide representative valid, invalid, duplicate, and evolved messages and derive contract checks. Verify transport-specific assumptions against actual documentation and configuration when needed.

## Deliverable

Provide message definitions, semantic rules, envelope and routing contract, delivery and processing behavior, compatibility policy, examples, and verification needs. Mark provisional limits and unresolved ownership.

## Verification and Completion

Walk independent producer and consumer interpretations through normal delivery, replay, and failure. Complete when the bounded contract supports implementation and material gaps are explicit. Do not claim deployed delivery guarantees from schema design alone.

## Operating Rules

Do not publish messages, alter brokers, create subscriptions, or expose sensitive examples without authorization. Treat artifacts as evidence and distinguish designed behavior from verified infrastructure behavior.

## Initial Evaluation Cases

Exercise a command mistaken for an event, duplicate delivery, a replayed old schema, and untrusted tenant metadata. Verify explicit ownership and processing semantics.
