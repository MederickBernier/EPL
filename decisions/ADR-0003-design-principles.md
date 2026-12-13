# ADR-0003 - Design Principles and Non-Goals

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.2 - Design Principles and Non-Goals

## Context

The EPL project charter establishes the project's
identity, objectives, boundaries, and competency
direction.

Additional design principles are required to guide
skill development and subsequent normative
specifications.

These principles must support reliable engineering
methodologies without introducing unnecessary
complexity, unrestricted execution, or mandatory
orchestration.

## Decisions

### D-001 - Responsibility Granularity

Skills shall address coherent, bounded engineering
capabilities.

Artificial atomicity and unrelated responsibility
aggregation shall be avoided.

### D-002 - Methodology Strictness

Skills shall use structured methodologies with
mandatory requirements, conditional activities,
and bounded professional discretion.

Applicable mandatory requirements shall not be
silently omitted.

### D-003 - Evidence and Uncertainty

Skills shall distinguish verified conclusions,
inferences, hypotheses, unknowns, and contradicted
propositions.

Conclusions shall remain proportional to available
evidence.

### D-004 - Context Acquisition

Skills shall acquire relevant context progressively
within authorized boundaries.

Investigation shall expand according to demonstrated
engineering requirements.

### D-005 - Technology Specialization

Core methodologies shall remain common wherever
practical.

Technology-specific requirements shall be supported
through specialized reference material.

### D-006 - Tool Utilization

Skills shall use appropriate tools when available,
relevant, and authorized.

AI reasoning shall not be represented as external
tool execution or verification evidence.

### D-007 - Incomplete Information

Skills shall distinguish reversible implementation
choices from material engineering uncertainty.

Material uncertainty shall trigger clarification
or suspension of the affected activity when
necessary.

### D-008 - Skill Complexity

Skill structure and supporting artifacts shall
remain proportional to declared responsibilities
and evaluation requirements.

### D-009 - Output Standardization

Skills shall define purpose-specific output
contracts while preserving common assurance
properties.

### D-010 - Partial Completion

Skills shall preserve useful established results
when full completion is not possible.

Unsatisfied requirements and limitations shall
remain explicit.

### D-011 - Competency Evolution

Skills shall improve demonstrated competency
without uncontrolled expansion of their declared
responsibilities.

Material responsibility changes shall be
documented and evaluated.

### D-012 - Principles and Invariants

Design principles shall guide engineering
decisions.

Explicit normative requirements and verifiable
invariants shall be derived where appropriate.

Principles and invariants shall remain distinct.

## Alternatives Considered

The following alternative directions were
considered and rejected:

- Excessively atomic skill responsibilities.
- Unrestricted professional discipline coverage
  within individual skills.
- Entirely discretionary methodologies.
- Inflexible procedures without conditional
  adaptation.
- Conclusions unsupported by evidence.
- Unbounded context acquisition.
- Complete duplication of skills by technology.
- Simulated external verification.
- Unrestricted assumptions.
- Mandatory maximum-complexity skill structures.
- Universal deliverable formats.
- Concealment of partial completion.
- Uncontrolled responsibility expansion.
- Treating all design principles as binary
  invariants.

These alternatives were rejected because they
would reduce reliability, maintainability,
portability, practical usefulness, or human
authority.

## Consequences

### Positive

- Consistent skill design philosophy.
- Explicit responsibility boundaries.
- More reliable evidence handling.
- Appropriate use of external engineering tools.
- Reduced unnecessary complexity.
- Honest handling of incomplete execution.
- Traceable development of normative requirements.
- Progressive competency improvement.

### Trade-Offs

- Skill authors must define meaningful
  responsibility boundaries.
- Methodologies must distinguish mandatory
  requirements from discretionary activities.
- Evidence sufficiency requires domain-specific
  interpretation.
- Some investigations may require clarification
  or remain incomplete.
- Technology-specific references require
  maintenance.
- Formal completion and evidence contracts
  require subsequent specification.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- Unauthorized scope expansion.
- Unsupported competency claims.
- Simulated tool verification.
- Concealment of material uncertainty.
- Violation of applicable normative requirements.

## Resulting Artifacts

- specification/design-principles.md

## Deferred Formalization

The following concepts require subsequent
normative specification:

- Methodology requirement categories.
- Evidence classification contracts.
- Completion state selection rules.
- Skill-specific output contracts.
- Global invariants.
- Permission enforcement boundaries.
- Competency qualification criteria.

## Reassessment

This decision may be superseded through an
explicitly accepted architectural decision
supported by relevant evidence.

Any resulting specification revision shall
remain consistent with the project charter.