---
name: observability-design
description: Design logs, metrics, traces, health signals, and alerts around operational questions and failure mechanisms. Use to make workflows diagnosable and service behavior measurable while controlling sensitive data, cardinality, overhead, and alert noise.
---

# Observability Design

## Objective and Boundaries

Define evidence that operators need to detect, explain, and respond to relevant system behavior. Choose telemetry from concrete questions; do not equate collecting more data or installing a dashboard with operational insight.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish critical workflows, operators, service objectives where agreed, failure modes, existing telemetry, deployment boundaries, data sensitivity, and cost constraints. Inspect actual execution paths and monitoring capabilities. Keep unagreed targets explicit.

## Method

1. Identify questions that telemetry must answer: whether users succeed, which stage failed, what committed, which dependency degraded, and what intervention is needed as applicable.
2. Map workflow milestones, state transitions, dependency calls, queues, and resource boundaries. Distinguish request acceptance, processing, and final outcome in telemetry semantics.
3. Select logs, metrics, traces, events, and health probes according to the question. Define names, units, aggregation, dimensions, correlation, timing, and completion semantics rather than relying on tool defaults.
4. Design identity and context propagation with trust and privacy constraints. Avoid credentials, unnecessary personal data, uncontrolled payload logging, and unbounded metric labels; sanitize untrusted diagnostic content.
5. Define collection, sampling, buffering, retention, access, and failure behavior. State what sampled traces or dropped telemetry cannot establish and avoid making telemetry outages block core behavior without justification.
6. Define actionable alerts tied to user impact or justified leading signals, with thresholds, observation windows, owner roles, and runbook direction. Mark proposed targets and avoid alerts that have no response.
7. Evaluate instrumentation overhead, cardinality, storage, clock differences, and cross-component gaps. Consider degraded operation and unknown completion, not only the happy path.
8. Define verification through synthetic workflows and isolated failures where authorized. Check signal meaning, correlation, redaction, and alert routing separately from dashboard appearance.

## Deliverable

Provide operational questions, signal definitions, instrumentation boundaries, privacy and resource controls, alert and diagnostic design, validation plan, and unresolved ownership or target decisions.

## Verification and Completion

Walk normal, slow, rejected, partially completed, and unobservable workflows. Complete when the requested signals can support the stated operational decisions with limits explicit. Do not claim observed reliability or working alerts from design alone.

## Operating Rules

Do not install agents, export telemetry, change retention, trigger real alerts, or inject production faults without authorization. Protect diagnostic data and distinguish designed signals from implemented and verified ones.

## Initial Evaluation Cases

Exercise a success counter before commit, high-cardinality labels, sampled traces hiding failures, and an unactionable alert. Verify meaningful outcome semantics and bounded data collection.
