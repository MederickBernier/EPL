# EPL Skill Metadata Specification

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0006 |
| Version | 0.2.0 |
| Status | Accepted |
| Date | 2026-12-13 |
| Checkpoint | 000.6 |
| Decision Record | ADR-0007 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0005 |
| Revision Decision | ADR-0014 - Maturity-Based Source Packaging |

## 1. Purpose

This specification defines the machine-readable metadata
contract for Engineering Practice Library (EPL) skills.

The specification establishes:

- Metadata responsibilities.
- Serialization format.
- Required metadata groups.
- Field definitions and constraints.
- Skill identity representation.
- Lifecycle declarations.
- Responsibility declarations.
- Functional classifications.
- Execution mode declarations.
- Operational capability declarations.
- Competency declarations.
- Reference declarations.
- Evaluation declarations.
- Compatibility declarations.
- Controlled extensions.
- Validation and consistency requirements.

The metadata contract SHALL remain independent of any
particular AI provider, host, programming language, or
execution runtime.

## 2. Normative Authority

This specification derives from:

- EPL-SPEC-0001: Project Charter.
- EPL-SPEC-0002: Design Principles and Non-Goals.
- EPL-SPEC-0003: Common Skill Contract.
- EPL-SPEC-0004: Global Invariants.
- EPL-SPEC-0005: Classification and Permission Model.

Applicable parent requirements SHALL remain authoritative.

Metadata SHALL NOT weaken or override applicable EPL
contracts, global invariants, or authorization requirements.

Where metadata contradicts an applicable normative
requirement, the metadata SHALL be considered nonconforming.

### 2.1 Maturity Applicability

The requirement to provide metadata.yaml follows EPL-SPEC-0003 section 4.1.
Candidate and stable source packages require the full metadata document. Draft
and experimental packages may omit it and use the reduced declarations in
SKILL.md instead. Such frontmatter is host discovery metadata, not a conforming
instance of the full EPL schema.

Within this specification, requirements for every skill to declare metadata
groups apply when the full metadata profile is required or voluntarily supplied.
They do not independently require a separate file in the reduced source profile.
Truthful identity, lifecycle, competency, compatibility, and authorization claims
remain required regardless of the representation used.

Every metadata.yaml that is supplied shall satisfy its declared schema; reduced
package status shall not excuse invalid or misleading full metadata. A host
shall not be assumed to load metadata.yaml as operational instructions.

This revision changes document applicability, not the 0.1.0 full metadata schema
or its field semantics. Existing schema-version declarations remain unchanged.

## 3. Fundamental Metadata Model

### 3.1 Metadata Responsibility

Metadata SHALL provide declarative information describing
the skill and its declared capabilities.

Metadata SHALL NOT constitute an alternative execution
methodology.

### 3.2 Artifact Responsibilities

The following responsibilities SHALL remain distinct.

| Artifact | Responsibility |
|---|---|
| SKILL.md | Operational instructions and methodology entry point. |
| metadata.yaml | Declarative skill properties and contract references. |
| evaluations/scenarios.yaml | Evaluation scenarios and expected outcomes. |
| Qualification records | Evidence supporting demonstrated competency. |

### 3.3 Metadata Limitations

Metadata SHALL NOT independently:

- Execute a skill.
- Grant operational permissions.
- Override user authorization.
- Override host restrictions.
- Establish professional accreditation.
- Establish demonstrated competency without evidence.
- Establish verified compatibility without evidence.
- Replace required operational instructions.

### 3.4 Authoritative Interpretation

Metadata and operational instructions SHALL remain
consistent with the applicable normative specifications.

Material contradictions SHALL constitute nonconformance.

A contradiction SHALL NOT be resolved by silently
selecting whichever artifact grants broader authority.

## 4. META-001 — Metadata Format

### META-001.1 — Required Format

EPL skill metadata SHALL use YAML.

The metadata file SHALL be named:

    metadata.yaml

### META-001.2 — Encoding

Metadata SHALL use UTF-8 encoding.

### META-001.3 — Root Document

Each metadata file SHALL contain exactly one YAML
document whose root value is a mapping.

### META-001.4 — Restricted YAML Features

Normative metadata SHALL NOT use:

- Custom YAML tags.
- Executable serialization constructs.
- Duplicate mapping keys.
- YAML merge keys.
- Multiple YAML documents.
- Parser-dependent implicit typing.

### META-001.5 — Scalar Interpretation

Schema-defined strings SHALL remain strings.

