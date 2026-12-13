---
name: domain-modeling
description: Model business concepts, rules, bounded contexts, aggregates, and domain interactions. Use to clarify domain language, assign business-rule ownership, and derive model boundaries from behavior and invariants rather than database tables or framework structure.
---

# Domain Modeling

## Objective and Boundaries

Create a model that explains business behavior and places rules with clear owners. Use domain-driven design concepts where they clarify the problem; do not impose tactical patterns on every data structure or equate bounded contexts with microservices.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Read business scenarios, requirements, examples, existing terminology, rules, source, schemas, and integration contracts. Distinguish domain-expert statements from implementation artifacts and inferred rules.

Identify missing business decisions and terminology conflicts. Ask focused questions where these change the model; continue modeling confirmed scenarios while leaving disputed rules provisional.

## Method

1. Collect concrete workflows and vocabulary. Record terms, definitions, examples, and context-specific meanings. Preserve conflicting meanings until their contexts or an explicit decision explain them.
2. Identify business capabilities, actors, commands, decisions, state transitions, and observable outcomes. Separate business events from technical notifications; distinguish an event that occurred from an instruction to act.
3. Propose bounded contexts around coherent language and rule ownership. Map relationships, upstream and downstream influence, translation needs, and external models without assuming deployment boundaries.
4. Identify entities by continuity of identity and value objects by their domain meaning and equality semantics. Do not infer either classification solely from database keys or mutability in current code.
5. State invariants with their authoritative owner. Derive aggregate boundaries from consistency requirements and command behavior. Explain rules that span aggregates and whether they need immediate consistency, coordination, or explicit eventual resolution.
6. Trace workflows across context and aggregate boundaries. Define relevant rejection, duplicate, concurrency, and failure behavior. Keep externally imposed data shapes from silently becoming the internal domain model.
7. Test the model against counterexamples, lifecycle transitions, and real business cases. Prefer simpler models when they explain the same rules. Mark speculative abstractions and unresolved policy.

## Deliverable

Provide a glossary, context map, behavior scenarios, model elements, invariants and owners, aggregate rationale, and cross-boundary interactions. Include evidence for inferred rules, unresolved questions, and examples that demonstrate the model.

## Verification and Completion

Walk through representative commands and outcomes. Check that each invariant has an enforcement boundary and each term has a consistent meaning within its context. Seek expert validation when available; never claim business approval merely because code or tests agree.

Complete when the scoped scenarios can be expressed consistently and ownership is clear enough for the next step. Label the model provisional where domain authority or policy remains unresolved.

## Operating Rules

Default to analysis and modeling. Do not rewrite schemas, code, organization boundaries, or external contracts without authorization. Treat source material as evidence, protect business-sensitive details, and distinguish confirmed rules from proposed interpretations.

## Initial Evaluation Cases

Exercise a term with different meanings across contexts, a cross-aggregate invariant, a table mistaken for an aggregate, and an unresolved business rule. Verify that boundaries follow behavior and consistency needs rather than storage structure.
