---
name: data-integrity-verification
description: Verify stored data against structural constraints, relationships, and business invariants. Use to investigate duplicates, orphans, invalid states, derived-value discrepancies, and integrity after writes or migration with explicit sampling and consistency limits.
---

# Data Integrity Verification

## Objective and Boundaries

Determine whether an authorized dataset satisfies specified integrity rules. Distinguish enforced constraints, observed conformity, and unverifiable business assumptions; clean samples do not prove the entire dataset valid.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish dataset identity, baseline or snapshot, engine, scope, relevant structural and business rules, authorized access, and query cost constraints. Inspect schemas, authoritative definitions, write paths, and prior findings. Clarify unsupported rules before labeling rows invalid.

## Method

1. Translate each rule into observable checks with scope and expected outcomes: identity, uniqueness, referential consistency, valid values, temporal relationships, aggregates, or lifecycle invariants as applicable.
2. Establish a consistent observation boundary. Account for concurrent writes, replication lag, transaction isolation, and differences between snapshots before interpreting cross-query discrepancies.
3. Design bounded read-only checks with known engine semantics for nulls, collation, precision, and time. State whether checks are complete, sampled, or limited to a partition.
4. Validate checks against small known-valid and known-invalid synthetic cases where useful. Ensure joins or filters do not conceal missing records or multiply apparent violations.
5. Execute authorized checks and capture counts, scope, conditions, and minimal sanitized examples. Separate query failures and unavailable data from zero violations.
6. Investigate material discrepancies against source rules and concurrency context. Distinguish genuine violations, permissible historical exceptions, observation artifacts, and unresolved policy.
7. Assess consequence and likely enforcement gaps without claiming root cause beyond evidence. Recommend prevention, further investigation, or separately authorized repair with acceptance checks.
8. Report remaining scope and detection limits. Keep repair recommendations separate from actual data changes.

## Deliverable

Provide rule-to-check mapping, dataset and snapshot context, query scope, observed results, classified violations, sanitized examples, recommended next actions, and limitations.

## Verification and Completion

Review the checks' ability to find missing, duplicate, and invalid relationships and confirm results apply to the stated baseline. Complete when scoped rules have supported outcomes or explicit inconclusive checks. Do not infer future enforcement from current conformity.

## Operating Rules

Use authorized read scope and bounded query costs. Do not repair, delete, export sensitive records, disable constraints, or lock shared data beyond authorization. Protect evidence and never report failed or unrun checks as passing.

## Initial Evaluation Cases

Exercise an orphan hidden by an inner join, duplicate identity, concurrent snapshot mismatch, and valid historical exceptions. Verify correct detection and explicit scope.
