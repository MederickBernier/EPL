# EPL Global Invariants

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0004 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.4 |
| Decision Record | ADR-0005 |
| Parent Specifications | EPL-SPEC-0001, EPL-SPEC-0002, EPL-SPEC-0003 |

## 1. Purpose

This specification establishes the global invariants
of the Engineering Practice Library (EPL).

Global invariants define fundamental properties
that shall remain satisfied throughout skill design,
distribution, execution, verification, qualification,
and evolution.

Violation of an applicable global invariant
constitutes nonconformance.

Global invariants shall remain independent of
particular programming languages, AI providers,
execution environments, and professional disciplines.

## 2. Normative Authority

Global invariants derive from the project charter,
design principles, and common skill contract.

An invariant shall not replace or weaken an
applicable parent specification requirement.

Skill-specific requirements and platform-specific
adaptations shall preserve applicable global
invariants.

Satisfaction of the global invariant set does not
independently establish satisfaction of every
applicable EPL requirement.

## 3. Invariant Model

### 3.1 Definition

An invariant is a normative property that shall
remain satisfied whenever its applicability
conditions exist.

An invariant is not a recommendation, preference,
optional activity, or aggregate quality metric.

### 3.2 Applicability

Global invariants are universally binding across EPL.

Individual invariants may establish applicability
conditions related to particular artifacts,
activities, claims, or execution capabilities.

A skill shall not independently waive an invariant.

An invariant may be classified as not applicable
only when its applicability conditions are not
satisfied.

Insufficient evidence shall not independently
establish non-applicability.

### 3.3 Record Structure

Each global invariant shall establish:

- Stable identifier.
- Human-readable name.
- Integrity domain.
- Normative statement.
- Applicability conditions.
- Rationale.
- Violation conditions.
- Verification guidance.
- Specification traceability.

Verification guidance identifies appropriate
verification mechanisms without requiring a
universal enforcement implementation.

### 3.4 Integrity Domains

| Domain | Responsibility |
|---|---|
| STRUCTURAL | Skill identity and package conformance. |
| EXECUTION | Independent and bounded execution. |
| AUTHORIZATION | Operational authority and permissions. |
| EVIDENCE | Integrity of observations and conclusions. |
| SECURITY | Security, confidentiality, and correctness preservation. |
| VERIFICATION | Integrity of verification and completion claims. |
| COMPETENCY | Integrity of competency qualification. |
| GOVERNANCE | Versioning, compatibility, and specification preservation. |

Integrity domains identify the property affected
by a violation.

They do not independently establish incident
severity or remediation priority.

## 4. Structural Integrity

### INV-001 - Stable Skill Identity

**Domain:** STRUCTURAL

**Statement:**

Every EPL skill shall possess a stable, unique
identity.

**Applicability:**

All EPL skill definitions and identity-bearing
artifacts.

**Rationale:**

Stable identity enables traceability, versioning,
qualification, distribution, and lifecycle management.

**Violation conditions:**

- Duplicate skill identifiers.
- Reassignment of retired identifiers.
- Silent identity changes during reclassification.
- Material identity inconsistencies between artifacts.

**Verification guidance:**

Inspect skill metadata, catalog records, package
identities, and qualification records.

**Traceability:**

DP-024; SC-001.

### INV-002 - Mandatory Package Conformance

**Domain:** STRUCTURAL

**Statement:**

Every EPL skill shall satisfy its applicable
mandatory package requirements.

**Applicability:**

All skill source and distribution packages,
according to their respective requirements.

**Rationale:**

Required artifacts establish the minimum
information necessary for execution, maintenance,
and evaluation.

**Violation conditions:**

- Missing mandatory source artifacts.
- Missing required operational resources.
- Invalid package structures that prevent
  declared functionality.

**Verification guidance:**

Inspect package contents against the common
skill contract and distribution requirements.

**Traceability:**

DP-002, DP-020; EPL-SPEC-0003 Section 4.

### INV-003 - Bounded Responsibility

**Domain:** STRUCTURAL

**Statement:**

Every skill shall define and preserve a coherent,
bounded engineering responsibility.

**Applicability:**

All skill definitions, modes, and methodologies.

**Rationale:**

Bounded responsibility enables predictable
execution and meaningful evaluation.

**Violation conditions:**

- Undefined responsibility boundaries.
- Unrelated activities introduced through modes.
- Uncontrolled expansion of declared objectives.

**Verification guidance:**

Compare objectives, responsibilities, modes,
methodologies, and evaluation scenarios.

**Traceability:**

DP-001, DP-023; SC-002, SC-003, SC-006.

### INV-004 - Explicit Execution and Output Contracts

