---
name: data-modeling
description: Design conceptual, logical, and physical data models from domain rules and access needs. Use to define identity, relationships, history, constraints, and persistence representations without confusing existing storage structure with intended business meaning.
---

# Data Modeling

## Objective and Boundaries

Produce a coherent representation of data with explicit semantics and ownership. Keep conceptual meaning, logical structure, and physical implementation distinct. Do not select a database technology or normalize mechanically without relevant constraints.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish business scenarios, vocabulary, invariants, data lifecycle, authoritative owners, access patterns, integration contracts, retention needs, and technology constraints. Inspect existing models and source data where authorized. Mark inferred rules and unresolved policy.

## Method

1. Define concepts, attributes, identity, and relationships using concrete business examples. Distinguish an entity, an occurrence, a snapshot, and a derived view where their lifecycles differ.
2. Establish cardinality, optionality, candidate keys, valid states, and cross-record invariants. Clarify ambiguity instead of deriving business rules solely from current rows or application names.
3. Define units, precision, currencies, encoding, temporal meaning, absent values, and provenance. Specify historical changes, deletion, correction, and identity reuse according to actual requirements.
4. Build a logical model with clear ownership and constraints. Explain normalization or deliberate duplication, including how consistency is maintained.
5. Derive a physical model only for the requested engine and scope. Map types, constraints, indexes, partitions, and generated values according to actual engine capabilities and workload evidence.
6. Trace creation, update, lookup, reporting, migration, and retirement scenarios. Examine concurrent changes and transaction needs where they affect invariants.
7. Evaluate compatibility and mapping to existing data or consumers. Identify lossy transformations, enforcement gaps, and policy decisions needed before implementation.
8. Define validation examples and representative queries. Check that every material rule has an enforcement owner or an explicitly documented limitation.

## Deliverable

Provide the requested model levels, glossary, identities and relationships, constraint rationale, lifecycle semantics, physical choices where applicable, examples, and unresolved assumptions. Use diagrams or tables where relationships benefit from them.

## Verification and Completion

Walk representative normal, boundary, historical, and invalid cases through the model. Complete when the scoped rules can be represented consistently and implementation gaps are explicit. Do not claim domain approval or measured performance without evidence.

## Operating Rules

Do not create databases, migrate data, impose retention policy, or publish schemas without authorization. Use sanitized examples, protect sensitive information, and distinguish proposed structures from observed ones.

## Initial Evaluation Cases

Exercise changing business identity, many-to-many history, ambiguous missing values, and intentionally duplicated data. Verify explicit lifecycle and consistency semantics.
