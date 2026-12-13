# ADR-0004 - Common Skill Contract

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.3 - Skill Contract Specification

## Context

EPL requires a common contract governing the
structure, execution, verification, and evaluation
of independently invocable engineering skills.

The contract must accommodate different professional
disciplines without introducing mandatory runtime
orchestration, excessive structural complexity,
or unrestricted execution.

## Decisions

### D-001 - Mandatory Skill Artifacts

Every skill source package shall contain operational
instructions, machine-readable metadata, and an
evaluation specification.

Additional supporting artifacts shall be introduced
according to declared requirements.

### D-002 - Skill Identity

Each skill shall possess a stable EPL identifier,
a unique human-readable name, and a declared version.

Reclassification shall not silently change
permanent identity.

### D-003 - Invocation Contract

Skills shall support natural-language invocation
and establish the relevant execution parameters
from authorized context.

Material ambiguity shall be resolved before
dependent activities proceed.

### D-004 - Execution Modes

Skills may declare multiple execution modes
when those modes contribute to the same coherent
engineering objective.

Modes shall define their applicable execution
requirements and authorization boundaries.

### D-005 - Input Contract

Skills shall declare required, optional,
and conditional inputs.

Inputs may be supplied explicitly or discovered
through authorized context acquisition.

Input necessity and acquisition method shall
remain distinct.

### D-006 - Preconditions

Skills shall declare applicable execution
prerequisites and permitted reduced-scope
alternatives.

Unmet prerequisites shall prevent dependent
activities unless a conforming alternative exists.

### D-007 - Methodology Representation

Skills shall define structured methodologies
with applicable requirements, decision criteria,
conditional activities, and bounded discretion.

The methodology shall not require an EPL-specific
execution engine.

### D-008 - Evidence Contract

Material technical conclusions shall be supported
by traceable evidence or explicitly identified
as unresolved propositions.

Evidence requirements shall remain proportional
to the engineering activity.

### D-009 - Evidence Classification

Skills shall use common epistemic classifications:

- VERIFIED.
- INFERRED.
- HYPOTHESIZED.
- UNKNOWN.
- CONTRADICTED.

Evidence classification shall remain distinct
from severity, risk, confidence, competency,
and execution completion.

### D-010 - Output Contract

Skills shall define purpose-specific deliverables
while preserving common assurance properties.

A universal output format shall not constitute
a mandatory requirement.

### D-011 - Completion Semantics

Skills shall communicate one primary completion
status using the common completion states.

Completion shall describe execution requirement
satisfaction rather than system correctness
or security.

### D-012 - Verification Contract

Each invocation shall include a bounded
conformance review and applicable activity-specific
verification.

Self-verification shall not be represented
as independent assurance.

### D-013 - Stop Conditions

Skills shall suspend affected activities at
material blockers, authorization boundaries,
unsafe conditions, or unsatisfied prerequisites.

Independent authorized activities may continue
when appropriate.

### D-014 - Execution State

Skills shall not require persistent internal
execution state between invocations.

Explicit artifacts may support subsequent
authorized engineering activities.

### D-015 - Supporting Scripts and Tools

Skills may use bounded, documented, and
authorized supporting utilities.

Such utilities shall not introduce mandatory
skill chaining or an EPL-specific runtime.

### D-016 - Contract Extensibility

Skills may establish specialized or stricter
requirements appropriate to their responsibilities.

Specialized requirements shall not weaken
the common skill contract.

## Alternatives Considered

The following alternatives were considered
and rejected:

- Instruction-only skill packages.
- Directory paths as permanent skill identity.
- Mandatory structured invocation payloads.
- Unrestricted execution modes.
- Manually supplied inputs as a universal requirement.
- Execution despite unsatisfied prerequisites.
- Executable workflow definitions.
- Unsupported technical conclusions.
- Universal numerical confidence classifications.
- Universal deliverable formats.
- Binary completion semantics.
- Mandatory cross-skill verification.
- Unrestricted execution despite material blockers.
- Shared persistent runtime state.
- Unrestricted supporting scripts.
- Skill-specific overrides of common requirements.

These alternatives were rejected because they
would reduce reliability, portability,
maintainability, independent usability,
or human authority.

## Consequences

### Positive

- Consistent minimum skill requirements.
- Stable skill identity.
- Explicit invocation and execution boundaries.
- Structured engineering methodologies.
- Traceable technical evidence.
- Consistent completion semantics.
- Mandatory deliverable verification.
- Independent skill execution.
- Extensibility across engineering disciplines.

### Trade-Offs

- Skill authors must document applicable contracts.
- Supporting artifacts require maintenance.
- Evidence sufficiency requires domain-specific
  interpretation.
- Some executions may remain partial or blocked.
- Qualification requires separate evaluation evidence.
- Platform-specific compatibility requires
  subsequent assessment.

## Formalization Clarifications

The following distinctions were introduced
during contract formalization.

### Input Necessity and Acquisition

Required, optional, and conditional describe
input necessity.

Discoverability describes acquisition.

These properties may coexist.

### Precondition Applicability and Degradation

Precondition applicability determines when
a prerequisite is required.

Degradation policy determines whether a
reduced-scope alternative is permitted when
that prerequisite is unavailable.

### Completion and Scope

Completion shall be evaluated against the
authorized execution scope.

A skill shall not silently reduce its scope
to establish successful completion.

### Conformance and Competency

Structural contract conformance shall remain
distinct from demonstrated competency and
individual invocation completion.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom execution runtime.
- Unauthorized scope expansion.
- Unsupported competency claims.
- Simulated tool verification.
- Weakening of common contract requirements.

## Resulting Artifacts

- specification/skill-contract.md

## Deferred Formalization

The following responsibilities require
subsequent specifications:

- Global invariants.
- Operational classifications.
- Permission model.
- Metadata schema.
- Reference pack organization.
- Competency model.
- Professional methodology standards.
- Qualification criteria.
- Evaluation methodology.
- Versioning and distribution.

## Reassessment

This decision may be superseded through an
explicitly accepted architectural decision
supported by relevant evidence.

Material changes shall be evaluated against
existing skill contracts and qualification
records.