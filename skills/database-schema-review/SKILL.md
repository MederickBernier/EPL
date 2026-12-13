---
name: database-schema-review
description: Review database schemas for structural correctness, relationships, constraints, and compatibility. Use to assess keys, nullability, referential integrity, types, indexes, and ownership against actual business rules and database behavior.
---

# Database Schema Review

## Objective and Boundaries

Assess whether the schema represents and enforces the intended data rules. Distinguish declared structure, actual stored data, and application assumptions. Do not assume missing constraints imply clean data or recommend normalization without considering real access and consistency needs.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect schema definitions, migrations, database engine and version, application mappings, queries, documented rules, and authorized data profiles. Establish the baseline and scope. Clarify unresolved cardinality or ownership rules before treating them as schema requirements.

## Method

1. Map tables or equivalent structures to domain concepts, authoritative owners, and consumers. Preserve distinctions between logical relationships and physically enforced constraints.
2. Examine identity, candidate keys, uniqueness, nullability, defaults, types, ranges, units, precision, collation, and time semantics against supported rules and engine behavior.
3. Review relationships, cardinality, foreign keys, deletion and update actions, and lifecycle transitions. Identify possible orphans, ambiguous links, and cascade effects without assuming observed correlations establish referential guarantees.
4. Assess duplication, normalization, intentional denormalization, derived values, and historical records. Explain concrete consistency or maintenance consequences rather than labeling every repeated field a defect.
5. Evaluate indexes in relation to constraints and observed access paths. Separate correctness findings from performance hypotheses requiring workload evidence.
6. Compare schema assumptions with authorized profiling and application behavior. Identify existing invalid data and migration prerequisites before proposing new enforcement.
7. Prioritize findings by supported consequence and provide bounded correction options, compatibility needs, and validation. Check actual engine limitations before recommending syntax or semantics.

## Deliverable

Provide baseline, relationship and constraint findings, evidence, affected rules and consumers, prioritized recommendations, and unverified data assumptions. Separate observed violations from structural exposure.

## Verification and Completion

Check material findings against definitions, callers, and available data evidence. Complete when the bounded schema questions are answered or precise information gaps remain. A reviewed schema does not establish that all stored data is valid.

## Operating Rules

Default to inspection. Do not alter schemas, scan sensitive data, run expensive profiling, or apply migrations beyond authorization. Protect data and credentials, preserve user work, and never invent query results.

## Initial Evaluation Cases

Exercise missing identity constraints, intentional denormalization, nullable uniqueness with engine-specific semantics, and cascade deletion. Verify rule-based conclusions and honest data coverage.