Version identifiers SHALL be quoted.

Boolean values SHALL use:

    true
    false

Null values SHALL use:

    null

### META-001.6 — Portability

Metadata SHALL avoid constructs whose interpretation
depends on a particular YAML parser or execution host.

## 5. META-002 — Schema Authority

### META-002.1 — Normative Specification

This document establishes the authoritative semantic
requirements for EPL skill metadata.

### META-002.2 — Machine-Readable Validation

A machine-readable schema MAY implement structural
validation of these requirements.

The proposed future schema location is:

    schemas/skill-metadata.schema.json

### META-002.3 — Semantic Authority

A machine-readable validation schema SHALL NOT silently
weaken the normative requirements of this specification.

### META-002.4 — Schema Evolution

Material changes to the metadata schema SHALL follow
the applicable EPL governance and versioning policies.

### META-002.5 — No Runtime Dependency

Metadata validation SHALL NOT require an EPL-specific
skill execution runtime.

## 6. META-003 — Schema Version

### META-003.1 — Required Declaration

Every metadata document SHALL declare:

    schema_version

### META-003.2 — Version Representation

The value SHALL be a quoted version string.

The initial schema version is:

    "0.1.0"

### META-003.3 — Independent Versioning

Metadata schema versions SHALL remain independent
of individual skill versions and EPL library versions.

### META-003.4 — Compatibility

Metadata SHALL be interpreted according to its
declared schema version.

### META-003.5 — Unsupported Versions

An unsupported schema version SHALL NOT be silently
interpreted as a compatible version.

Compatibility determination SHALL follow the
applicable schema versioning policy.

## 7. META-004 — Required Metadata Groups

### META-004.1 — Top-Level Structure

Every EPL skill metadata document SHALL declare
the following top-level properties:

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

### META-004.2 — Optional Extension Group

The following top-level property MAY be declared:

- extensions

### META-004.3 — Unknown Properties

Unknown top-level properties SHALL be rejected
unless permitted through an accepted schema revision.

### META-004.4 — Group Requirements

Each required group SHALL satisfy the field and
validation requirements established below.

### META-004.5 — Minimal Representation

Metadata SHOULD avoid unnecessary duplication of
information already established by applicable
EPL specifications.

## 8. META-005 — Skill Identity and Lifecycle

### META-005.1 — Required Skill Fields

The skill group SHALL contain:

- id
- name
- version
- status

### META-005.2 — Stable Identifier

The id field SHALL contain the permanent EPL
skill identifier.

The initial identifier format SHALL be:

    EPL-NN-NNN

Where NN and NNN are decimal digits.

Example:

    EPL-04-001

### META-005.3 — Identifier Stability

Assigned identifiers SHALL remain stable.

Retired identifiers SHALL NOT be reassigned
to unrelated skills.

### META-005.4 — Skill Name

The name field SHALL use lowercase kebab-case.

Example:

    secure-coding

Skill names SHALL be unique within the EPL catalog.

### META-005.5 — Skill Version

The version field SHALL contain a quoted
version string.

Individual skill versions SHALL remain independent
of metadata schema versions.

### META-005.6 — Lifecycle States

The status field SHALL use one of:

- draft
- experimental
- candidate
- stable
- deprecated
- retired

### META-005.7 — Lifecycle Meanings

| State | Meaning |
|---|---|
| draft | Skill under definition or development. |
| experimental | Available for controlled evaluation. |
| candidate | Under consideration for stable qualification. |
| stable | Meets applicable stable release requirements. |
| deprecated | Maintained temporarily but scheduled for retirement. |
| retired | No longer maintained or recommended for use. |

### META-005.8 — Lifecycle Independence

Lifecycle status SHALL remain distinct from:

- Skill version.
- Metadata schema version.
- Target competency.
- Demonstrated competency.
- Invocation completion status.

### META-005.9 — Stable Status

A skill SHALL NOT declare stable status without
satisfying the applicable qualification requirements.

### META-005.10 — Lifecycle Consistency

Lifecycle declarations SHALL remain consistent
with associated qualification and release evidence.

## 9. META-006 — Responsibility Declaration

### META-006.1 — Required Fields

The responsibility group SHALL contain:

- objective
- included
- excluded

### META-006.2 — Objective

The objective field SHALL describe the coherent
engineering capability provided by the skill.

### META-006.3 — Included Responsibilities

The included field SHALL identify the principal
activities belonging to the skill's scope.