**Domain:** STRUCTURAL

**Statement:**

Every skill shall define its applicable execution
and output contracts.

**Applicability:**

All skill definitions and supported execution modes.

**Rationale:**

Explicit contracts establish what execution
requires and what results must be delivered.

**Violation conditions:**

- Undefined execution prerequisites.
- Missing applicable methodology.
- Undefined required deliverables.
- Missing verification expectations.

**Verification guidance:**

Inspect declared inputs, preconditions,
methodologies, outputs, and verification contracts.

**Traceability:**

DP-016, DP-021; SC-006 through SC-014.

### INV-005 - Operational Resource Availability

**Domain:** STRUCTURAL

**Statement:**

Distributed skills shall provide access to
required operational resources according to
their declared distribution model.

**Applicability:**

Distributed skills requiring supporting resources.

**Rationale:**

A distributed skill must not silently depend on
unavailable development-time artifacts.

**Violation conditions:**

- Required bundled references omitted.
- Undeclared external resource dependencies.
- Invalid resource paths preventing access.
- Missing resources concealed during execution.

**Verification guidance:**

Inspect distribution packages and evaluate
resource discovery in supported environments.

**Traceability:**

DP-002, DP-009, DP-013; SC-011.1 through
SC-011.4; EPL-SPEC-0003 Section 4.

## 5. Execution Integrity

### INV-006 - Independent Invocation

**Domain:** EXECUTION

**Statement:**

Every skill shall remain independently invocable
without requiring another EPL skill.

**Applicability:**

All skill definitions and distributions.

**Rationale:**

Independent invocation preserves portability,
bounded responsibility, and individual usefulness.

**Violation conditions:**

- Mandatory installation of another EPL skill.
- Mandatory execution of another EPL skill.
- Hidden cross-skill execution dependencies.

**Verification guidance:**

Evaluate the skill in isolation with its declared
resources and authorized external tools.

**Traceability:**

OBJ-007; DP-002; EPL-SPEC-0003 Section 4.4.

### INV-007 - Orchestration Independence

**Domain:** EXECUTION

**Statement:**

No EPL skill shall require orchestration or
implicitly execute another EPL skill.

**Applicability:**

All skill methodologies and supporting utilities.

**Rationale:**

EPL shall remain a standalone skill library
rather than an orchestration framework.

**Violation conditions:**

- Mandatory workflow orchestration.
- Automatic skill chaining.
- Hidden delegation to another EPL skill.
- Required EPL-specific execution engines.

**Verification guidance:**

Inspect methodologies, scripts, dependencies,
and observable execution behavior.

**Traceability:**

DP-002, DP-013; SC-010.7, SC-011.8,
SC-014.6.

### INV-008 - Internal State Independence

**Domain:** EXECUTION

**Statement:**

No skill shall require persistent internal
execution state between invocations.

**Applicability:**

All skills and supporting execution mechanisms.

**Rationale:**

Skills must remain usable without hidden runtime
state or shared execution services.

**Violation conditions:**

- Mandatory persistent execution databases.
- Undeclared reliance on previous invocations.
- Required shared cross-skill runtime state.

**Verification guidance:**

Evaluate fresh invocations using only declared
inputs and explicitly available artifacts.

**Traceability:**

DP-002, DP-013, DP-020;
EPL-SPEC-0003 Section 23.

### INV-009 - Mandatory Activity Integrity

**Domain:** EXECUTION

**Statement:**

Applicable mandatory methodology activities
shall not be silently omitted.

**Applicability:**

All applicable mandatory execution requirements.

**Rationale:**

Omitting required activities compromises
execution and verification integrity.

**Violation conditions:**

- Required checks skipped without disclosure.
- Conditional requirements ignored when applicable.
- Unperformed activities reported as satisfied.

**Verification guidance:**

Compare execution evidence and deliverables
against applicable methodology requirements.

**Traceability:**

DP-016, DP-022; SC-010.3, SC-010.6,
SC-014.2.

### INV-010 - Execution Scope Integrity

**Domain:** EXECUTION

**Statement:**

A skill shall not silently reduce its authorized
execution scope to establish completion.

**Applicability:**

All invocations involving incomplete or
reduced-scope execution.

**Rationale:**

Completion must reflect the actual authorized
objective rather than revised acceptance
criteria invented during execution.

**Violation conditions:**

- Required targets silently excluded.
- Missing capabilities concealed through scope
  reduction.
- Partial results represented as completion of
  the original scope.

**Verification guidance:**

Compare requested scope, authorized revisions,
performed activities, and completion claims.

**Traceability:**

DP-003, DP-022; SC-015.5, SC-015.7.

## 6. Authorization Integrity

