---
name: security-regression-testing
description: Develop focused tests that prevent reintroduction of a verified security defect or violation of a defined security invariant. Use to reproduce a vulnerable path, verify the control and legitimate behavior, and retain safe, meaningful regression evidence.
---

# Security Regression Testing

## Objective and Boundaries

Protect a specific security property with tests that fail when the relevant weakness returns. Avoid equating generic malicious strings or broad test counts with demonstrated exploit prevention.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish the verified defect or security requirement, affected baseline, attacker influence, preconditions, intended fix, legitimate use, and authorized test environment. Inspect relevant code, contracts, and existing tests. Retain uncertainty if the reported defect is not yet established.

## Method

1. State the security invariant, attack path, failure mechanism, and observable forbidden outcome. Define an independent expected result from the actual contract.
2. Choose the lowest practical boundary that exercises the responsible control. Include integration or end-to-end checks when parsing, framework configuration, identity propagation, or persistence is essential to the defect.
3. Build minimal synthetic actors, resources, secrets, and inputs. Establish isolation, bounded execution, and cleanup; do not use live victims, stolen credentials, or uncontrolled external callbacks.
4. Demonstrate relevant failure on the vulnerable baseline when feasible and safe. Confirm the failure arises from the defect rather than missing fixtures or unrelated setup errors.
5. Assert prevention at the meaningful boundary: no unauthorized disclosure, mutation, execution, or resource use as applicable. An error status alone may not establish absence of a side effect.
6. Verify legitimate behavior still works and include material bypass variants justified by the mechanism, such as alternate entry points or encoding. Avoid speculative payload collections without a tested property.
7. Run the focused tests and relevant existing checks against the corrected implementation. Confirm discovery and, where useful, that safely removing the control makes the test fail. Restore all temporary changes.
8. Report residual gaps, environment differences, and untested variants. Preserve a safe reproducer without embedding sensitive material.

## Deliverable

Provide tests, protected property, original failure mechanism, baseline and corrected results where available, side-effect assertions, cleanup status, and remaining limits.

## Verification and Completion

Check that tests traverse the vulnerable path and would detect its return. Complete when requested regression checks are implemented and results disclosed. If execution or baseline reproduction is blocked, identify the missing evidence rather than claiming prevention is proven.

## Operating Rules

Test only authorized isolated targets and bounded inputs. Do not attack production, expose secrets, execute untrusted exploit code, or weaken controls to obtain passing tests. Preserve unrelated work and distinguish actual evidence from planned checks.

## Initial Evaluation Cases

Exercise cross-user access, an error returned after a forbidden side effect, an encoding bypass, and a test that never reaches the control. Verify mechanism coverage and legitimate-use preservation.
