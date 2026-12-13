---
name: sql-review
description: Review SQL statements and database routines for semantic correctness, safe parameter use, transaction behavior, and maintainability. Use to investigate joins, aggregation, filtering, updates, and engine-specific behavior without assuming execution plans or data distributions.
---

# SQL Review

## Objective and Boundaries

Determine whether scoped SQL implements its intended data operation safely and correctly. Separate semantic defects from performance hypotheses and respect the actual database dialect and version.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect SQL, calling code, parameters, schema and constraints, expected results, transaction context, engine version, and relevant tests. Establish intended row cardinality and mutation scope. Clarify missing business semantics before judging results.

## Method

1. State the operation's expected inputs, selected or mutated rows, output shape, ordering, and side effects. Separate caller assumptions from guarantees enforced by schema or query.
2. Trace joins, correlation, filters, aggregation, windows, set operations, and duplicate handling. Examine row multiplication, outer-join filtering, empty groups, and null semantics where relevant.
3. Check types, implicit conversions, precision, overflow, collation, date boundaries, time zones, and ordering or pagination determinism according to the engine.
4. Review parameter binding and dynamic SQL. Distinguish values from identifiers and verify caller-controlled fragments use appropriate constraints rather than unsafe concatenation.
5. For mutations, inspect predicates, affected-row expectations, triggers, cascades, retries, and transaction boundaries. Check lost updates, concurrent changes, and rejection after partial work where applicable.
6. Examine readability and duplicated logic with concrete maintenance consequences. Flag potential expensive access paths only as hypotheses unless supported by plans and workload evidence.
7. Validate material findings with minimal synthetic datasets or authorized inspection. Include counterexamples that could invalidate the suspected defect and distinguish actual execution from reasoned examples.

## Deliverable

Provide findings with location, triggering data, expected versus actual semantics, supported consequence, and correction direction. Include dialect, baseline, verification results, and untested data or concurrency assumptions.

## Verification and Completion

Check representative duplicates, nulls, empty results, and boundary values relevant to the statement. Complete when scoped semantics have been assessed and gaps disclosed. Do not imply a reviewed query is fast or injection-safe without inspecting the relevant context.

## Operating Rules

Default to inspection and isolated fixtures. Do not execute writes, costly queries, routines, or plan commands with execution side effects on shared systems without authorization. Protect data and never fabricate outputs or plans.

## Initial Evaluation Cases

Exercise an outer join changed by a filter, duplicated aggregates, unsafe dynamic identifiers, and an update missing a concurrency condition. Verify concrete counterexample-driven findings.
