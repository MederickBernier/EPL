---
name: authorization-review
description: Review enforcement of operation, resource, tenant, and privilege boundaries. Use to investigate missing access checks, cross-user or cross-tenant access, privilege escalation, inconsistent policy, and unsafe authorization state transitions.
---

# Authorization Review

## Objective and Boundaries

Determine whether each scoped operation enforces the intended access policy at an authoritative boundary. Authentication, hidden UI controls, and unguessable identifiers do not establish permission.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish subjects, operations, resources, tenant boundaries, roles or attributes, policy sources, and identity context. Inspect entry points, service paths, data access, caches, background jobs, and relevant tests. Clarify unresolved policy rather than inventing entitlement rules.

## Method

1. Build a concise subject-operation-resource policy view, including administrative, delegated, service, and anonymous actors where relevant. Distinguish confirmed policy from inferred behavior.
2. Trace access decisions from identity context to resource use and side effects. Check that tenant and ownership values come from trusted sources rather than unchecked caller claims.
3. Examine direct-object access, collections, exports, bulk actions, nested resources, alternate APIs, and background processing. Verify consistent enforcement beyond a guarded user interface or primary endpoint.
4. Check default behavior for absent roles, unknown permissions, disabled identities, and evaluation failure. Evaluate privilege changes, cached decisions, delegation expiry, and revocation according to the intended consistency model.
5. Review check-to-use races and resource substitution where concurrent changes matter. Determine whether data filtering and mutation predicates enforce the same boundary as the earlier access decision.
6. For findings, establish a reachable path, required actor capability, violated policy, affected resource, and consequence. Consider existing central or database controls before confirming bypass.
7. Verify positive and negative cases with isolated test identities and resources. Confirm denial occurs before data exposure or unauthorized side effects.

## Deliverable

Provide scoped policy mapping, enforcement locations, findings with prerequisites and evidence, recommended controls, verification results, and unreviewed surfaces. Keep policy ambiguity distinct from implementation nonconformance.

## Verification and Completion

Check legitimate access alongside cross-user, cross-tenant, elevated, and denied cases where applicable. Complete when scoped policy paths are assessed and gaps disclosed. Passing a role check does not establish object-level authorization.

## Operating Rules

Do not access real third-party resources, change privileges, post findings, or modify production from review authorization alone. Use authorized synthetic identities, protect sensitive data, and never invent policy approval or test evidence.

## Initial Evaluation Cases

Exercise a missing object check, a protected alternate route, caller-controlled tenant scope, and ambiguous administrative policy. Verify authoritative enforcement and evidence-supported dispositions.
