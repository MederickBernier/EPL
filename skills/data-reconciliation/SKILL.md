---
name: data-reconciliation
description: Compare datasets across migrations, replicas, imports, or integrations using explicit identity and transformation rules. Use to classify missing, extra, duplicate, or differing records and assess semantic agreement beyond row counts.
---

# Data Reconciliation

## Objective and Boundaries

Determine whether two datasets agree under a defined relationship and observation boundary. Distinguish expected transformations and lag from unexplained differences. Reconciliation identifies discrepancies; it does not authorize automatic correction.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish datasets, source and target roles, versions or snapshots, identity and mapping rules, accepted transformations, tolerances, exclusions, synchronization behavior, and authorized access. Clarify ambiguous matching or permissible loss before declaring agreement.

## Method

1. Define comparison scope and a consistent point or window, including snapshot identifiers, watermarks, or authorized quiescence where applicable. Account for concurrent writes and replication lag.
2. Validate record identity and relationship cardinality. Detect duplicates and ambiguous matches before pairing records; do not collapse them through maps keyed by nonunique values.
3. Apply only supported normalization and transformations. Preserve semantic distinctions in nulls, units, precision, time, ordering, and historical state; do not normalize away evidence of a defect.
4. Compare counts, identities, field values, relationships, and business aggregates as appropriate. Use counts and hashes as screening tools with explicit limits, not automatic proof of equivalence or root cause.
5. Classify missing, extra, duplicate, mismatched, rejected, pending, and intentionally transformed records. Account for all in-scope records and preserve evidence behind accepted differences.
6. Investigate representative and consequential discrepancies against mapping, transfer logs, source rules, and observation timing. Keep unresolved differences distinct from approved exceptions.
7. Assess completeness and materiality using established acceptance criteria. Do not invent tolerances or declare small percentages harmless without understanding affected meaning.
8. Recommend bounded reprocessing, investigation, or repair with separate authorization. Define follow-up reconciliation after changes and prevent duplicate side effects.

## Deliverable

Provide observation boundary, identity and comparison rules, accounting summary, classified discrepancies, sanitized examples, accepted-difference rationale, recommended next steps, and coverage limits.

## Verification and Completion

Check matching uniqueness, transformation validity, and whether sampling or aggregation hides material differences. Complete when scoped agreement and discrepancies are accounted for. Report acceptance only against confirmed criteria and actual evidence.

## Operating Rules

Default to read-only comparison. Do not overwrite either dataset, replay live operations, export sensitive values, or declare exceptions approved without authorization. Bound query costs and report actual results separately from planned checks.

## Initial Evaluation Cases

Exercise equal counts with different identities, duplicate matching keys, replication lag, and a lossy transformation. Verify semantic comparison and complete discrepancy accounting.
