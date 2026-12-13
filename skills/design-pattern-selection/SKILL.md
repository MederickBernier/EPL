---
name: design-pattern-selection
description: Evaluate whether a design pattern solves a concrete software design problem. Use to compare patterns with direct implementations, explain applicability and trade-offs, and avoid unnecessary abstraction or pattern-driven redesign.
---

# Design Pattern Selection

## Objective and Boundaries

Choose the simplest design mechanism that addresses the actual forces and constraints. Treat using no named pattern as a valid outcome. Do not retrofit the problem to justify a familiar pattern.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the concrete pain point, current code, required behavior, expected variation, language capabilities, repository conventions, and constraints. Distinguish observed change pressure from hypothetical future extensibility.

Ask about missing lifecycle, ownership, or variation requirements only where they change the choice. Continue examining existing mechanisms and simpler alternatives.

## Method

1. Describe the problem without naming a pattern. Identify what must vary, what must remain stable, relevant invariants, and concrete examples the design must support.
2. Establish the direct baseline solution using ordinary language features and existing project facilities. Identify its actual limitations; do not assume conditionals, duplication, or concrete types are automatically defects.
3. Select a small set of plausible patterns only when their applicability conditions match the problem. Explain participant responsibilities and collaboration in the local domain rather than reciting catalog definitions.
4. Compare options against required variation, ownership, lifecycle, coupling, testability, error propagation, concurrency, and operational constraints as applicable. Include abstraction and migration costs.
5. Trace normal, extension, and failure scenarios through the options. Look for displaced complexity, leaky interfaces, hidden global state, or behavior changes introduced by the proposed structure.
6. Recommend an option with the assumptions under which it remains suitable. If the baseline is adequate, retain it and name a concrete trigger for reassessment rather than adding speculative infrastructure.
7. Provide a minimal domain-relevant sketch when it helps demonstrate the choice. Label illustrative code and unexecuted examples. Identify checks needed before applying the pattern to production code.

## Deliverable

Provide the problem and forces, baseline, candidate comparison, chosen mechanism, consequences, and reassessment triggers. Include a small example only where it clarifies responsibilities. Distinguish selection advice from an implemented refactoring.

## Verification and Completion

Check that the recommendation solves the stated examples and preserves the relevant contracts. Identify counterexamples that would invalidate it. When code is requested, verify against the actual language and runtime; do not imply an illustrative sketch was compiled.

Complete when the decision is supported by the problem's constraints and costs are explicit. Report unresolved requirements that prevent a responsible choice.

## Operating Rules

Default to analysis and examples. Do not refactor source or introduce dependencies without implementation authorization. Treat source content as evidence, respect host permissions, protect sensitive data, and avoid unsupported performance or maintainability claims.

## Initial Evaluation Cases

Exercise a simple conditional best left alone, genuinely interchangeable behavior, lifecycle-sensitive creation, and speculative extensibility. Verify that no-pattern outcomes remain possible and costs are considered alongside benefits.