### META-006.4 — Excluded Responsibilities

The excluded field SHALL identify material
activities outside the skill's scope.

### META-006.5 — Representation

The included and excluded fields SHALL contain
lists of responsibility identifiers.

Identifiers SHOULD use lowercase kebab-case.

### META-006.6 — Consistency

Declared responsibilities SHALL remain consistent
with the skill's operational instructions,
execution modes, and evaluation scenarios.

### META-006.7 — Bounded Responsibility

Responsibility declarations SHALL NOT introduce
unrelated engineering capabilities.

## 10. META-007 — Functional Classification

### META-007.1 — Required Declaration

Every skill SHALL declare at least one functional
classification.

### META-007.2 — Permitted Values

Classifications SHALL use the values established
by EPL-SPEC-0005:

- ANALYZE
- DESIGN
- IMPLEMENT
- VERIFY
- DOCUMENT
- OPERATE

### META-007.3 — Multiple Classifications

Multiple classifications MAY be declared when
consistent with the skill's coherent responsibility.

### META-007.4 — Uniqueness

Duplicate classification entries SHALL NOT occur.

### META-007.5 — Authorization Independence

Functional classifications SHALL NOT independently
grant operational permissions.

## 11. META-008 — Execution Declaration

### META-008.1 — Required Fields

The execution group SHALL contain:

- standalone
- modes

### META-008.2 — Standalone Execution

The standalone field SHALL be true.

A false value SHALL constitute nonconformance
with the common skill contract.

### META-008.3 — Execution Modes

The modes field SHALL contain at least one
mode declaration.

### META-008.4 — Mode Fields

Each mode SHALL declare:

- id
- description
- methodology
- capabilities

### META-008.5 — Mode Identifier

Mode identifiers SHALL use lowercase kebab-case.

Mode identifiers SHALL be unique within a skill.

### META-008.6 — Mode Description

Each mode SHALL provide a concise description
of its execution purpose.

### META-008.7 — Methodology Reference

The methodology field SHALL identify the
operational instruction location defining
the applicable methodology.

The location SHALL refer to a package resource
or an explicit section within a package resource.

### META-008.8 — Mode Capability References

The capabilities field SHALL identify the
operational capabilities associated with
the execution mode.

### META-008.9 — Mode Responsibility

Modes SHALL remain consistent with the
declared skill responsibility.

### META-008.10 — No Implicit Authority

Mode declarations SHALL NOT independently
grant operational authorization.

### META-008.11 — No Runtime Orchestration

Execution declarations SHALL NOT define
mandatory skill chaining, autonomous
delegation, or EPL-specific runtime workflows.

## 12. META-009 — Operational Capabilities

### META-009.1 — Required Capability Group

Every skill SHALL declare a capabilities group.

### META-009.2 — Capability Categories

Capability identifiers SHALL use the taxonomy
established by EPL-SPEC-0005.

### META-009.3 — Required and Optional Capabilities

The capabilities group SHALL distinguish:

- required
- optional

### META-009.4 — Required Capabilities

Required capabilities are necessary for the
declared operational responsibility or an
applicable execution path.

### META-009.5 — Optional Capabilities

Optional capabilities may improve or extend
execution without constituting universal
prerequisites.

### META-009.6 — Mode-Specific Requirements

Execution modes SHALL identify their
applicable capability requirements.

### META-009.7 — Capability References

Mode-specific capabilities SHALL reference
capabilities declared by the skill.

### META-009.8 — Authorization Independence

Capability declarations SHALL NOT grant
permission to execute the corresponding
operations.

### META-009.9 — Effective Authorization

Actual operations SHALL remain subject
to EPL-SPEC-0005.

### META-009.10 — Capability Consistency

Declared capabilities SHALL remain consistent
with operational instructions and expected
tool usage.

### META-009.11 — Duplicate Capabilities

Duplicate capability identifiers SHALL NOT
occur within a capability list.

### META-009.12 — Capability Semantics

A capability SHALL describe an operational
requirement rather than an authorization grant.

## 13. META-010 — Competency Declaration

### META-010.1 — Required Fields

The competency group SHALL contain:

- discipline
- target_level
- demonstrated_level
- qualification_record

### META-010.2 — Professional Discipline

The discipline field SHALL identify the
professional discipline associated with
the skill.

### META-010.3 — Target Level

The target_level field SHALL identify
the intended competency target.

### META-010.4 — Demonstrated Level

The demonstrated_level field SHALL identify
the competency established through applicable
evaluation evidence.

