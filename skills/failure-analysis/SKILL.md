---
name: failure-analysis
description: Analyze the mechanism, propagation, containment, and consequences of an observed or specified technical failure. Use to trace how a fault changes system behavior, identify affected state and dependencies, and assess recovery without requiring a completed root-cause diagnosis.
---

# Failure Analysis

## Objective and Boundaries

Explain how a bounded failure manifests and spreads, which guarantees remain valid, and what recovery requires. Focus on failure behavior rather than forcing an ultimate originating cause or building an exhaustive prospective failure inventory.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish the observed event or explicit failure scenario, expected contracts, baseline, component boundaries, state ownership, operational evidence, and recovery expectations. Label hypothetical scenarios separately from observed incidents.

Ask about unresolved completion or recovery policy when it changes consequences. Continue tracing confirmed behavior and keep inaccessible dependencies explicit.

## Method

1. Describe the initiating fault or symptom and distinguish its detection time from occurrence time. Identify the affected operation and what is known about completed work.
2. Trace control flow, data changes, resources, and messages before, during, and after failure. Distinguish rejected work, committed work, partially completed work, and unknown completion.
3. Follow propagation across callers and dependencies. Examine exception translation, timeouts, retries, queue buildup, shared resources, and feedback loops where relevant.
4. Evaluate containment boundaries and surviving invariants. Check whether rollback, cleanup, isolation, or compensating actions actually cover the affected state rather than relying on their names.
5. Assess consequences for users, data integrity, availability, security, and physical behavior where supported. Identify conditions that expand or limit the affected area.
6. Evaluate detection and diagnostic evidence, including missing signals and misleading success. Separate inability to observe a failure from absence of the failure.
7. Assess restoration, reconciliation, replay, compensation, or forward recovery options. Account for duplicate side effects and irreversible changes; do not assume retry or rollback is safe.
8. Verify material paths using authorized isolated checks or source evidence, then recommend containment and recovery improvements with explicit limits.

## Deliverable

Provide the failure sequence, propagation and containment boundaries, state and resource outcomes, supported consequences, recovery options, verification evidence, and unknown completion or observation gaps.

## Verification and Completion

Check that conclusions account for state outside the failing component and for cleanup failures. Complete when the scoped failure behavior is explained or remaining uncertainty is localized. Do not claim recovery succeeded without observing relevant final state.

## Operating Rules

Default to analysis and safe inspection. Do not inject failures, replay live operations, restart production, or alter data without authorization. Protect diagnostic data and distinguish actual events from simulated or proposed cases.

## Initial Evaluation Cases

Exercise a timeout after commit, retry amplification, cleanup failure, and successful isolation of a failed component. Verify honest completion semantics and propagation boundaries.
