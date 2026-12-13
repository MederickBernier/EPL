---
name: api-design
description: Design public or internal API contracts, including operations, data models, errors, authorization, compatibility, and versioning. Use for HTTP, RPC, in-process, or other request-response interfaces when defining or evolving observable behavior.
---

# API Design

## Objective and Boundaries

Define an implementable contract that callers and providers can interpret consistently. Select conventions appropriate to the protocol and ecosystem rather than assuming every API is HTTP or CRUD.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish consumers, operations, business outcomes, transport or calling convention, runtime constraints, trust boundaries, existing contracts, and compatibility obligations. Inspect consumer usage and provider behavior when evolving an interface.

Clarify ambiguous business outcomes, privilege rules, and compatibility decisions before encoding them as contract policy. Continue design of independent operations while answers are pending.

## Method

1. Define operations from use cases, identifying caller authority, preconditions, protected resources, state changes, and successful results. Keep transport choices distinct from domain behavior.
2. Specify request and response shapes with types, requiredness, null and absent semantics, ranges, units, encoding, identifiers, and collection ordering. Define unknown-field and enum evolution behavior where applicable.
3. Define errors by condition and caller action. Distinguish validation, authorization, missing resources, conflicts, transient failure, cancellation, and unknown completion when relevant. Prevent disclosure of sensitive details.
4. Specify side-effect and consistency semantics: transaction scope, retries, idempotency, duplicate requests, concurrent modification, timeout behavior, and whether cancellation can leave committed work.
5. Define limits and traversal behavior where needed: payload size, pagination, filtering, sorting, batching, rate constraints, and resource consumption. Avoid invented limits; mark provisional values.
6. Map the semantic contract to the chosen protocol and authoritative specifications. Check actual framework and protocol versions when relying on specific behavior. Prefer established conventions over custom mechanisms without a demonstrated need.
7. Evaluate compatibility for existing consumers, persisted payloads, generated clients, and mixed versions. Specify migration or versioning only where a contract change needs it; document deprecation and consumer transition assumptions.
8. Provide normal, invalid, unauthorized, conflict, and retry examples as relevant. Derive contract checks that distinguish correct provider behavior and valid caller assumptions.

## Deliverable

Provide operation contracts, schemas or signatures, errors, authorization rules, side-effect semantics, compatibility decisions, and representative examples. Use the repository's contract format when appropriate; keep behavioral rules explicit even when the schema cannot express them.

## Verification and Completion

Check consistency across schemas, examples, errors, and operation semantics. Validate machine-readable contracts with available tools when authorized. Walk through retry and failure cases that affect state. Report semantic review separately from schema validation and implementation tests.

Complete when the bounded API behavior is sufficiently explicit for independent caller and provider implementation. Identify unresolved policy and validation gaps instead of presenting an incomplete schema as a complete contract.

## Operating Rules

Do not publish endpoints, alter production interfaces, generate externally visible clients, or deploy from design authorization alone. Protect sensitive examples, respect user and host permissions, and distinguish proposed behavior from observed implementation.

## Initial Evaluation Cases

Exercise a read operation, a side-effecting operation retried after timeout, an enum evolution, and an unauthorized resource request. Verify that independent implementations can agree on outcomes and compatibility risks remain explicit.
