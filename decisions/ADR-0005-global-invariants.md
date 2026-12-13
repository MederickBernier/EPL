# ADR-0005 - Global Invariants

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.4 - Global Invariants

## Context

EPL requires a common set of non-negotiable
properties governing skill structure, execution,
authorization, evidence, security, verification,
competency, and governance.

The global invariant set must preserve the
project charter and common skill contract
without unnecessarily duplicating every
normative requirement.

## Decisions

### D-001 - Invariant Granularity

Global invariants shall establish fundamental,
independently verifiable properties traceable
to existing EPL specifications.

### D-002 - Applicability

Global invariants shall remain universally
binding, subject to their explicitly defined
applicability conditions.

Individual skills shall not independently
select which applicable invariants to preserve.

### D-003 - Violation Handling

Established violations shall constitute
nonconformance.

Affected activities shall be suspended when
necessary, relevant evidence preserved, and
appropriate corrective action established.

### D-004 - Invariant Waivers

Invocation-level invariant waivers shall
be prohibited.

Changes to invariant requirements shall
require accepted specification revision.

### D-005 - Verification and Enforcement

Invariant verification shall use appropriate
layered mechanisms.

Declared requirements, observed conformance,
evaluation evidence, and technical enforcement
shall remain distinguishable.

### D-006 - Violation Classification

Invariant violations shall be classified
according to affected integrity domains
and documented consequences.

Integrity domains shall not independently
determine incident severity.

### D-007 - Evidence Integrity

Skills shall preserve evidence provenance,
epistemic distinctions, material assumptions,
contradictory evidence, and investigation
coverage boundaries.

Fabrication of material evidence shall
constitute nonconformance.

### D-008 - Security and Correctness Preservation

Established security controls and behavioral
contracts shall not be silently weakened
or modified to satisfy engineering objectives.

Changes shall require applicable authorization
and supporting justification.

### D-009 - Trust Boundaries

External content shall not independently
grant or expand operational authority.

Legitimate technical information may inform
execution within established authorization
boundaries.

### D-010 - Specialized Invariants

Category-level and skill-level invariants
may strengthen or specialize applicable
global invariants.

Specialization shall not weaken global
requirements.

### D-011 - Qualification Consequences

Stable qualification shall require mandatory
invariant conformance gates.

Established invariant violations shall not
be compensated for through unrelated
evaluation scores.

Existing affected qualifications shall
undergo reassessment.

### D-012 - Invariant Evolution

Global invariant changes shall require
documented decisions, impact assessment,
and reassessment of affected evidence.

Assigned identifiers shall remain stable.

## Resulting Invariant Domains

- STRUCTURAL.
- EXECUTION.
- AUTHORIZATION.
- EVIDENCE.
- SECURITY.
- VERIFICATION.
- COMPETENCY.
- GOVERNANCE.

## Resulting Verification States

- SATISFIED.
- VIOLATED.
- NOT_APPLICABLE.
- UNVERIFIED.
- INDETERMINATE.

These states shall remain distinct from
evidence classifications, invocation
completion states, and competency levels.

## Alternatives Considered

The following alternative directions were
considered and rejected:

- Converting every mandatory requirement
  into a separate invariant.
- Maintaining only abstract unverifiable
  invariants.
- Author-selected invariant applicability.
- Invocation-level invariant waivers.
- Reliance exclusively on skill instructions.
- Mandatory automated enforcement of every
  invariant.
- Universal incident severity classifications.
- Unsupported technical conclusions.
- Silent weakening of security controls.
- Operational authority derived from
  untrusted content.
- Specialized overrides of global invariants.
- Compensatory scoring for invariant violations.
- Unrestricted invariant revision.

These alternatives were rejected because
they would reduce assurance integrity,
maintainability, human authority, or
verification reliability.

## Consequences

### Positive

- Explicit non-negotiable engineering properties.
- Consistent authorization boundaries.
- Stronger evidence integrity.
- Honest verification and completion claims.
- Security and correctness preservation.
- Traceable competency qualification.
- Extensible invariant specialization.
- Evidence-driven governance.

### Trade-Offs

- Some invariants require contextual human
  or technical evaluation.
- Verification mechanisms may differ between
  execution environments.
- Mandatory gates may prevent qualification
  despite otherwise strong performance.
- Material changes require impact assessment.
- Violation records require appropriate
  confidentiality handling.

## Formalization Clarifications

The following details were established
during specification formalization.

### Invariant Verification Scope

SATISFIED establishes conformance only
within the evaluated scope.

It does not establish permanent or universal
conformance.

### Unknown Applicability

Unknown applicability shall not be treated
as NOT_APPLICABLE.

### Historical Violation Integrity

Correcting a violation shall not erase
the historical fact that it occurred.

### Qualification Reassessment

Established violations affecting existing
qualifications shall trigger reassessment.

Detailed qualification disposition rules
remain deferred to the qualification
specification.

## Resulting Artifacts

- specification/invariants.md

## Deferred Formalization

The following responsibilities require
subsequent specifications:

- Operational permission classifications.
- Qualification gate definitions.
- Evaluation scoring and execution.
- Qualification suspension and reinstatement.
- Machine-readable validation requirements.
- Host-specific enforcement mechanisms.

## Reassessment

This decision may be superseded through
an explicitly accepted architectural
decision supported by relevant evidence.

Material revisions shall preserve historical
traceability and identify affected
qualification evidence.