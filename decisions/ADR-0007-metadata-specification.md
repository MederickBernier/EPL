# ADR-0007 — Skill Metadata Specification

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.6 — Metadata Specification

## Context

The Engineering Practice Library requires a
consistent machine-readable representation
of skill identity, responsibilities, execution
modes, capabilities, competency, references,
evaluation, and compatibility.

Metadata must support structural validation
and future distribution without becoming
a second operational methodology.

The project must preserve:

- Platform independence.
- Standalone skill execution.
- Human authorization.
- Evidence-based competency qualification.
- Progressive specification evolution.
- Separation of declarative information
  from operational instructions.

## Decisions

### D-001 — Metadata Responsibility

Metadata SHALL remain declarative.

Operational methodology SHALL remain within
SKILL.md and its supporting references.

Accepted option: C.

### D-002 — Metadata Format

EPL SHALL use YAML for skill metadata.

Ambiguous and non-portable YAML constructs
SHALL be restricted.

Accepted option: C.

### D-003 — Schema Authority

EPL SHALL maintain one normative metadata
specification.

Machine-readable validation artifacts MAY
implement the specification.

Accepted option: C.

### D-004 — Required Metadata Groups

Metadata SHALL declare structured information
covering:

- Schema version.
- Skill identity and lifecycle.
- Responsibility.
- Functional classification.
- Execution.
- Operational capabilities.
- Competency.
- References.
- Evaluation.
- Compatibility.

Controlled extensions MAY be declared.

Accepted option: C.

### D-005 — Schema Strictness

Unknown normative properties SHALL be rejected.

Extensions SHALL use controlled namespaces.

Accepted option: C.

### D-006 — Schema Versioning

Metadata schema versions SHALL remain
independent of individual skill versions
and EPL library versions.

Compatibility SHALL be explicitly established.

Accepted option: C.

### D-007 — Lifecycle States

EPL SHALL maintain explicit lifecycle states
independent of version numbers and competency.

The initial states are:

- draft.
- experimental.
- candidate.
- stable.
- deprecated.
- retired.

Accepted option: C.

### D-008 — Execution Mode Declarations

Execution modes SHALL declare their identities,
purposes, applicable capabilities, and methodology
references.

Operational procedures SHALL NOT be duplicated
within metadata.

Accepted option: C.

### D-009 — Capability Declarations

Metadata SHALL use the operational capability
taxonomy established by EPL-SPEC-0005.

Capability declarations SHALL NOT independently
grant authorization.

Accepted option: C.

### D-010 — Reference Declarations

Supporting references SHALL be represented
through structured declarations.

References SHALL distinguish applicability,
availability requirements, and resource locations.

Accepted option: C.

### D-011 — Evaluation Metadata

Metadata SHALL reference evaluation specifications
and applicable qualification evidence.

Detailed evaluation results SHOULD remain
outside the metadata document.

Accepted option: C.

### D-012 — Competency Metadata

Target competency SHALL remain distinct
from demonstrated competency.

Demonstrated competency SHALL require
supporting qualification evidence.

Unevaluated skills SHALL use a null
demonstrated competency declaration.

Accepted option: C.

### D-013 — Compatibility Declarations

Metadata SHALL distinguish intended platform
compatibility from verified compatibility.

Verified compatibility SHALL require evidence.

Accepted option: C.

### D-014 — Cross-Artifact Consistency

Metadata and operational instructions SHALL
describe consistent capabilities and contracts.

Material contradictions SHALL constitute
nonconformance.

Accepted option: C.

### D-015 — Metadata Extensions

Extensions SHALL use controlled namespaces.

Extensions SHALL NOT override normative
metadata properties.

Accepted option: C.

### D-016 — Metadata Validation

Metadata validation SHALL distinguish:

- Structural validation.
- Semantic validation.
- Cross-artifact validation.

Successful metadata validation SHALL NOT
independently establish competency qualification.

Accepted option: C.

## Resulting Metadata Groups

The initial metadata contract contains:

- schema_version
- skill
- responsibility
- classification
- execution
- capabilities
- competency
- references
- evaluation
- compatibility

An optional extensions group is permitted.

## Resulting Lifecycle States

- draft
- experimental
- candidate
- stable
- deprecated
- retired

Lifecycle status SHALL remain independent
of demonstrated competency and version numbers.

## Resulting Competency Representation

Competency declarations SHALL distinguish:

- Professional discipline.
- Intended competency level.
- Demonstrated competency level.
- Qualification evidence.

An unevaluated skill SHALL declare:

    demonstrated_level: null

A target level SHALL NOT be presented
as a demonstrated qualification.

## Alternatives Considered

The following alternatives were considered
and rejected:

- Metadata containing executable instructions.
- Identity-only metadata.
- Unstructured Markdown metadata.
- Independent schemas for every skill.
- Arbitrary unknown fields.
- Metadata versions tied directly to EPL releases.
- Maturity inferred from version numbers.
- Complete operational methodologies in metadata.
- Host-specific capability declarations only.
- Unstructured reference URLs as the sole
  reference representation.
- Evaluation results embedded directly in metadata.
- Free-form professional titles as competency evidence.
- Automatic cross-platform compatibility assumptions.
- Silent precedence between conflicting artifacts.
- Arbitrary unnamespaced extensions.
- Syntax-only metadata validation.

These alternatives were rejected because
they would reduce consistency, portability,
maintainability, or assurance integrity.

## Consequences

### Positive

- Consistent metadata representation.
- Clear declarative boundaries.
- Stable skill identity.
- Explicit lifecycle tracking.
- Structured capability declarations.
- Improved cross-artifact traceability.
- Evidence-based competency representation.
- Explicit compatibility claims.
- Future machine-readable validation support.
- Reduced duplication of operational methodology.

### Trade-Offs

- Metadata requires maintenance alongside
  operational instructions.
- Schema evolution requires compatibility analysis.
- Cross-artifact validation cannot be established
  through YAML syntax validation alone.
- Qualification evidence requires separate records.
- Reference availability depends on packaging
  and external resource constraints.
- Host compatibility requires explicit evaluation.

## Formalization Clarifications

### Input and Capability Independence

Capability requirements may differ between
execution modes.

A capability may be optional for the skill
overall but required for a specific mode.

Capability declarations do not grant authority.

### Unevaluated Competency

Null demonstrated competency means that
qualification has not been established.

It SHALL NOT be interpreted as a positive
evaluation result.

### Declarative Metadata

Metadata describes the skill and its contracts.

It SHALL NOT define an alternative
execution methodology.

### Schema Validation

Structural conformance does not establish
semantic or cross-artifact conformance.

Metadata conformance does not establish
demonstrated skill competency.

### Compatibility

Intended compatibility does not establish
verified compatibility.

Verified compatibility requires evidence
for the relevant execution environment.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom execution runtime.
- Metadata-based permission escalation.
- Unsupported competency claims.
- Unsupported compatibility claims.
- Arbitrary metadata extensions.
- Silent contract contradictions.

## Resulting Artifacts

- specification/metadata-schema.md

## Deferred Formalization

The following responsibilities require
subsequent specifications or implementation:

- Reference pack resolution and packaging.
- Professional competency level definitions.
- Qualification evidence structure.
- Evaluation scenario schemas.
- Evaluation scoring.
- Schema compatibility policy.
- Host-specific adapter requirements.
- Automated metadata validation.

## Reassessment

This decision may be superseded through
an explicitly accepted architectural
decision supported by relevant evidence.

Material changes SHALL preserve historical
traceability and identify affected skills,
evaluations, and qualification evidence.