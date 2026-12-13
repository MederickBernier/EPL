---
name: database-migration-planning
description: Plan controlled database schema, engine, or data transitions with explicit compatibility, reconciliation, cutover, and recovery requirements. Use for staged migrations and legacy-to-modern persistence changes before executing data or schema modifications.
---

# Database Migration Planning

## Objective and Boundaries

Produce a reviewable migration sequence that preserves agreed data and service behavior. Separate planning from execution and distinguish rollback of code from recovery of changed data.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish source and target baselines, engine versions, schema, data scale and quality, consumers, availability needs, access constraints, backup capabilities, and decision authority. Inspect existing migration tools and representative mapping evidence.

Clarify ownership, acceptable downtime, permissible loss, and conflict policy where they alter the plan. Keep unagreed limits explicit rather than selecting business policy silently.

## Method

1. Inventory affected structures, queries, integrations, scheduled jobs, constraints, generated identifiers, and engine-specific behavior. Establish baseline reproducibility and detect source drift.
2. Identify schema and semantic differences, including types, nulls, precision, collation, keys, transaction behavior, and historical data. Record profiling needs and unresolved lossy mappings.
3. Select a transition strategy suited to requirements: bounded offline migration, expand-and-contract, staged slices, or authorized synchronization. Define source of truth and ownership at every stage.
4. Decompose preparation, schema changes, data transfer, consumer transition, cutover, and retirement into tasks with prerequisites and acceptance evidence. Address mixed versions and long-running operations.
5. Define restartability, checkpoints, idempotency, duplicate handling, rejects, concurrency, and reconciliation. Do not assume dual writes, change capture, or reverse synchronization provide consistency without an explicit mechanism.
6. Specify backups, restoration evidence, rollback or forward recovery, irreversible steps, and decision points. Account for writes after cutover and data created under the new model.
7. Plan rehearsal with representative sanitized data, performance observations, integrity checks, business validation, and operational monitoring. Identify who can authorize cutover and exceptions without inventing approval.
8. Define completion and retirement criteria, including retained evidence and unresolved limitations. Separate a successful transfer command from accepted migration results.

## Deliverable

Provide staged plan, mappings and assumptions, compatibility obligations, ownership transitions, verification and reconciliation, cutover criteria, recovery paths, blockers, and retirement conditions.

## Verification and Completion

Walk through interruption, replay, partial transfer, mixed versions, and post-cutover recovery. Complete when the scoped plan is executable in principle with explicit decisions and evidence needs. Do not claim readiness without the required rehearsal and recovery evidence.

## Operating Rules

Do not execute migrations, modify production, acquire real data, or test restoration on shared resources without authorization. Protect sensitive records and distinguish planned checks from performed rehearsals.

## Initial Evaluation Cases

Exercise missing source keys, interrupted transfer, incompatible mixed versions, and rollback after new writes. Verify explicit ownership, reconciliation, and honest reversibility.
