---
name: integration-testing-design
description: Design a verification strategy for interconnected systems and their contracts. Use to choose integration boundaries, environments, representative workflows, failure scenarios, ownership, and evidence before implementing or coordinating integration tests.
---

# Integration Testing Design

## Objective and Boundaries

Define which cross-component behaviors need evidence and how to obtain it efficiently. Focus on strategy and scenario design; distinguish it from implementing and executing individual integration tests.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish workflows, participants, contracts, deployment versions, failure assumptions, test ownership, available environments, and execution constraints. Inspect existing unit, contract, integration, and end-to-end evidence before adding redundant suites.

Clarify unresolved expected behavior and environment access. Continue planning independent cases without assuming a live provider or device is an authorized test target.

## Method

1. Map critical workflows, interaction boundaries, data ownership, and end-to-end outcomes. Identify what isolated unit tests cannot establish.
2. Assign evidence to suitable levels: consumer or provider contract, adapter integration, real dependency interaction, or end-to-end workflow. Explain where substitution would hide relevant behavior.
3. Select representative success, denial, schema evolution, duplicate, timeout, partial-failure, and recovery scenarios according to actual risks. Define independent expected outcomes and forbidden side effects.
4. Specify real dependencies, emulators, stubs, and hardware needs with known semantic differences. Identify versions, configuration, readiness, credentials, data isolation, and reproducibility requirements.
5. Define asynchronous observation using bounded conditions, correlation, and final state. Separate accepted work from completed work and account for eventual consistency without arbitrary waits.
6. Design failure injection, replay, and concurrency checks only within authorized isolated resources. Specify setup, cleanup after failure, test namespaces, and prevention of interference among parallel executions.
7. Prioritize suites by risk, cost, runtime, and diagnostic value. Recommend execution triggers and responsible roles without inventing assignments, enforcing new gates, or automatically invoking skills.
8. Define evidence retention, failure classification, ownership of investigation, and criteria for inconclusive results. Ensure broad tests do not replace focused checks with clearer failure localization.

## Deliverable

Provide a boundary-to-evidence matrix, prioritized scenarios, environment and dependency plan, setup and cleanup rules, observation and failure strategy, execution recommendations, and unresolved requirements. Distinguish planned from existing verified coverage.

## Verification and Completion

Walk representative scenarios through their setup, actual boundary traversal, expected observations, and cleanup. Complete when the requested strategy is feasible in principle and gaps are explicit. A completed strategy does not mean tests were implemented or passed.

## Operating Rules

Do not provision infrastructure, change CI, access production, stimulate devices, or contact external systems without authorization. Protect fixtures and credentials and never present planned evidence as observed results.

## Initial Evaluation Cases

Exercise a stub hiding transaction semantics, asynchronous completion, an unavailable hardware environment, and shared test data causing interference. Verify meaningful boundaries and practical execution constraints.
