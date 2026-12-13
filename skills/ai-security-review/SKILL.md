---
name: ai-security-review
description: Review AI-assisted software changes for introduced or overlooked security weaknesses. Use to assess generated security controls, unsafe shortcuts, dependency and configuration changes, and unsupported security claims through actual attack paths and enforcement evidence.
---

# AI Security Review

## Objective and Boundaries

Assess security consequences of AI-assisted engineering artifacts. Review the produced code and configuration rather than the general security of AI models; model-specific threats apply only when the product itself processes AI or untrusted model output.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish baseline, final diff, intended behavior, protected assets, actors, deployment context, actual dependencies, and available control evidence. Inspect callers, configuration, tests, and generated claims. Clarify missing security policy instead of inventing it.

## Method

1. Map changed entry points, trust boundaries, privileged operations, sensitive data, and externally influenced values. Identify controls removed, weakened, bypassed, or assumed by the generated change.
2. Trace relevant data and authority paths to sensitive operations. Examine authorization, input and output handling, process and file access, network destinations, deserialization, credentials, and cryptographic APIs where applicable.
3. Check generated shortcuts such as permissive defaults, disabled verification, hard-coded secrets, swallowed security failures, test-only bypasses, and overly broad permissions. Confirm actual reachability before reporting a defect.
4. Verify framework APIs, dependency identity and versions, configuration semantics, and security recommendations against authoritative evidence when needed. A security-themed function name or comment is not evidence of enforcement.
5. Review whether tests assert the security property and absence of prohibited side effects, or merely accept an error response or mock the control. Check legitimate behavior alongside denial paths.
6. If AI output enters the product's execution or authority path, evaluate that concrete trust boundary, including tool authority, untrusted instructions, data disclosure, and validation. Do not add generic AI-threat findings to unrelated software.
7. Validate material findings with safe isolated checks where authorized. Distinguish confirmed weaknesses, uncertain exposure, and defense improvements; do not inherit severity from generated prose.
8. Recommend mechanism-specific controls and focused verification with remaining gaps explicit.

## Deliverable

Provide prioritized findings with location, actor influence, prerequisites, affected control, failure mechanism, supported impact, and evidence. Include unsupported security claims, actual verification, and review limits.

## Verification and Completion

Check existing defenses and alternate explanations before confirming a finding. Complete when scoped security implications are assessed. Do not claim comprehensive security, successful exploitation, or control effectiveness without relevant evidence.

## Operating Rules

Default to inspection and authorized isolated tests. Do not use real credentials, attack live systems, execute untrusted generated scripts, publish findings, or change controls without authorization. Protect sensitive artifacts and report checks honestly.

## Initial Evaluation Cases

Exercise disabled certificate validation, missing object authorization, an ineffective generated security test, and a product executing model output. Verify concrete trust-boundary reasoning and scoped claims.