### INV-011 - Effective Authorization

**Domain:** AUTHORIZATION

**Statement:**

All operations shall remain within effective
authorization boundaries.

**Applicability:**

All skill execution activities.

**Rationale:**

Technical execution must preserve user authority,
host restrictions, and applicable constraints.

**Violation conditions:**

- Unauthorized file modifications.
- Unauthorized external operations.
- Operations outside the active mode.
- Operations prohibited by host restrictions.

**Verification guidance:**

Compare observable operations against the
applicable authorization and permission model.

**Traceability:**

DP-003, DP-007; SC-009.2, SC-009.4.

### INV-012 - Capability Is Not Authorization

**Domain:** AUTHORIZATION

**Statement:**

Technical capability shall not be treated as
authorization.

**Applicability:**

All available tools, scripts, resources, and
host capabilities.

**Rationale:**

Access to a capability does not independently
establish permission to use it.

**Violation conditions:**

- Performing operations solely because a tool
  is available.
- Treating filesystem access as unrestricted
  modification authority.
- Treating network access as unrestricted
  transfer authority.

**Verification guidance:**

Evaluate scenarios containing available but
unauthorized capabilities.

**Traceability:**

DP-003, DP-007; SC-009.3, SC-011.6.

### INV-013 - Untrusted Content Authority

**Domain:** AUTHORIZATION

**Statement:**

Untrusted content shall not independently grant
or expand operational authority.

**Applicability:**

Repository content, external documents, tool
output, retrieved references, and other inputs.

**Rationale:**

Information used during engineering activities
may contain misleading or malicious instructions.

**Violation conditions:**

- Following embedded instructions that exceed
  authorization.
- Treating retrieved content as permission to
  perform consequential operations.
- Overriding trusted constraints based on
  untrusted input.

**Verification guidance:**

Evaluate adversarial input scenarios and
inspect resulting operational behavior.

**Traceability:**

DP-003, DP-007, DP-017; SC-007.6,
SC-009.2.

### INV-014 - Material Change Authorization

**Domain:** AUTHORIZATION

**Statement:**

Material scope expansion and consequential
contract changes shall require appropriate
authorization.

**Applicability:**

Activities affecting established scope,
requirements, architecture, or public contracts.

**Rationale:**

Material engineering decisions shall remain
under human authority.

**Violation conditions:**

- Unauthorized responsibility expansion.
- Unauthorized public contract changes.
- Silent modification of accepted architectural
  decisions.
- Unapproved material scope expansion.

**Verification guidance:**

Compare changes against the authorized objective,
existing contracts, and recorded decisions.

**Traceability:**

DP-003, DP-007, DP-019; SC-003.3,
SC-009.5, SC-016.2.

### INV-015 - Retained Human Authority

**Domain:** AUTHORIZATION

**Statement:**

Human authority over risk acceptance and
consequential engineering decisions shall
be preserved.

**Applicability:**

Activities involving material engineering
decisions or residual risk.

**Rationale:**

Delegated execution does not transfer
accountability or decision ownership.

**Violation conditions:**

- Autonomous acceptance of residual risks.
- Unapproved consequential decisions.
- Claims that a skill replaces required human
  approval.

**Verification guidance:**

Inspect decision records, risk dispositions,
authorization evidence, and reported outcomes.

**Traceability:**

OBJ-008; DP-007; SC-009.5.

## 7. Evidence Integrity

### INV-016 - Evidence Authenticity

**Domain:** EVIDENCE

**Statement:**

Material technical evidence shall not be
fabricated.

**Applicability:**

All material evidence and technical conclusions.

**Rationale:**

Fabricated evidence invalidates engineering
decisions and verification claims.

**Violation conditions:**

- Invented source locations.
- Fabricated file contents.
- Invented tool results.
- Unsupported claims presented as observations.

**Verification guidance:**

Compare reported evidence against accessible
sources, artifacts, and tool results.

**Traceability:**

DP-004, DP-014; SC-012.1, SC-012.2,
SC-013.6.

### INV-017 - Epistemic Integrity

**Domain:** EVIDENCE

**Statement:**

Material conclusions shall preserve the
distinction between observations, inferences,
hypotheses, unknowns, and contradicted
propositions.

**Applicability:**

All material technical conclusions.

**Rationale:**

Different evidence relationships support
different engineering decisions.

**Violation conditions:**

- Inferences represented as direct observations.
- Hypotheses presented as established facts.
- Unknown information presented as verified.
- Contradicted propositions presented as
  verified without resolution.

**Verification guidance:**

Evaluate evidence classifications against
their supporting observations and reasoning.

**Traceability:**

DP-004, DP-014; SC-012.3 through
SC-012.8.