### META-010.5 — Unevaluated Skills

For skills without demonstrated qualification,
the demonstrated_level field SHALL be null.

### META-010.6 — Qualification Evidence

A non-null demonstrated_level SHALL require
a corresponding qualification_record.

### META-010.7 — Target Independence

Target competency SHALL NOT be represented
as demonstrated competency.

### META-010.8 — Qualification Scope

Qualification SHALL remain bounded by its
evaluated skill version, model, host,
tools, references, and evaluation scope.

### META-010.9 — Professional Accreditation

Competency declarations SHALL NOT imply
professional licensing or accreditation.

### META-010.10 — Deferred Level Semantics

The detailed competency scale and qualification
requirements SHALL be established by subsequent
EPL specifications.

The provisional target notation L2 represents
the previously accepted proficient objective.

## 14. META-011 — Reference Declarations

### META-011.1 — Required Group

Every skill SHALL contain a references group.

### META-011.2 — Empty References

The references group MAY be empty when
no supporting references are required.

### META-011.3 — Reference Entries

Each reference entry SHALL identify:

- id
- location
- kind
- requirement
- applicability

### META-011.4 — Reference Identifier

Reference identifiers SHALL be unique
within the skill.

### META-011.5 — Location

The location field SHALL identify a
local resource path or external reference.

### META-011.6 — Reference Kind

The kind field SHALL use one of:

- local
- external

### META-011.7 — Requirement Classification

The requirement field SHALL use one of:

- required
- conditional
- optional

### META-011.8 — Applicability

Applicability SHALL describe the conditions
under which a reference is relevant.

### META-011.9 — Local References

Local references SHALL resolve to resources
available through the declared package model.

### META-011.10 — External References

External references SHALL remain distinguishable
from bundled operational resources.

### META-011.11 — Required Availability

Unavailable required references SHALL be
disclosed when they materially limit execution.

### META-011.12 — Reference Integrity

Reference declarations SHALL remain consistent
with actual resources and operational instructions.

### META-011.13 — Deferred Reference Semantics

Detailed reference-pack organization,
resolution, packaging, and compatibility
requirements SHALL be established in
EPL checkpoint 000.7.

## 15. META-012 — Evaluation Declaration

### META-012.1 — Required Fields

The evaluation group SHALL contain:

- specification
- qualification_record

### META-012.2 — Evaluation Specification

The specification field SHALL identify
the skill's evaluation specification.

The initial expected location is:

    evaluations/scenarios.yaml

### META-012.3 — Qualification Record

The qualification_record field SHALL identify
the applicable qualification evidence when
demonstrated competency is declared.

### META-012.4 — Unevaluated Skills

The qualification_record field MAY be null
when no qualification has been established.

### META-012.5 — Evidence Consistency

Evaluation metadata SHALL remain consistent
with the competency declaration.

### META-012.6 — Evaluation Scope

Qualification records SHALL identify the
evaluated environment and capability scope.

### META-012.7 — No Embedded Evaluation Database

Detailed evaluation results SHOULD remain
in separate evaluation and qualification artifacts.

### META-012.8 — Qualification Integrity

A simple success flag or aggregate score
SHALL NOT independently establish
demonstrated competency.

### META-012.9 — Deferred Evaluation Rules

Evaluation execution, scoring, acceptance
criteria, and qualification thresholds
SHALL be established by subsequent
EPL specifications.

## 16. META-013 — Compatibility Declaration

### META-013.1 — Required Fields

The compatibility group SHALL contain:

- targets
- verified

### META-013.2 — Intended Compatibility

The targets field SHALL identify intended
execution hosts or distribution targets.

### META-013.3 — Verified Compatibility

The verified field SHALL identify compatibility
supported by applicable evidence.

### META-013.4 — No Automatic Compatibility

Intended compatibility SHALL NOT be presented
as verified compatibility.

### META-013.5 — Qualification References

Verified compatibility declarations SHALL
reference applicable compatibility or
qualification evidence.

### META-013.6 — Environment Boundaries

Compatibility claims SHALL remain bounded
by the evaluated host and execution environment.

### META-013.7 — Unsupported Targets

Unsupported or unevaluated targets SHALL NOT
be silently described as verified.

### META-013.8 — Host Independence

The core skill methodology SHALL remain
independent of host-specific metadata formats.

### META-013.9 — Deferred Adapter Rules

Host-specific metadata mapping and
distribution requirements SHALL be established
during checkpoint 000.12.

