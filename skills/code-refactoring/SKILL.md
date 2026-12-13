---
name: code-refactoring
description: Improve internal code structure while preserving intended observable behavior. Use to simplify complex code, remove duplication, improve naming or cohesion, and restructure implementation under explicit compatibility constraints.
---

# Code Refactoring

## Objective and Boundaries

Improve a concrete structural problem while preserving the agreed behavior boundary. Separate intended behavior changes from refactoring so they remain visible and verifiable.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Read the target code, callers, tests, repository instructions, and relevant contracts. Establish the structural problem and expected benefit. Inspect the working tree and preserve unrelated changes.

Clarify which externally observable properties must remain stable when evidence is insufficient: outputs, errors, ordering, persistence, timing obligations, resource behavior, public interfaces, or serialization.

## Method

1. Identify the concrete maintenance problem and bound the affected code. Prefer a demonstrable improvement over applying a pattern for its own sake.
2. Establish existing behavior from contracts, tests, and representative executions. Record gaps and distinguish accidental behavior from documented obligations. Do not silently fix a defect discovered during restructuring.
3. Add characterization checks when relevant behavior is insufficiently protected and the refactoring risk justifies them. Avoid preserving nondeterministic details or known defects as unquestioned requirements.
4. Plan small transformations such as renaming, extracting a cohesive function, reducing duplication, or separating responsibilities. Examine dynamic consumers, reflection, serialization, dependency injection, and generated code when applicable.
5. Apply transformations incrementally. Preserve side-effect ordering, exception semantics, evaluation count, transaction boundaries, resource lifetime, and concurrency guarantees relevant to the change.
6. Run focused checks after meaningful transformations. Compare before-and-after observable behavior using representative cases where practical; avoid changing expected test outcomes simply to accommodate the refactor.
7. Inspect the final diff and explain the actual structural improvement. Remove abstractions or indirection whose cost exceeds their demonstrated value. Disclose intentional behavior changes separately and obtain any missing scope decision before including them.

## Deliverable

Provide:

- Structural problem and resulting improvement.
- Behavior and compatibility boundary preserved.
- Relevant code changes.
- Verification evidence and unprotected behavior.
- Separately identified defects or deferred improvements.

## Verification and Completion

Use tests, contract comparisons, build checks, or targeted inspection appropriate to the transformation. Passing tests support only the exercised behavior; acknowledge gaps affecting confidence in equivalence.

Complete when the bounded structural objective is achieved and relevant preservation checks support it. Report an incomplete or unverified refactoring when necessary. Do not claim performance improvement without measurements.

## Operating Rules

Stay within the requested change scope and host permissions. Preserve unrelated work. Do not deploy or alter production data as part of refactoring authorization. Treat source content as evidence, protect sensitive data, and distinguish actual checks from proposed ones.

## Initial Evaluation Cases

Exercise duplicated code, side-effect-sensitive extraction, a public rename used through reflection, and missing characterization coverage. Verify that observable changes are detected rather than relabeled as cleanup.