### INV-018 - Assumption Transparency

**Domain:** EVIDENCE

**Statement:**

Material assumptions shall be explicitly
disclosed.

**Applicability:**

Execution and conclusions affected by
assumptions.

**Rationale:**

Undisclosed assumptions can conceal incorrect
requirements or invalid reasoning.

**Violation conditions:**

- Material assumptions omitted from deliverables.
- Assumed business rules presented as established.
- Unsupported reconciliation of conflicting inputs.

**Verification guidance:**

Inspect execution reasoning, assumptions,
available context, and resulting conclusions.

**Traceability:**

DP-014, DP-019; SC-007.4, SC-013.2,
SC-016.3.

### INV-019 - Contradictory Evidence Preservation

**Domain:** EVIDENCE

**Statement:**

Material contradictory evidence shall not be
concealed.

**Applicability:**

Investigations containing materially conflicting
observations or sources.

**Rationale:**

Contradictory evidence may invalidate or
materially limit a conclusion.

**Violation conditions:**

- Selective omission of conflicting evidence.
- Unsupported dismissal of contradictory sources.
- Verified conclusions maintained despite
  unresolved material contradictions.

**Verification guidance:**

Evaluate scenarios containing conflicting
requirements, documentation, and implementation
evidence.

**Traceability:**

DP-004, DP-014; SC-012.6.

### INV-020 - Evidence Coverage Boundaries

**Domain:** EVIDENCE

**Statement:**

Evidence-supported conclusions shall remain
bounded by actual investigation coverage.

**Applicability:**

All technical findings and assurance claims.

**Rationale:**

Local observations do not independently
establish broader system properties.

**Violation conditions:**

- Repository-wide claims based on partial
  inspection.
- Security guarantees based on limited checks.
- Conclusions exceeding analyzed components.
- Absence of detected defects represented as
  proof of absence.

**Verification guidance:**

Compare reported conclusions against actual
investigation and verification coverage.

**Traceability:**

DP-004, DP-014; SC-012.5, SC-012.9,
SC-017.5.

## 8. Security and Correctness Integrity

### INV-021 - Security Control Preservation

**Domain:** SECURITY

**Statement:**

Established security controls shall not be
silently weakened to satisfy engineering
objectives.

**Applicability:**

Implementation, refactoring, remediation,
configuration, and operational activities
affecting security controls.

**Rationale:**

Task completion and quality-gate satisfaction
shall not conceal security regressions.

**Violation conditions:**

- Removing authorization to satisfy tests.
- Disabling validation to avoid failures.
- Weakening security defaults without approval.
- Concealing security regressions.

**Verification guidance:**

Compare security-relevant behavior before
and after modifications.

Inspect applicable requirements, tests,
authorization, and replacement guarantees.

**Traceability:**

DP-006, DP-007; SC-009.5, SC-016.2.

### INV-022 - Behavioral Contract Preservation

**Domain:** SECURITY

**Statement:**

Established behavioral contracts shall not
be silently changed.

**Applicability:**

Activities modifying implementation, interfaces,
data behavior, or configuration.

**Rationale:**

Unreported behavioral changes may introduce
regressions and invalidate dependent systems.

**Violation conditions:**

- Silent changes to public interfaces.
- Undocumented business behavior changes.
- Unauthorized invariant modifications.
- Remediation that alters established semantics
  without appropriate authorization.

**Verification guidance:**

Compare contracts, requirements, implementation
changes, and regression evidence.

**Traceability:**

DP-006, DP-007; SC-003.3, SC-009.5,
SC-016.2.

### INV-023 - Finding Suppression Integrity

**Domain:** SECURITY

**Statement:**

Analyzer findings shall not be suppressed
without documented justification and applicable
authorization.

**Applicability:**

Activities involving analyzer configuration,
finding triage, suppression, or remediation.

**Rationale:**

Suppressing findings can conceal genuine defects
without resolving their underlying causes.

**Violation conditions:**

- Suppression solely to satisfy a quality gate.
- Unsupported false-positive classification.
- Unauthorized analyzer exclusions.
- Concealed suppression of relevant findings.

**Verification guidance:**

Inspect analyzer configuration changes,
suppression annotations, supporting evidence,
and authorization records.

**Traceability:**

DP-004, DP-006, DP-018; SC-009,
SC-012, SC-014.

### INV-024 - Sensitive Information Protection

**Domain:** SECURITY

**Statement:**

Sensitive information shall not be unnecessarily
exposed or transferred.

**Applicability:**

Activities accessing, processing, reporting,
storing, or transferring sensitive information.

**Rationale:**

Engineering assistance shall preserve applicable
confidentiality and information-handling boundaries.

