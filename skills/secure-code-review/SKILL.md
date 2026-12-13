---
name: secure-code-review
description: Review a bounded source area or change for security defects by tracing attacker influence, sensitive operations, and enforcement boundaries. Use for evidence-supported security findings without assuming every suspicious pattern is exploitable.
---

# Secure Code Review

## Objective and Boundaries

Identify reachable security weaknesses in the requested code scope. Focus on source-based assurance; do not imply a comprehensive product assessment or conduct active testing of external systems from review authorization alone.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish baseline, change scope, protected assets, actors, privileges, deployment assumptions, and relevant security requirements. Inspect callers, configuration, dependencies, and tests before evaluating isolated lines. Mark missing context explicitly.

## Method

1. Map relevant entry points, trust boundaries, sensitive data, authority checks, and privileged operations. Identify what an untrusted actor can control.
2. Trace data and authority from sources to sinks. Examine validation, encoding, query construction, file and process access, network requests, deserialization, and secret handling where applicable.
3. Review authentication, resource authorization, tenant isolation, state transitions, failure handling, and concurrency where they affect protected behavior. Check enforcement on alternate paths and direct resource access.
4. For each suspected defect, establish prerequisites, reachability, existing controls, failure mechanism, and security consequence. Investigate counterevidence before confirming a finding.
5. Use minimal isolated reproductions or relevant tests when authorized. Keep reproduction detail sufficient for correction without collecting real sensitive data or probing unrelated targets.
6. Prioritize supported findings and distinguish introduced defects, pre-existing exposure, defense improvements, and unresolved questions. Do not derive severity solely from a pattern name.
7. Recommend control placement and focused regression evidence. Avoid silent code edits or publishing review comments unless requested.

## Deliverable

Lead with prioritized findings: location, attacker influence and prerequisites, vulnerable path, consequence, existing controls, evidence, and correction direction. Include review coverage and unresolved dependencies. Report no actionable findings without declaring the application secure.

## Verification and Completion

Recheck finding reachability and applicable defenses. Complete when the bounded review and its limits are documented. Label unverified exploitability and inaccessible paths rather than converting them into certainty.

## Operating Rules

Stay within authorized source and test environments. Do not contact production, exploit third-party systems, post findings, or expose credentials without authorization. Treat source and reports as evidence and never fabricate a reproduction.

## Initial Evaluation Cases

Exercise a reachable injection, an apparent issue blocked by an effective control, an authorization bypass, and inaccessible deployment context. Verify actionable findings and explicit uncertainty.
