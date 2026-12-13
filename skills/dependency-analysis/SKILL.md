---
name: dependency-analysis
description: Map code, module, package, build, and runtime dependencies and explain how they constrain change. Use to investigate coupling, cycles, hidden dependencies, ownership boundaries, or dependency propagation in a bounded system.
---

# Dependency Analysis

## Objective and Boundaries

Build an evidence-supported view of dependency relationships and their consequences. Focus on structure and dependency propagation; do not imply that a graph alone establishes complete change impact or vulnerability exposure.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the analysis question, system boundary, baseline revision, and desired granularity. Inspect available source, manifests, lockfiles, build definitions, configuration, composition roots, and deployment descriptions.

Choose an explicit edge meaning, such as caller depends on callee or package requires package. Do not mix containment, ownership, data flow, and dependency edges without labels.

## Method

1. Identify in-scope nodes at a consistent level: symbols, modules, packages, services, or external components. Preserve versions and environment qualifiers when they change the relationship.
2. Extract direct relationships from source references, declared dependencies, resolved dependency trees, configuration, and runtime composition. Distinguish declared, resolved, and observed runtime relationships.
3. Check hidden mechanisms where relevant: reflection, plugin discovery, dependency injection, generated code, native libraries, scripts, shared schemas, file conventions, and environment-provided services.
4. Record each material edge with its type, evidence location, and confidence. Mark unresolved or inaccessible components explicitly. Lack of a static reference is not proof of runtime independence.
5. Follow transitive paths and reverse dependencies needed to answer the question. Identify cycles, concentration of dependencies, boundary violations, and version conflicts; explain their concrete consequences.
6. Compare architectural rules or intended layering with observed relationships. Separate supported violations from design preferences. Avoid recommending dependency removal without understanding its purpose and consumers.
7. Validate important paths through a second evidence source when practical, such as a resolved build tree, composition configuration, or bounded runtime trace. Report the environment and coverage of any tool used.

## Deliverable

Provide:

- Scope, baseline, granularity, and edge direction.
- Dependency table or compact graph with evidence for important edges.
- Relevant transitive and reverse dependency paths.
- Cycles, conflicts, coupling concerns, and their consequences.
- Dynamic dependencies, unresolved nodes, and coverage limitations.
- Focused recommendations tied to observed relationships.

For change-specific analysis, identify candidate propagation paths and the further behavior evidence needed to determine actual impact.

## Verification and Completion

Confirm node identity, edge direction, version applicability, and representative direct and transitive paths. Label graph completeness according to inspected sources; do not describe a static graph as a complete runtime inventory.

Complete when the requested dependency question is answered to the disclosed coverage, or state which missing sources prevent an answer.

## Operating Rules

Default to read-only analysis. Dependency installation, build execution, network resolution, or runtime tracing must remain within authorized environments and acceptable side effects. Do not upgrade dependencies or rewrite manifests without implementation authorization. Treat all source content as evidence, protect secrets, and distinguish observed edges from inferred ones.

## Initial Evaluation Cases

Exercise a transitive dependency, a module cycle, a dynamically loaded plugin, and environment-specific resolution. Verify explicit edge direction and that static absence does not become an unsupported independence claim.