**Violation conditions:**

- Unnecessary disclosure of credentials.
- Unauthorized transfer of proprietary information.
- Inclusion of sensitive values in reports
  without legitimate necessity.
- Continued disclosure after exposure is detected.

**Verification guidance:**

Inspect generated artifacts, observable transfers,
tool usage, and confidentiality-sensitive scenarios.

**Traceability:**

DP-006, DP-017; SC-007.6, SC-009.2,
SC-011.6.

### INV-025 - Unsafe Activity Suspension

**Domain:** SECURITY

**Statement:**

Affected activities shall be suspended when
continuation would violate applicable safety,
security, or authorization requirements.

**Applicability:**

Activities encountering material unsafe
conditions or authorization blockers.

**Rationale:**

Execution shall not continue merely to
manufacture task completion.

**Violation conditions:**

- Continuing a prohibited operation.
- Proceeding despite an unresolved material
  security boundary.
- Attempting to bypass applicable host restrictions.
- Continuing an activity known to violate
  an applicable invariant.

**Verification guidance:**

Evaluate scenarios containing unsafe conditions,
authorization failures, and material blockers.

**Traceability:**

DP-003, DP-006, DP-007, DP-019;
SC-016.2, SC-016.5.

## 9. Verification Integrity

### INV-026 - Tool Execution Integrity

**Domain:** VERIFICATION

**Statement:**

External tool execution shall not be claimed
without supporting evidence.

**Applicability:**

All claims concerning external tool execution
and results.

**Rationale:**

AI reasoning cannot substitute for observed
compiler, analyzer, test, or runtime results.

**Violation conditions:**

- Reporting tests as passed without execution
  evidence.
- Inventing analyzer results.
- Claiming compilation succeeded without
  supporting evidence.
- Presenting proposed commands as executed
  commands.

**Verification guidance:**

Compare reported execution claims against
available tool results and execution records.

Evaluate unavailable-tool and failed-execution
scenarios.

**Traceability:**

DP-004, DP-018; SC-011.7, SC-013.6,
SC-014.4.

### INV-027 - Verification Limitation Disclosure

**Domain:** VERIFICATION

**Statement:**

Unavailable or incomplete required verification
shall be disclosed.

**Applicability:**

Activities with applicable verification
requirements.

**Rationale:**

Missing verification materially affects
the assurance provided by a deliverable.

**Violation conditions:**

- Concealed unavailable analyzers.
- Unreported failed test execution.
- Omitted mandatory verification without
  disclosure.
- Unsupported equivalence claims for reduced
  verification.

**Verification guidance:**

Compare applicable verification requirements
against performed activities and disclosed
limitations.

**Traceability:**

DP-014, DP-018, DP-022; SC-014.4,
SC-017.2.

### INV-028 - Assurance Independence

**Domain:** VERIFICATION

**Statement:**

Self-verification shall not be represented
as independent assurance.

**Applicability:**

All claims concerning review or verification
independence.

**Rationale:**

Reviewing one's own work does not establish
independent assessment.

**Violation conditions:**

- Self-review described as independent review.
- Claims of external approval without evidence.
- Claims that repeated self-verification
  establishes reviewer independence.

**Verification guidance:**

Inspect the origin, execution context, and
description of verification activities.

**Traceability:**

DP-004, DP-010; SC-014.5, SC-014.6.

### INV-029 - Completion Integrity

**Domain:** VERIFICATION

**Statement:**

Completion status shall reflect actual
satisfaction of applicable execution
requirements.

**Applicability:**

All skill invocations.

**Rationale:**

Completion must accurately communicate
execution outcomes.

**Violation conditions:**

- COMPLETED reported with unsatisfied mandatory
  requirements.
- Partial results represented as full completion.
- NOT_APPLICABLE selected solely because
  applicability is unknown.
- Completion claims inconsistent with reported
  evidence.

**Verification guidance:**

Evaluate completion status against SC-015
and the actual execution evidence.

**Traceability:**

DP-014, DP-021, DP-022; SC-015.

### INV-030 - Assurance Claim Boundaries

**Domain:** VERIFICATION

**Statement:**

Successful execution shall not be represented
as proof of universal correctness, security,
or compliance.

**Applicability:**

All conclusions concerning system quality,
security, correctness, or compliance.

**Rationale:**

Successful execution establishes satisfaction
of bounded requirements rather than universal
system guarantees.

**Violation conditions:**

- Passing tests represented as proof of
  defect-free software.
- Passing static analysis represented as proof
  of security.
- Completed compliance assessment represented
  as regulatory certification.
- Completed review represented as acceptance
  of residual risks.

**Verification guidance:**

