---
name: data-mapping-analysis
description: Analyze semantic mappings between source and target data representations. Use to assess cardinality, identity, transformations, missing fields, lossy conversions, provenance, and reconciliation needs in migrations or integrations.
---

# Data Mapping Analysis

## Objective and Boundaries

Determine how source meaning can be represented in the target and where it cannot. Preserve ambiguity and loss explicitly; matching field names or row counts does not establish semantic equivalence.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect source and target schemas, business definitions, code, sample profiles, identity rules, lifecycle behavior, and consumer contracts. Establish versions and direction of mapping. Use authorized sanitized examples and identify inaccessible semantics.

## Method

1. Identify domain concepts and authoritative owners on both sides. Separate implementation structure from business meaning and distinguish confirmed definitions from inferred ones.
2. Map entities, fields, relationships, and lifecycle states. Record one-to-one, one-to-many, many-to-one, unmatched, derived, and conditional cases rather than forcing every element into a direct correspondence.
3. Specify identity and matching rules, including absent keys, duplicates, composite identity, identity reuse, and generated target identifiers. Examine ambiguous matches without silently choosing the first record.
4. Define transformations for types, units, precision, time, encoding, enumerations, absent values, and defaults. Describe preconditions and whether the mapping is reversible, lossy, or undefined for some inputs.
5. Analyze merges, splits, filtered records, historical data, and cross-record dependencies. Identify target constraints the source does not guarantee and source distinctions the target cannot preserve.
6. Trace downstream business consequences of loss or ambiguity. Propose preservation, schema adjustment, explicit rejection, quarantine, or an authorized policy decision; do not fabricate missing values.
7. Define transformation examples and reconciliation rules, including provenance and accounting for accepted rejects. Verify round trips only where reversibility is actually required and possible.
8. Report mapping completeness by explicit scope and categories. Avoid unsupported global concordance percentages that hide semantic loss or unequal record importance.

## Deliverable

Provide a mapping table with source meaning, target meaning, cardinality, matching and transformation rules, defaults, loss, evidence, validation examples, and unresolved decisions. Highlight unmapped concepts and consequential assumptions.

## Verification and Completion

Check representative ordinary, boundary, duplicate, historical, and rejected cases. Complete when in-scope mappings and limitations are explicit enough for implementation or decision. Report proposed policy separately from approved transformation rules.

## Operating Rules

Default to analysis. Do not transform live datasets, overwrite source values, implement guessed defaults, or approve data loss without authorization. Protect sensitive samples and never invent profiling results or domain approval.

## Initial Evaluation Cases

Exercise a many-to-one merge losing meaning, absent source keys, precision loss, and a target-required value missing from source. Verify explicit ambiguity and accountable rejected records.
