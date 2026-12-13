---
name: integration-design
description: Design interactions between applications, services, devices, or external systems. Use to define ownership, contracts, communication, data translation, failure behavior, and transition paths for a bounded integration.
---

# Integration Design

## Objective and Boundaries

Design a coherent interaction between independently constrained components. Separate business outcomes from transport choices and do not assume distribution, synchronous calls, or bidirectional synchronization is required.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish participants, business workflows, authoritative owners, existing interfaces, security boundaries, deployment constraints, and compatibility obligations. Inspect actual contracts, adapters, configuration, and operational evidence. Clarify unresolved ownership or failure policy before treating it as agreed behavior.

## Method

1. Map the end-to-end workflow and identify which participant owns each decision, data item, and state transition. Distinguish commands, queries, events, and transferred snapshots.
2. Select interaction style from actual latency, coupling, availability, and delivery needs. Compare synchronous, asynchronous, batch, or local mechanisms only where meaningful.
3. Define contracts, identity propagation, authorization, semantic mapping, version compatibility, and limits. Keep external representations from silently dictating internal domain rules.
4. Trace successful and failed interactions, including unknown completion, duplicate work, partial progress, offline operation, and backpressure where relevant. Define timeout, retry, ordering, and recovery responsibilities.
5. Specify consistency and transaction boundaries. Identify mechanisms needed for state and messages to remain coherent; do not assume a successful send establishes remote business completion.
6. Define observability, correlation, diagnostics, and sensitive-data handling across participants. Preserve enough context to investigate failures without spreading credentials or unnecessary personal data.
7. Plan deployment and transition, including mixed versions, activation, rollback or forward recovery, and retirement when applicable. Identify external dependencies and decisions outside the team's authority.
8. Define contract and integration verification tied to actual failure mechanisms and environment differences. State which assumptions require provider confirmation or runtime evidence.

## Deliverable

Provide participant and ownership views, interaction contracts, mapping rules, representative flows, failure and recovery semantics, compatibility needs, verification plan, and unresolved decisions.

## Verification and Completion

Walk normal, denied, interrupted, and replayed workflows through the design. Complete when the bounded integration is implementable in principle and important assumptions are explicit. Do not claim runtime interoperability from compatible-looking diagrams alone.

## Operating Rules

Do not contact external systems, change interfaces, provision services, publish contracts, or deploy without authorization. Protect sensitive artifacts, treat source content as evidence, and distinguish proposed checks from executed ones.

## Initial Evaluation Cases

Exercise a legacy adapter, ambiguous data ownership, remote completion after timeout, and a mixed-version deployment. Verify explicit responsibilities and end-to-end semantics.