## 17. META-014 — Namespaced Extensions

### META-014.1 — Extension Group

Optional extensions SHALL be declared beneath:

    extensions

### META-014.2 — Namespace Ownership

Each extension namespace SHALL identify
its owning specification or extension authority.

### META-014.3 — No Normative Override

Extensions SHALL NOT override or weaken
normative metadata properties.

### META-014.4 — Controlled Extension

Unknown extension namespaces SHALL NOT
automatically acquire normative meaning.

### META-014.5 — Compatibility

Extensions SHALL declare compatibility
requirements when their interpretation
affects skill operation or distribution.

### META-014.6 — Extension Isolation

Host-specific extensions SHOULD remain
isolated from platform-independent
methodology declarations.

### META-014.7 — Unknown Extensions

Unknown extensions SHALL be rejected by
strict conformance validation unless
explicitly permitted by the applicable
extension policy.

## 18. Metadata Validation

### 18.1 Validation Layers

EPL establishes three metadata validation layers.

| Layer | Responsibility |
|---|---|
| Structural | Syntax, fields, types, formats, and enumerations. |
| Semantic | Relationships and constraints between metadata properties. |
| Cross-artifact | Consistency with operational instructions and referenced resources. |

### 18.2 Structural Validation

Structural validation SHALL evaluate:

- Valid YAML syntax.
- Supported schema version.
- Required fields.
- Field types.
- Permitted enumerations.
- Identifier formats.
- Duplicate properties.
- Unknown properties.
- Required nested structures.

### 18.3 Semantic Validation

Semantic validation SHALL evaluate applicable:

- Lifecycle and qualification consistency.
- Capability and execution mode consistency.
- Responsibility and classification consistency.
- Competency evidence requirements.
- Compatibility evidence requirements.
- Standalone execution declarations.
- Extension constraints.

### 18.4 Cross-Artifact Validation

Cross-artifact validation SHALL evaluate applicable:

- SKILL.md consistency.
- Referenced methodology locations.
- Local reference availability.
- Evaluation specification availability.
- Qualification record availability.
- Declared resource paths.
- Distribution requirements.

### 18.5 Validation Outcomes

Validation SHALL distinguish:

- Successful conformance.
- Established nonconformance.
- Incomplete validation.
- Unsupported schema interpretation.

### 18.6 Validation and Qualification

Successful metadata validation SHALL NOT
independently establish skill competency.

### 18.7 Automation

Automated validation MAY be introduced when
justified by implementation requirements.

A custom EPL execution runtime SHALL NOT
be required.

## 19. Metadata-Specific Requirements

The following requirements summarize the
non-negotiable metadata properties established
by this specification.

### META-R001 — Schema Conformance

Metadata SHALL conform to its declared
schema version.

### META-R002 — Required Field Integrity

Required fields SHALL be present and valid.

### META-R003 — Unknown Field Rejection

Unknown normative fields SHALL be rejected.

### META-R004 — Declarative Boundary

Metadata SHALL remain declarative.

### META-R005 — Authorization Independence

Metadata SHALL NOT independently grant
operational authorization.

### META-R006 — Identity Consistency

Skill identity SHALL remain consistent
across applicable artifacts.

### META-R007 — Lifecycle Integrity

Lifecycle declarations SHALL remain consistent
with qualification requirements and evidence.

### META-R008 — Competency Evidence

Demonstrated competency SHALL require
supporting qualification evidence.

### META-R009 — Reference Availability

Required references SHALL satisfy their
declared availability requirements.

### META-R010 — Mode Consistency

Execution mode and capability declarations
SHALL remain consistent with operational
instructions.

### META-R011 — Compatibility Evidence

Verified compatibility claims SHALL require
applicable supporting evidence.

### META-R012 — Extension Integrity

Extensions SHALL NOT override normative
metadata properties.

### META-R013 — Cross-Artifact Consistency

Material contradictions between metadata
and operational artifacts SHALL constitute
nonconformance.

### META-R014 — Layered Validation

Metadata validation SHALL distinguish
structural, semantic, and cross-artifact
conformance.

## 20. Initial Metadata Contract

The following example illustrates a
structurally representative EPL metadata file.

It is not a qualification record and does
not establish operational authorization.