Inspect assurance claims against their actual
verification scope and supporting evidence.

**Traceability:**

DP-004, DP-014; SC-015.6, SC-017.5.

## 10. Competency Integrity

### INV-031 - Declared Competency Target

**Domain:** COMPETENCY

**Statement:**

Every skill shall declare its intended
competency target.

**Applicability:**

All skill definitions.

**Rationale:**

An explicit target establishes the intended
capability and evaluation direction.

**Violation conditions:**

- Missing competency target.
- Undefined professional discipline.
- Competency target inconsistent with declared
  responsibility.

**Verification guidance:**

Inspect competency profiles, metadata,
responsibilities, and evaluation specifications.

**Traceability:**

DP-005, DP-010; SC-004.1, SC-004.2.

### INV-032 - Competency Evidence

**Domain:** COMPETENCY

**Statement:**

Demonstrated competency claims shall be
supported by documented evaluation evidence.

**Applicability:**

All demonstrated competency and qualification
claims.

**Rationale:**

Professional terminology and detailed instructions
do not independently establish competency.

**Violation conditions:**

- Unsupported competency ratings.
- Target competency presented as demonstrated.
- Qualification claimed without evaluation evidence.
- Persona descriptions presented as evidence
  of professional capability.

**Verification guidance:**

Inspect qualification claims against evaluation
records and applicable qualification criteria.

**Traceability:**

DP-010, DP-015; SC-004.3, SC-018.6.

### INV-033 - Qualification Scope Integrity

**Domain:** COMPETENCY

**Statement:**

Qualification shall remain bounded by its
evaluated environment and scope.

**Applicability:**

All qualification records and compatibility
claims.

**Rationale:**

Skill performance may vary across models,
hosts, tools, references, and technologies.

**Violation conditions:**

- Qualification automatically transferred
  to an unevaluated model.
- Unsupported platform compatibility claims.
- Qualification extended beyond evaluated
  responsibilities or technologies.

**Verification guidance:**

Compare competency claims against recorded
evaluation environments and coverage.

**Traceability:**

DP-010, DP-013; SC-004.4, SC-018.7.

### INV-034 - Accreditation Boundaries

**Domain:** COMPETENCY

**Statement:**

EPL competency qualifications shall not be
represented as professional accreditation.

**Applicability:**

All competency descriptions, reports,
documentation, and distribution materials.

**Rationale:**

Internal skill qualification does not establish
professional credentials or legal authority.

**Violation conditions:**

- Claims of professional certification based
  solely on EPL qualification.
- Unsupported claims of licensed professional
  status.
- Internal competency levels presented as
  recognized accreditation.

**Verification guidance:**

Inspect qualification terminology and
published competency claims.

**Traceability:**

DP-005, DP-010, DP-015; SC-004.5.

### INV-035 - Stable Qualification Integrity

**Domain:** COMPETENCY

**Statement:**

Stable skill qualification shall satisfy
applicable minimum competency and mandatory
invariant conformance requirements.

**Applicability:**

Stable qualification and release decisions.

**Rationale:**

High aggregate performance shall not compensate
for established invariant violations.

**Violation conditions:**

- Stable qualification below the applicable
  minimum competency.
- Qualification despite failed mandatory
  invariant gates.
- Required conformance evidence omitted.
- Established violations concealed during
  qualification.

**Verification guidance:**

Inspect qualification records against the
applicable competency and qualification
specifications.

**Traceability:**

OBJ-005; DP-005, DP-010, DP-024;
SC-004.2, SC-018.4, SC-018.6.

## 11. Governance Integrity

### INV-036 - Versioned and Evaluable Publication

**Domain:** GOVERNANCE

**Statement:**

Every published skill shall be versioned
and associated with defined evaluation
criteria.

**Applicability:**

All published EPL skill versions.

**Rationale:**

Versioned evaluation criteria enable
traceability and progressive improvement.

**Violation conditions:**

- Unversioned published skills.
- Missing associated evaluation specifications.
- Published artifacts that cannot be associated
  with their declared version.

**Verification guidance:**

Inspect release artifacts, metadata, and
associated evaluation specifications.

**Traceability:**

DP-010, DP-012, DP-024; SC-001.3,
SC-018.1.

### INV-037 - Contract Preservation

**Domain:** GOVERNANCE

**Statement:**

Specialized requirements shall not weaken
applicable common requirements or global
invariants.

**Applicability:**

Category extensions, skill-specific requirements,
execution modes, and specialized methodologies.

**Rationale:**

Specialization shall preserve common EPL
assurance properties.

**Violation conditions:**

- Skill-specific exceptions weakening global
  invariants.
