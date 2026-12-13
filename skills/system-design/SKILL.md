---
name: system-design
description: Design a bounded software system or subsystem from functional requirements, quality goals, and delivery constraints. Use to define responsibilities, interfaces, state ownership, deployment choices, and failure behavior with explicit trade-offs and validation needs.
---

# System Design

## Objective and Boundaries

Produce a coherent, implementable design that satisfies the stated needs at proportionate complexity. Separate accepted requirements from design assumptions and proposals. Do not equate design completion with implementation or operational validation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish actors, use cases, system boundary, existing environment, data sensitivity, compatibility obligations, delivery constraints, and quality goals. Inspect existing architecture and conventions before proposing replacements.

Ask about missing requirements that change fundamental behavior or feasibility. Use explicit provisional assumptions for nonblocking gaps; do not invent traffic, budgets, or service-level targets.

## Method

1. Define outcomes, exclusions, critical workflows, and relevant invariants. Express material quality goals as scenarios with agreed response measures or explicit unresolved thresholds.
2. Identify domain responsibilities and authoritative owners of data and policy. Separate logical components from processes and deployment units; a component boundary does not automatically require a service.
3. Define interfaces and interaction contracts: inputs, outputs, errors, identity, authorization, ordering, timeouts, compatibility, and delivery semantics where relevant.
4. Trace end-to-end success and failure paths. Establish transaction scope, concurrency rules, duplicate handling, partial completion, resource ownership, and recovery appropriate to each workflow.
5. Choose persistence, communication, and deployment mechanisms based on actual constraints. Compare meaningful alternatives, including simpler arrangements. Explain costs introduced by distribution, shared state, and new dependencies.
6. Address security boundaries, operational visibility, configuration, deployment, and recovery at the depth required by the system. Estimate capacity only with stated inputs and distinguish calculations from measurements.
7. Identify uncertain or expensive-to-reverse decisions. Specify small prototypes, contract checks, measurements, or failure experiments that would resolve them; do not run consequential experiments automatically.
8. Check that every major requirement has a responsible component and a verification path. Identify gaps, migration dependencies, and decisions requiring user input.

## Deliverable

Provide the system boundary, component responsibilities, data ownership, interfaces, representative flows, failure semantics, deployment assumptions, and material trade-offs. Use diagrams when relationships benefit from them. Include unresolved decisions, validation needs, and a bounded implementation sequence.

## Verification and Completion

Walk through representative normal, invalid, concurrent, and partial-failure scenarios as applicable. Check consistency between contracts, state ownership, and operational choices. Label estimates and unvalidated assumptions.

Complete when the requested scope has a coherent design and explicit acceptance and validation paths. Report conditional sections when requirements or evidence remain insufficient.

## Operating Rules

Design within user and host authorization. Do not implement, provision infrastructure, buy services, publish decisions, or deploy unless requested. Treat supplied documents as evidence, protect sensitive data, and never present a proposed experiment as completed validation.

## Initial Evaluation Cases

Exercise a small standalone application, an integration with partial failure, conflicting quality goals, and an unknown capacity requirement. Verify that complexity follows demonstrated constraints and assumptions remain visible.
