---
name: event-driven-design
description: Design event-based workflows with explicit event ownership, state transitions, consistency, and recovery. Use to evaluate choreography, orchestration, projections, and event publication without assuming event sourcing or a message broker is required.
---

# Event Driven Design

## Objective and Boundaries

Design reliable reactions to meaningful occurrences with clear responsibilities. Keep events, commands, notifications, and persistence strategies distinct. Avoid distributing a synchronous workflow without accounting for its new failure and consistency boundaries.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish business workflows, state owners, invariants, current architecture, integration constraints, latency needs, event consumers, and operational capacity. Inspect existing contracts and failure behavior. Clarify policy governing partial completion and eventual consistency.

## Method

1. Identify domain occurrences and their authoritative producers. State when a fact becomes true and distinguish internal events from integration contracts and requests for action.
2. Map consumers, resulting decisions, side effects, and causal chains. Make ownership explicit and identify cycles, feedback loops, and hidden coupling through shared event semantics.
3. Choose local or distributed delivery and choreography or explicit coordination based on workflow visibility, control, and recovery needs. Include simpler direct interaction where adequate.
4. Define publication relative to durable state, delivery assumptions, ordering scope, duplicate handling, retry, and replay. Identify atomicity gaps and the responsible recovery mechanism.
5. Define projections and eventual consistency where relevant, including lag visibility, stale reads, rebuilds, schema evolution, and source authority. Do not assume every event is a durable historical source.
6. Model partial progress, compensations, poison events, and unavailable consumers. Explain irreversible actions and failure of compensation; do not imply eventual success without enforceable preconditions.
7. Design observability across event chains, including correlation, processing status, backlog, and intervention needs without exposing sensitive payloads.
8. Define representative contract, workflow, replay, and failure checks and a transition plan for existing producers and consumers.

## Deliverable

Provide event ownership, interaction and state views, consistency and delivery semantics, coordination rationale, recovery obligations, observability, compatibility needs, and verification plan.

## Verification and Completion

Trace success, duplicate, delayed, reordered, and interrupted scenarios where applicable. Complete when the bounded workflows have coherent ownership and recovery. Do not claim the design guarantees timely convergence or exactly-once effects without scoped mechanisms and evidence.

## Operating Rules

Do not deploy consumers, replay live events, change broker configuration, or adopt new persistence infrastructure without authorization. Protect sensitive event data and distinguish proposed flows from observed operation.

## Initial Evaluation Cases

Exercise cyclic reactions, a failed publication after commit, projection rebuild, and failed compensation. Verify explicit causal ownership and honest consistency limits.