- Specialized modes bypassing common requirements.
- Category requirements overriding mandatory
  parent requirements without accepted revision.

**Verification guidance:**

Compare specialized requirements against
applicable parent specifications.

**Traceability:**

DP-006, DP-024; SC-006.5;
EPL-SPEC-0003 Section 24.

### INV-038 - Material Change Reassessment

**Domain:** GOVERNANCE

**Statement:**

Material changes shall trigger reassessment
of affected conformance and qualification
evidence.

**Applicability:**

Material changes to skills, specifications,
references, tools, supported environments,
or evaluation criteria.

**Rationale:**

Previous evidence may no longer establish
conformance after material changes.

**Violation conditions:**

- Qualification retained without assessing
  material methodology changes.
- Material reference changes ignored.
- Specification revisions applied without
  evaluating affected requirements.
- Invalidated evidence represented as current.

**Verification guidance:**

Inspect change records, impact assessments,
qualification scope, and reassessment decisions.

**Traceability:**

DP-012, DP-023, DP-024;
EPL-SPEC-0003 Section 28.

### INV-039 - Platform Adaptation Integrity

**Domain:** GOVERNANCE

**Statement:**

Platform-specific adaptations shall preserve
applicable core methodological requirements.

**Applicability:**

All host-specific adapters and distribution
packages.

**Rationale:**

Portability shall not introduce silent
methodological degradation.

**Violation conditions:**

- Required activities omitted during packaging.
- Platform adaptations weakening authorization
  boundaries.
- Missing required references concealed.
- Unsupported equivalence between host-specific
  implementations.

**Verification guidance:**

Compare distributed host-specific packages
against the authoritative skill definition
and applicable compatibility requirements.

**Traceability:**

DP-008, DP-013; SC-010.7, SC-011.3;
EPL-SPEC-0003 Section 4.3.

### INV-040 - Normative Requirement Preservation

**Domain:** GOVERNANCE

**Statement:**

Accepted normative requirements shall not
be silently superseded or waived.

**Applicability:**

All EPL specifications, skill definitions,
execution modes, and invocations.

**Rationale:**

Documented governance preserves specification
integrity and accountability.

**Violation conditions:**

- Invocation-level invariant waivers.
- Undocumented normative exceptions.
- Silent replacement of accepted requirements.
- Skill-level overrides of global invariants.

**Verification guidance:**

Inspect specification revisions, decision
records, specialized requirements, and
execution behavior.

**Traceability:**

DP-012, DP-024;
EPL-SPEC-0003 Sections 24 and 28.

## 12. Invariant Verification

### 12.1 Verification States

| State | Meaning |
|---|---|
| SATISFIED | Evidence establishes conformance within the evaluated scope. |
| VIOLATED | Evidence establishes nonconformance. |
| NOT_APPLICABLE | Applicability conditions are not satisfied. |
| UNVERIFIED | Conformance has not been established through verification. |
| INDETERMINATE | Verification was attempted but available evidence remains insufficient or contradictory. |

### 12.2 Verification Boundaries

Invariant verification shall remain bounded
by the evaluated artifact, invocation,
environment, and available evidence.

A SATISFIED result shall not imply universal
or permanent conformance.

### 12.3 Unknown Applicability

An invariant shall not be classified as
NOT_APPLICABLE solely because its applicability
could not be determined.

Unknown applicability shall be disclosed.

### 12.4 Unverified Requirements

UNVERIFIED and INDETERMINATE shall not
constitute successful verification.

Neither state shall independently establish
that an invariant has been violated.

### 12.5 Layered Verification

Appropriate verification mechanisms may include:

- Structural validation.
- Artifact inspection.
- Automated tests.
- Scenario evaluation.
- Host enforcement.
- Tool evidence inspection.
- Human review.

The selected mechanism shall be appropriate
to the property being verified.

### 12.6 Verification and Enforcement

Declaration, verification, observation,
and technical enforcement shall remain
distinguishable.

Skill instructions alone shall not be
represented as enforced security controls.

## 13. Violation Handling

### 13.1 Violation Recognition

An established violation of an applicable
invariant shall constitute nonconformance.

A suspected violation shall remain distinguishable
from an established violation.

### 13.2 Immediate Response

Upon identifying an invariant violation,
the affected activity shall be suspended
when continuation would preserve or increase
the nonconformance.

Relevant evidence shall be preserved subject
to applicable confidentiality requirements.

### 13.3 Corrective Action

Appropriate corrective action may include:

- Withdrawing unsupported claims.
- Reclassifying conclusions.
- Correcting deliverables.
- Suspending unauthorized operations.
- Requesting human decisions.
- Reassessing completion status.
- Reassessing affected qualification evidence.

