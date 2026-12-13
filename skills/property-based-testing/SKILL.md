---
name: property-based-testing
description: Derive and implement behavioral properties over generated inputs and state sequences. Use for invariants, algebraic laws, boundary exploration, model-based tests, and reproducible counterexamples when example tests alone provide limited exploration.
---

# Property-Based Testing

## Objective and Boundaries

Explore a meaningful input or state space using independently justified properties and reproducible generation. Treat passing samples as evidence within the explored distribution, not proof over all possible inputs.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Inspect requirements, invariants, relevant code, existing examples, framework support and versions, and execution constraints. Establish the domain of valid inputs, invalid-input policy, state lifecycle, and externally visible outcomes.

Clarify candidate laws whose applicability is uncertain. Do not infer algebraic properties from operation names alone or assume all transformations are reversible.

## Method

1. Derive properties from contracts: preservation, ordering, conservation, round-trip behavior, idempotency, equivalence, or valid state transitions where justified. State preconditions and exceptions explicitly.
2. Establish an independent oracle, simple reference model, or valid metamorphic relation. Check whether two paths can share the same defect; a round-trip property alone may miss mutually compatible errors.
3. Design generators that cover meaningful classes, boundaries, unusual values, and relevant combinations. Generate valid inputs constructively where practical. Test invalid inputs separately instead of discarding most generated cases through assumptions.
4. For stateful behavior, define commands, model state, preconditions, transitions, and observable checks after each step. Ensure model rules do not simply duplicate the implementation. Keep generated actions inside isolated resources.
5. Configure sample budgets, size limits, deterministic replay, and shrinking appropriate to the framework. Ensure shrinking preserves necessary preconditions and yields a meaningful counterexample.
6. Run properties and inspect generation statistics, rejected cases, and timeouts where available. Check for vacuous passes, such as empty collections or preconditions that exclude the defective region.
7. Investigate failures by preserving seed or replay data, framework version, input, state sequence, and environment. Distinguish a product defect from a wrong property, generator bug, or unsupported domain assumption.
8. Retain minimal regression examples when useful. Explain exploration limits and avoid converting the sample count into an unsupported probability of correctness.

## Deliverable

Provide properties with their rationale and domains, generator and shrinker choices, model assumptions, execution configuration and results, reproducible counterexamples, and unexamined regions. Include code when implementation is requested.

## Verification and Completion

Check that generated samples reach important classes and assertions would reject plausible defects. Confirm replay of observed failures when feasible. Review whether constrained generation or aggressive filtering invalidates intended coverage.

Complete when the requested properties and generators have been implemented and exercised, or label them unverified if execution is blocked. State limitations even when every sample passes.

## Operating Rules

Use bounded resource budgets and authorized environments. Do not generate destructive commands, uncontrolled external requests, or sensitive fixtures outside scope. Preserve user work when checking counterexamples and do not invent seeds, samples, or results.

## Initial Evaluation Cases

Exercise a valid invariant, an unjustified round-trip law, a vacuous filtered generator, and a stateful counterexample. Verify meaningful generation, independent expectations, shrinking validity, and reproducibility.
