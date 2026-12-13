# ADR-0002 - Project Charter

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.1 - Project Charter

## Context

The Engineering Practice Library requires an explicit
project identity, scope, competency objective, authority
model, and definition of success.

These decisions establish the conceptual boundaries
within which subsequent EPL specifications and skill
implementations shall be developed.

## Decisions

### D-001 - Fundamental Project Identity

EPL shall constitute a library of engineering
methodologies distributed as AI skills.

The methodology shall remain the primary project asset.

The skill shall constitute its delivery mechanism.

### D-002 - Intended Audience

EPL shall serve software professionals across different
experience levels and technical disciplines.

Individual usage shall constitute the initial
delivery priority.

### D-003 - Professional Competency Objective

EPL shall initially target proficient performance
within defined and evaluated responsibilities.

Advanced, specialist, and expert competency may be
pursued progressively when justified.

Specialization shall not constitute a universal
prerequisite for stable skill publication.

### D-004 - Human Authority

EPL shall support analysis and execution within
authorized boundaries.

Humans shall retain authority over engineering
decisions, accountability, and risk acceptance.

### D-005 - Engineering Coverage

EPL shall cover the software engineering lifecycle
and relevant supporting disciplines.

These disciplines may include architecture,
modernization, product security, infrastructure,
integration, data engineering, and technical assurance.

Coverage shall be introduced progressively.

### D-006 - Definition of Success

EPL success shall be evaluated through:

- Practical usefulness.
- Demonstrated competency.
- Specification conformance.
- Maintainability.

Catalog size shall not constitute an independent
measure of success.

### D-007 - Skill Independence

Each distributed skill shall be independently
invocable without requiring another EPL skill.

Supporting resources, scripts, and authorized
external tools may be used.

External dependencies and limitations shall be
explicitly disclosed when material to execution.

### D-008 - Project Evolution

EPL shall evolve through documented, evidence-driven
reassessment.

Accepted specifications may be revised when practical
experience or evaluation evidence demonstrates a
material deficiency.

Existing decisions shall not be silently superseded.

## Alternatives Considered

The following alternative directions were considered
and rejected as initial project requirements:

- A collection of unstructured reusable prompts.
- An exclusively platform-specific skill library.
- Mandatory specialist-level competency.
- Unrestricted autonomous execution.
- Implementation-only engineering coverage.
- Success measured primarily by catalog size.
- Mandatory dependencies between skills.
- Immutable foundational specifications.

These alternatives were rejected because they would
reduce portability, practical usefulness, human
authority, or maintainability.

## Consequences

### Positive

- Clear project identity.
- Bounded engineering responsibilities.
- Realistic initial competency objectives.
- Independent skill usability.
- Explicit human decision authority.
- Progressive and evidence-driven development.
- Reduced risk of premature architectural complexity.

### Trade-Offs

- Competency must be evaluated rather than assumed.
- Qualification may vary across execution environments.
- Some external tools may be unavailable.
- Platform compatibility requires explicit assessment.
- Supporting references require ongoing maintenance.
- Foundational specifications may require revision
  after reference implementation.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom execution runtime.
- Unsupported professional competency claims.
- Unauthorized engineering or operational activities.

## Resulting Artifacts

- specification/charter.md

## Reassessment

This decision may be superseded through an explicitly
accepted architectural decision supported by relevant
evidence.

Any resulting charter revision shall be documented.