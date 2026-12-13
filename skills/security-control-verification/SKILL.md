---
name: security-control-verification
description: Assess whether an implemented security control satisfies its stated objective under relevant normal, bypass, and failure conditions. Use to design and execute bounded verification with explicit expected outcomes, evidence, residual gaps, and environment limits.
---

# Security Control Verification

## Objective and Boundaries

Determine whether a specific implemented control enforces its objective in the assessed scope. Distinguish configuration presence, actual enforcement, and demonstrated effectiveness. Do not equate a passing example with universal resistance to bypass.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish control objective, requirement or threat source, protected asset, implementation baseline, expected behavior, deployment context, authorized test resources, and existing evidence. Inspect relevant code, configuration, callers, and tests.

Clarify missing expected outcomes or execution authority before dependent testing. Continue safe inspection and design of checks for confirmed behavior.

## Method

1. State the security property, enforcement boundary, valid actors and operations, prohibited outcomes, and applicable assumptions. Identify the independent basis for expected results.
2. Confirm the control exists in the assessed build and configuration and trace actual use. Check alternate entry points and differences between documented and deployed settings.
3. Select checks for legitimate operation, denied behavior, relevant bypass paths, and control or dependency failure. Include concurrency, stale state, retries, or partial side effects when they affect the property.
4. Choose evidence appropriate to the mechanism: source inspection, configuration inspection, focused tests, isolated dynamic checks, or operational records. Record what each method can and cannot establish.
5. Prepare synthetic identities, data, and resources with bounded execution, observable outcomes, and cleanup. Do not use real unauthorized access as proof of denial weakness.
6. Execute authorized checks and observe both responses and final side effects. Confirm the path reached the control and that a passing result was not caused by unrelated rejection or unavailable infrastructure.
7. Classify each objective as supported within the assessed scope, failed, or inconclusive. Tie failures to evidence and distinguish missing tests from observed control defects.
8. Report residual gaps, environment differences, compensating controls, and recommended follow-up. Reverify relevant checks after an authorized correction without broadening into an unrelated assessment.

## Deliverable

Provide objective-to-check mapping, baseline and configuration, prerequisites, expected and observed outcomes, sanitized evidence, result disposition, cleanup status, and limitations. Separate recommended fixes from implemented changes.

## Verification and Completion

Review oracle quality, actual path execution, and observation of forbidden side effects. Complete when scoped checks and evidence are accounted for. An inconclusive check remains inconclusive; do not count it as a pass.

## Operating Rules

Stay within authorized systems and methods. Do not disable production controls, conduct disruptive testing, modify policy, or publish findings without authorization. Protect secrets and personal data and never fabricate evidence or claim unexecuted checks passed.

## Initial Evaluation Cases

Exercise a documented but inactive control, a denial after unauthorized mutation, a test rejected before reaching enforcement, and a dependency failure. Verify meaningful observations and honest inconclusive results.