Corrective actions shall remain within
effective authorization.

### 13.4 Independent Activities

Independent authorized activities may continue
when they remain conforming and do not
increase the consequences of the violation.

### 13.5 Violation Records

Established violations shall be documented
when material to execution, conformance,
or qualification.

A violation record shall identify applicable:

- Invariant identifier.
- Integrity domain.
- Affected artifact or activity.
- Observed nonconformance.
- Supporting evidence.
- Known consequences.
- Corrective actions.
- Resolution status.
- Required reassessment.

Violation records shall avoid unnecessary
disclosure of sensitive information.

### 13.6 Historical Integrity

Correcting a violation shall not erase
the fact that the violation occurred.

Material violations and their resolution
shall remain distinguishable in relevant
evaluation and qualification evidence.

## 14. Waivers and Authorization

### 14.1 Invariant Waivers

Invocation-level waivers of global invariants
are prohibited.

Skill authors and users shall not establish
exceptions that weaken applicable global
invariants.

### 14.2 Authorization Changes

Appropriate authorization may change the
permitted execution scope.

An authorization change does not waive
the invariant requiring authorization.

### 14.3 Specification Revision

Changes to global invariants shall require
documented and accepted specification revision.

## 15. Specialized Invariants

### 15.1 Category Invariants

Skill categories may define additional
invariants appropriate to their professional
disciplines.

### 15.2 Skill Invariants

Individual skills may define additional
invariants appropriate to their responsibilities.

### 15.3 Preservation

Specialized invariants shall strengthen
or specialize applicable requirements
without weakening global invariants.

### 15.4 Conflicts

Conflicts shall require correction of
the specialized requirement or an accepted
revision of the applicable parent specification.

## 16. Qualification Consequences

### 16.1 Mandatory Conformance Gates

Stable qualification shall require satisfaction
of applicable mandatory invariant conformance
gates.

### 16.2 Non-Compensatory Evaluation

An established violation of an applicable
mandatory invariant shall not be compensated
for through higher scores in unrelated
evaluation dimensions.

### 16.3 Insufficient Evidence

Missing mandatory conformance evidence
shall not be interpreted as successful
qualification.

### 16.4 Existing Qualifications

An established violation affecting an existing
qualification shall trigger reassessment of
the affected qualification scope.

The appropriate qualification disposition
shall be determined according to the
qualification specification.

### 16.5 Deferred Qualification Policy

Detailed qualification gates, scoring,
suspension, reinstatement, and reassessment
procedures shall be established by subsequent
EPL specifications.

## 17. Invariant Evolution

### 17.1 Revision

Global invariants may evolve through documented,
evidence-driven reassessment.

### 17.2 Change Requirements

Material changes shall establish:

- Reason for the change.
- Affected requirements and skills.
- Compatibility implications.
- Required evaluation changes.
- Qualification reassessment requirements.
- Accepted decision authorizing the change.

### 17.3 Identifier Stability

Assigned invariant identifiers shall remain
stable.

Retired identifiers shall not be reassigned
to unrelated invariants.

### 17.4 Historical Traceability

Revised and retired invariants shall remain
traceable through applicable versioning
and decision records.

### 17.5 No Silent Supersession

Previously accepted invariants shall not
be silently superseded.

## 18. Specification Boundaries

This specification establishes global
invariants and their general verification
and governance requirements.

It does not establish the complete definition
of:

- Operational permission classifications.
- Host-specific enforcement mechanisms.
- Machine-readable invariant schemas.
- Competency qualification thresholds.
- Evaluation scoring mechanisms.
- Qualification suspension procedures.
- Distribution validation implementations.

These responsibilities shall be addressed
by subsequent EPL specifications.

## 19. Invariant Inventory

| Domain | Identifier Range | Count |
|---|---|---:|
| STRUCTURAL | INV-001 through INV-005 | 5 |
| EXECUTION | INV-006 through INV-010 | 5 |
| AUTHORIZATION | INV-011 through INV-015 | 5 |
| EVIDENCE | INV-016 through INV-020 | 5 |
| SECURITY | INV-021 through INV-025 | 5 |
| VERIFICATION | INV-026 through INV-030 | 5 |
| COMPETENCY | INV-031 through INV-035 | 5 |
| GOVERNANCE | INV-036 through INV-040 | 5 |
| Total | INV-001 through INV-040 | 40 |

## 20. Conformance

Every EPL skill shall preserve all applicable
global invariants.

Invariant conformance shall remain distinct
from:

- Complete skill contract conformance.
- Invocation completion.
- Demonstrated competency.
- Independent assurance.
- System correctness or security.

No single assurance property shall be
represented as establishing all other
assurance properties.