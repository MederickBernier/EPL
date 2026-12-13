---
name: modularity-analysis
description: Assess cohesion, coupling, responsibility ownership, module boundaries, and dependency enforcement. Use to investigate change propagation, cyclic dependencies, boundary leakage, or whether proposed module splits improve a concrete engineering problem.
---

# Modularity Analysis

## Objective and Boundaries

Assess whether module boundaries support coherent responsibilities and controlled change. Evaluate logical, build, and runtime boundaries separately; directory separation alone does not prove modularity.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the analysis question, intended module model, relevant architectural rules, baseline, and granularity. Inspect source, public interfaces, build configuration, composition, tests, and change history when available.

Record missing dynamic dependencies and external consumers. Ask about intended ownership when different interpretations materially change the boundary assessment.

## Method

1. Map current responsibilities and their owners. Distinguish conceptual modules from packages, build artifacts, plugins, processes, and deployment units.
2. Trace permitted and actual dependencies, labeling direction and evidence. Examine public surface area, internal-type leakage, shared mutable state, shared persistence, reflection, and configuration-based composition where relevant.
3. Evaluate cohesion using concrete use cases and invariants. Identify responsibilities that change for unrelated reasons or business rules split across competing owners. Avoid judging cohesion from names or file counts alone.
4. Evaluate coupling through change scenarios. Explain how a change crosses boundaries, whether consumers depend on stable contracts or implementation details, and what compatibility obligations the relationship creates.
5. Identify cycles and boundary violations and explain their operational or maintenance consequences. Distinguish deliberate trade-offs from accidental dependencies. Use history-based co-change evidence cautiously; correlation is not proof of a required dependency.
6. Assess enforcement through visibility, dependency declarations, API boundaries, composition rules, and architecture checks. Distinguish documented policy from executable enforcement and untested assumptions.
7. Compare retaining, merging, splitting, or tightening boundaries. State the problem each option solves, migration costs, new coordination needs, and how to verify the claimed improvement. Do not recommend services merely to obtain module boundaries.

## Deliverable

Provide a boundary and responsibility map, important dependency paths, cohesion and coupling findings, enforcement gaps, and prioritized options. Attach concrete change examples and evidence to recommendations. State coverage limits and unresolved ownership.

## Verification and Completion

Validate representative paths against code and build or runtime configuration. Test proposed boundaries conceptually with normal and cross-cutting changes. Use architectural checks when useful and authorized, without assuming a passing rule proves sound domain boundaries.

Complete when the scoped modularity question is answered and recommendations have a concrete rationale and validation path. Do not claim measured maintainability gains without evidence.

## Operating Rules

Default to inspection and recommendations. Do not move code, rewrite build modules, or change ownership rules without authorization. Respect host constraints, protect sensitive information, and distinguish observed dependencies from inferred or desired ones.

## Initial Evaluation Cases

Exercise a directory-only boundary, a justified shared contract, a dependency cycle, and an over-fragmented design. Verify that recommendations address concrete coupling and cohesion problems rather than maximizing module count.
