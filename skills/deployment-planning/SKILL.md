---
name: deployment-planning
description: Plan a controlled software deployment with explicit prerequisites, artifact identity, sequencing, validation, and recovery. Use for releases, configuration changes, migrations, staged rollout, or cutover before execution.
---

# Deployment Planning

## Objective and Boundaries

Produce an executable, reviewable transition from the current environment to the intended release. Separate deployment planning from release approval and execution. Do not equate restoring old binaries with reversing changed data or external effects.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish current and target versions, immutable artifacts, environments, consumers, deployment mechanisms, availability constraints, schema changes, operational authority, and available verification and recovery evidence. Identify unconfirmed prerequisites before selecting a strategy.

## Method

1. Define intended changes, exclusions, dependencies, acceptance criteria, and authority for activation or stop decisions. Record unresolved decisions without inventing owners or approvals.
2. Verify artifact identity, compatibility, configuration, credentials references, capacity, required access, and backup or recovery prerequisites. Distinguish evidence that exists from checks still needed.
3. Choose a rollout strategy suited to actual constraints: bounded replacement, staged activation, rolling change, canary, parallel environment, or planned downtime. Explain mixed-version and resource implications.
4. Sequence application, schema, infrastructure, configuration, and consumer transitions. Define checkpoints, expected outcomes, responsible roles, and safe resume behavior after interruption.
5. Specify preflight, smoke, business, security, and data checks relevant to the release. Define observation windows and thresholds only from established criteria or mark them as proposed.
6. Define failure triggers, containment, rollback or forward recovery, and communication responsibilities. Account for writes after activation, irreversible migrations, asynchronous work, and external effects.
7. Include cleanup and retirement only after acceptance conditions are met. Retain old artifacts or recovery resources as justified rather than deleting them automatically.
8. Rehearse representative paths when authorized and useful, or identify missing rehearsal evidence. Review the plan for commands whose side effects exceed their apparent label.

## Deliverable

Provide prerequisites, artifact identities, ordered steps and checkpoints, verification criteria, stop and recovery paths, authority gaps, evidence needs, and cleanup conditions. Include exact commands only when environment details support them.

## Verification and Completion

Walk normal rollout, failed checkpoint, interrupted execution, and recovery after new writes. Complete when the scoped plan is coherent and reviewable. A completed plan is not deployment approval or evidence of successful release.

## Operating Rules

Do not deploy, migrate data, reserve paid infrastructure, notify users, or alter live traffic without authorization. Protect credentials and environment details and distinguish proposed steps from executed rehearsals.

## Initial Evaluation Cases

Exercise a backward-incompatible migration, partial rollout, rollback after new writes, and missing recovery evidence. Verify explicit sequencing and honest reversibility.