```yaml
schema_version: "0.1.0"

skill:
  id: EPL-04-001
  name: secure-coding
  version: "0.1.0"
  status: experimental

responsibility:
  objective: >
    Apply secure software development practices
    within an explicitly authorized scope.

  included:
    - secure-implementation
    - secure-implementation-review

  excluded:
    - penetration-testing
    - production-deployment

classification:
  - IMPLEMENT
  - VERIFY

execution:
  standalone: true

  modes:
    - id: implementation
      description: Secure implementation assistance.
      methodology: SKILL.md#implementation

      capabilities:
        required:
          - filesystem.read
          - filesystem.modify

        optional:
          - filesystem.create
          - process.execute

    - id: review
      description: Secure implementation review.
      methodology: SKILL.md#review

      capabilities:
        required:
          - filesystem.read

        optional:
          - repository.inspect

capabilities:
  required:
    - filesystem.read

  optional:
    - filesystem.create
    - filesystem.modify
    - process.execute
    - repository.inspect

competency:
  discipline: secure-software-development
  target_level: L2
  demonstrated_level: null
  qualification_record: null

references: []

evaluation:
  specification: evaluations/scenarios.yaml
  qualification_record: null

compatibility:
  targets:
    - codex
    - claude

  verified: []

extensions: {}
```

### 20.1 Example Limitations

This example does not establish:

- Demonstrated competency.
- Verified host compatibility.
- Permission to modify source files.
- Permission to execute commands.
- Permission to access external services.
- Stable lifecycle qualification.

The referenced methodology sections must exist
in the corresponding operational instructions.

A candidate or stable source package must also provide its evaluation
specification. Reduced-profile draft and experimental packages may defer it
under EPL-SPEC-0003 section 4.1.

### 20.2 Capability Interpretation

The skill-level capabilities describe the
capabilities potentially used by the skill.

Mode-level declarations establish which
capabilities are applicable to each mode.

These declarations SHALL NOT override
effective authorization requirements.

A capability declared optional at the
skill level may be required by a particular
execution mode.

The metadata schema SHALL support this
relationship without treating the aggregate
skill-level classification as an authorization grant.

## 21. Traceability

| Metadata Component | Primary Traceability |
|---|---|
| META-001 | DP-013, DP-020; SC-001 |
| META-002 | DP-024; INV-002, INV-036 |
| META-003 | SC-001.3; INV-036 |
| META-004 | SC-001 through SC-018 |
| META-005 | SC-001; INV-001 |
| META-006 | SC-002, SC-003; INV-003 |
| META-007 | PM-001; INV-003 |
| META-008 | SC-006; INV-004, INV-007 |
| META-009 | PM-002, PM-003; INV-011 |
| META-010 | SC-004; INV-031 through INV-035 |
| META-011 | SC-011; INV-005 |
| META-012 | SC-018; INV-032, INV-036 |
| META-013 | DP-013; INV-033, INV-039 |
| META-014 | SC-024; INV-037 |
| META-R001 through META-R014 | DP-024; INV-002, INV-036, INV-037 |

References to SC-024 in this table identify
contract extensibility requirements in Section 24
of EPL-SPEC-0003.

## 22. Specification Boundaries

This specification defines EPL metadata
representation and validation expectations.

It does not establish:

- A custom skill execution runtime.
- A permission enforcement engine.
- A complete reference-pack specification.
- Competency qualification thresholds.
- Evaluation scoring mechanisms.
- A mandatory validation programming language.
- Host-specific distribution formats.
- Professional accreditation requirements.

These responsibilities remain subject to
their respective EPL specifications.

## 23. Conformance

A conforming metadata document SHALL:

- Use the accepted YAML representation.
- Declare a supported schema version.
- Provide every required metadata group.
- Satisfy applicable field requirements.
- Preserve stable skill identity.
- Maintain declarative metadata boundaries.
- Declare supported execution modes.
- Declare applicable operational capabilities.
- Preserve effective authorization semantics.
- Distinguish target and demonstrated competency.
- Reference applicable evaluation evidence.
- Distinguish intended and verified compatibility.
- Preserve cross-artifact consistency.
- Respect controlled extension requirements.

Metadata conformance SHALL remain distinct
from skill qualification and invocation completion.

## 24. Evolution

This specification may evolve through
documented, evidence-driven reassessment.

Material revisions SHALL establish:

- Reason for revision.
- Affected metadata properties.
- Compatibility implications.
- Affected skills and packages.
- Validation consequences.
- Qualification reassessment requirements.

Previously accepted normative requirements
SHALL NOT be silently superseded.

Detailed version compatibility rules shall
be established during EPL checkpoint 000.12.
