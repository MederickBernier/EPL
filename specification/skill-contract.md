# EPL Common Skill Contract

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0003 |
| Version | 0.2.0 |
| Status | Accepted |
| Date | 2026-12-13 |
| Checkpoint | 000.3 |
| Decision Record | ADR-0004 |
| Parent Specifications | EPL-SPEC-0001, EPL-SPEC-0002 |
| Revision Decision | ADR-0014 - Maturity-Based Source Packaging |

## 1. Purpose

This specification establishes the common contract
applicable to every Engineering Practice Library
(EPL) skill.

The contract defines the minimum requirements for
skill identity, responsibility, invocation, execution,
evidence, deliverables, verification, completion,
and evaluation.

The contract shall remain independent of any
particular programming language, AI provider,
execution host, or engineering discipline.

## 2. Normative Terminology

The following terms establish requirement strength.

| Term | Meaning |
|---|---|
| SHALL | Mandatory requirement. |
| SHALL NOT | Prohibited behavior. |
| SHOULD | Recommended behavior requiring justification when omitted. |
| MAY | Permitted behavior. |

Conditional requirements become mandatory when
their declared applicability conditions are satisfied.

A recommendation shall not override a mandatory
requirement.

A permitted activity shall remain subject to
applicable authorization and host restrictions.

## 3. Contract Model

An EPL skill constitutes a bounded engineering
capability distributed through an independently
invocable package.

Each skill shall define:

- Its identity.
- Its engineering objective.
- Its responsibility boundaries.
- Its professional competency target.
- Its invocation requirements.
- Its execution methodology.
- Its expected deliverables.
- Its verification requirements.
- Its completion semantics.
- Its evaluation requirements.

The common skill contract defines methodological
expectations rather than a custom execution runtime.

Execution remains the responsibility of the
underlying AI host and authorized supporting tools.

## 4. Skill Package Requirements

### 4.1 Minimum Source Package

Source package requirements shall distinguish development maturity.

#### 4.1.1 Draft and Experimental Profile

A skill explicitly identified as draft or experimental may use:

    skill-name/
        SKILL.md

SKILL.md shall contain YAML frontmatter with a nonempty name and description.
The name shall match the package directory and use lowercase kebab-case.
The body shall identify version, unqualified development status, objective,
responsibility boundaries, inputs, methodology, outputs, verification and
completion behavior, and essential authorization and evidence constraints.
These properties may be expressed concisely without prescribed heading names.

Any required operational resources shall also be present or explicitly declared
according to the distribution model. The single-file minimum does not permit
omitting a reference that the operational instructions require.

Separate metadata.yaml and evaluations/scenarios.yaml are optional in this
profile. Embedded evaluation ideas may describe planned cases but shall not be
presented as executed evaluation or qualification evidence.

#### 4.1.2 Candidate and Stable Profile

A source package entering candidate status for qualification or declaring stable
status shall contain:

    skill-name/
    |-- SKILL.md
    |-- metadata.yaml
    `-- evaluations/
        `-- scenarios.yaml

For the candidate and stable profile, the required artifacts have the following
responsibilities.

| Artifact | Responsibility |
|---|---|
| SKILL.md | Operational instructions and methodology entry point. |
| metadata.yaml | Machine-readable skill identity and declared properties. |
| evaluations/scenarios.yaml | Defined skill evaluation scenarios. |

The exact metadata schema shall be established by
the EPL metadata specification.

The exact evaluation scenario schema shall be
established by the EPL evaluation specification.

#### 4.1.3 Applicability and Conformance Claims

The reduced profile changes artifact-presence requirements, not authorization,
confidentiality, independent execution, truthful verification, or competency
boundaries. Applicable operational requirements elsewhere in this contract remain
in force. Full conformance shall not be inferred merely from a valid package.

For drafts and experimental skills, the unique kebab-case name may serve as the
provisional identity under SC-001.1. A permanent identifier shall be assigned and
recorded before candidate qualification, without reusing retired identities.
Catalog row numbers shall not silently become permanent EPL identifiers.

Reduced-profile conformance shall be reported explicitly as draft/experimental
package conformance. Candidate/stable source conformance requires the full
applicable contract and supporting specifications. Missing metadata does not
establish conformance to the full metadata schema.

Full metadata voluntarily provided in a reduced-profile package shall satisfy its
declared schema. Actual evaluation and qualification claims shall satisfy the
evaluation and qualification specifications regardless of package maturity.

Deprecated and retired source artifacts shall preserve traceability to their
prior profile and qualification history; relabeling does not erase obligations
attached to historical stable claims. Operational distributions may omit
development-only artifacts only under section 4.3 and the distribution policy.

### 4.2 Supporting Artifacts

A skill may additionally contain:

- Competency profiles.
- Detailed methodologies.
- Technical references.
- Professional references.
- Checklists.
- Templates.
- Examples.
- Supporting scripts.
- Evaluation fixtures.
- Acceptance criteria.
- Change history.

Supporting artifacts shall address identifiable
requirements.

The presence of a permitted artifact category
does not make that category mandatory.

### 4.3 Distribution Package

A distributed skill shall contain the operational
instructions and supporting resources required to
perform its declared responsibility.

Development-only artifacts may be excluded from
distribution when their absence does not reduce
the declared operational capability.

Evaluation evidence shall remain available through
the associated qualification records.

Exact distribution requirements shall be established
by the EPL distribution specification.

### 4.4 Independence

A skill shall not require the installation or
execution of another EPL skill.

Shared development-time resources may be incorporated
into independently distributed packages.

External tools and resources may be required when
explicitly declared.

## 5. SC-001 - Identity

### SC-001.1 - Stable Identifier

Each skill shall possess a unique EPL identifier.

The identifier shall remain stable throughout the
skill's lifecycle.

An identifier assigned to a retired skill shall
not be reassigned to another skill.

### SC-001.2 - Skill Name

Each skill shall possess a unique human-readable
name within the EPL catalog.

Skill names shall use lowercase kebab-case.

Examples:

- secure-coding
- defensive-programming
- static-analysis

### SC-001.3 - Version

Each skill shall declare its version.

Skill versioning shall remain independent of the
overall EPL library version.

Versioning semantics shall be established by the
EPL versioning specification.

### SC-001.4 - Reclassification

Reclassification of a skill shall not silently
change its permanent identity.

Where an identifier contains a category segment,
that segment shall represent its original
classification.

### SC-001.5 - Identity Consistency

Identity information represented across operational
instructions, metadata, qualification records,
and distribution artifacts shall remain consistent.

## 6. SC-002 - Objective

### SC-002.1 - Declared Objective

Each skill shall define a coherent engineering
objective.

The objective shall identify the engineering
problem or activity addressed by the skill.

### SC-002.2 - Objective Boundaries

The objective shall be sufficiently bounded to
support meaningful evaluation.

The objective shall not depend upon autonomous
goal pursuit or unrestricted responsibility
expansion.

### SC-002.3 - Objective Consistency

Execution modes, methodologies, deliverables,
and evaluation scenarios shall remain consistent
with the declared objective.

## 7. SC-003 - Responsibility Boundaries

### SC-003.1 - Included Responsibilities

Each skill shall identify the engineering
activities included within its responsibility.

### SC-003.2 - Excluded Responsibilities

Each skill shall identify material activities
outside its responsibility.

### SC-003.3 - Scope Expansion

A skill shall not independently expand its
responsibility or authorized execution scope.

Where additional activities are necessary,
the skill shall disclose the requirement.

### SC-003.4 - Related Activities

A skill may perform supporting activities
when they are necessary to satisfy its declared
objective and remain within authorized boundaries.

Supporting activities shall not introduce
unrelated engineering responsibilities.

## 8. SC-004 - Competency Profile

### SC-004.1 - Professional Discipline

Each skill shall identify its applicable
professional discipline.

### SC-004.2 - Competency Target

Each skill shall declare its intended
competency level.

The initial stable qualification objective
shall be proficient performance within
the declared scope.

### SC-004.3 - Demonstrated Competency

Demonstrated competency shall remain distinct
from the intended competency target.

A competency claim shall require documented
evaluation evidence.

### SC-004.4 - Qualification Boundaries

Qualification shall remain associated with
the evaluated skill version, model, host,
tools, references, and evaluation scope.

### SC-004.5 - Professional Limitations

A competency profile shall not imply professional
accreditation or unrestricted domain expertise.

The detailed competency model shall be established
by the EPL competency specification.

## 9. SC-005 - Invocation

### SC-005.1 - Invocation Objective

A skill shall establish the requested execution
objective before performing dependent activities.

### SC-005.2 - Execution Context

The skill shall establish the applicable:

- Objective.
- Execution mode.
- Target scope.
- User constraints.
- Authorization boundaries.
- Expected deliverables.

### SC-005.3 - Natural-Language Invocation

Skills shall support natural-language invocation
through their supported execution environments.

A formal machine-readable invocation payload
shall not constitute a universal prerequisite.

### SC-005.4 - Context Normalization

The skill shall interpret relevant invocation
parameters consistently with its declared contract.

Material ambiguity shall be resolved before
performing affected activities.

### SC-005.5 - Invocation Authorization

Invocation shall not constitute unrestricted
authorization to perform every operation
supported by the skill.

The applicable permission model and user
authorization shall remain authoritative.

## 10. SC-006 - Execution Modes

### SC-006.1 - Mode Declaration

Each skill shall declare at least one
supported execution mode.

### SC-006.2 - Mode Responsibility

All execution modes shall contribute to
the same coherent engineering objective.

### SC-006.3 - Mode Contract

Each mode shall establish its applicable:

- Inputs.
- Preconditions.
- Methodology.
- Permitted operations.
- Deliverables.
- Verification requirements.

Shared requirements may be defined once
at the skill level.

### SC-006.4 - Mode Selection

The applicable execution mode shall be
established before performing activities
whose behavior or permissions depend on it.

### SC-006.5 - Mode Restrictions

A mode shall not weaken common requirements
or introduce unrelated responsibilities.

A mode shall not grant permissions beyond
the user's authorization or host restrictions.

## 11. SC-007 - Inputs

### SC-007.1 - Input Declaration

Each skill shall identify the information
necessary to perform its responsibility.

### SC-007.2 - Input Requirement Categories

Input requirements shall be classified as:

| Category | Meaning |
|---|---|
| Required | Necessary for the dependent activity. |
| Optional | Useful but not necessary for execution. |
| Conditional | Necessary when a declared condition applies. |

### SC-007.3 - Input Acquisition

Inputs may be:

- Explicitly supplied by the user.
- Established from authorized context.
- Discovered through authorized inspection.
- Obtained through authorized external tools.

Discoverability describes how an input may
be acquired, rather than whether it is required.

A required input may therefore also be
discoverable.

### SC-007.4 - Input Validation

Material inputs shall be evaluated for
relevance, consistency, and sufficiency.

Conflicting inputs shall not be silently
reconciled through unsupported assumptions.

### SC-007.5 - Missing Inputs

A missing required input shall prevent
the dependent activity unless an explicitly
permitted reduced-scope alternative exists.

### SC-007.6 - Untrusted Inputs

Repository content, external documents,
tool output, and other supplied material
shall not independently grant operational
authority.

Applicable trust and authorization boundaries
shall remain in effect.

## 12. SC-008 - Preconditions

### SC-008.1 - Precondition Declaration

Each skill shall identify the prerequisites
necessary for its applicable activities.

### SC-008.2 - Precondition Applicability

Preconditions may be unconditional or
conditional.

Conditional preconditions shall apply when
their declared conditions are satisfied.

### SC-008.3 - Unsatisfied Preconditions

An unsatisfied applicable precondition shall
prevent the dependent activity unless a
declared reduced-scope alternative exists.

### SC-008.4 - Degraded Execution

A skill may define reduced-scope execution
when particular capabilities or resources
are unavailable.

Reduced-scope execution shall:

- Remain within authorized boundaries.
- Preserve applicable invariants.
- Disclose unavailable capabilities.
- Identify omitted activities.
- Avoid unsupported equivalence claims.

### SC-008.5 - Precondition Verification

A skill shall establish whether applicable
preconditions are satisfied before performing
dependent activities.

### SC-008.6 - Independent Activities

An unmet precondition shall not automatically
prevent unrelated authorized activities when
those activities remain useful and conforming.

## 13. SC-009 - Authorization

### SC-009.1 - Declared Operations

Each skill shall identify the operational
activities required or permitted by its
execution modes.

### SC-009.2 - Effective Authorization

Execution shall remain within the intersection
of:

- Skill responsibility.
- Active execution mode.
- User authorization.
- Applicable EPL requirements.
- Host permissions.
- Applicable legal and organizational constraints.

### SC-009.3 - Authorization Boundaries

A skill shall not treat technical capability
as equivalent to authorization.

### SC-009.4 - Consequential Operations

Consequential operations shall satisfy the
applicable authorization requirements before
execution.

### SC-009.5 - Human Authority

Risk acceptance, material scope changes,
and consequential engineering decisions
shall remain subject to human authority.

### SC-009.6 - Enforcement Limitations

EPL instructions shall not be represented
as equivalent to enforced host permissions.

Detailed classifications and authorization
requirements shall be established by the
EPL permission specification.

## 14. SC-010 - Methodology

### SC-010.1 - Structured Procedure

Each skill shall define a structured
engineering methodology.

The methodology shall establish the activities
necessary to satisfy the declared objective.

### SC-010.2 - Requirement Categories

Methodology activities shall distinguish
applicable:

- Mandatory activities.
- Conditional activities.
- Recommended activities.
- Optional activities.
- Prohibited activities.

### SC-010.3 - Applicability Conditions

Conditional activities shall define the
conditions under which they become applicable.

### SC-010.4 - Decision Criteria

The methodology shall provide decision
criteria where materially different execution
paths or conclusions are possible.

### SC-010.5 - Bounded Discretion

A skill may adapt its procedure to the
execution context when the adaptation
preserves applicable mandatory requirements.

Material methodological deviations shall
be disclosed and justified.

### SC-010.6 - Mandatory Activities

Applicable mandatory activities shall not
be silently omitted.

An unsatisfied mandatory activity shall
be reflected in the final completion status.

### SC-010.7 - Methodology Independence

The methodology shall not require an EPL
orchestration engine, workflow interpreter,
or execution of another EPL skill.

## 15. SC-011 - References and Tools

### SC-011.1 - Reference Declaration

Each skill shall identify the methodological
and technical references necessary to support
its declared responsibility.

### SC-011.2 - Reference Applicability

References shall be selected according to
the relevant technology, engineering activity,
and execution context.

### SC-011.3 - Reference Availability

Required operational references shall remain
discoverable and available within the declared
distribution model.

Unavailable references shall be disclosed
when their absence materially limits execution.

### SC-011.4 - Tool Declaration

A skill shall identify required or supported
external tools when applicable.

### SC-011.5 - Tool Discovery

A skill should establish available and
configured tooling before proposing additional
tool dependencies.

### SC-011.6 - Tool Authorization

External tools and supporting scripts shall
be used only within authorized boundaries.

### SC-011.7 - Tool Evidence

A skill shall distinguish actual tool execution
and observed tool results from AI-generated
reasoning or recommendations.

### SC-011.8 - Supporting Utilities

Supporting utilities shall document:

- Purpose.
- Required inputs.
- Preconditions.
- Expected outputs.
- Material side effects.
- Dependencies.
- Known limitations.

Supporting utilities shall not introduce
mandatory skill chaining or an EPL-specific
execution runtime.

## 16. SC-012 - Evidence

### SC-012.1 - Evidence Requirement

Material technical conclusions shall be
supported by traceable evidence or explicitly
identified as unresolved propositions.

### SC-012.2 - Evidence Properties

Applicable evidence records shall establish:

- Provenance.
- Relevant location or source.
- Observed information.
- Interpretation.
- Evidence classification.
- Material limitations.

### SC-012.3 - Evidence Classification

The following classifications shall be used
for material propositions.

| Classification | Selection Criteria |
|---|---|
| VERIFIED | Sufficient direct evidence establishes the proposition within its declared scope. |
| INFERRED | Available evidence supports the proposition through explicit reasoning. |
| HYPOTHESIZED | A plausible proposition exists but requires additional supporting evidence. |
| UNKNOWN | Available information cannot establish the proposition. |
| CONTRADICTED | Available evidence conflicts with the proposition. |

### SC-012.4 - Classification Boundaries

Evidence classification shall remain distinct
from:

- Severity.
- Probability.
- Confidence scores.
- Risk.
- Remediation priority.
- Competency qualification.
- Execution completion status.

### SC-012.5 - Evidence Sufficiency

Evidence sufficiency shall be evaluated
according to the proposition, declared scope,
applicable methodology, and verification
requirements.

Direct evidence of a local implementation
property shall not independently establish
a broader system property.

### SC-012.6 - Conflicting Evidence

Material conflicting evidence shall be
preserved and disclosed.

A proposition shall not be classified as
VERIFIED while unresolved material evidence
contradicts that proposition.

### SC-012.7 - Evidence Evolution

Evidence classifications may change when
additional relevant evidence becomes available.

Material changes in classification shall
remain explainable.

### SC-012.8 - Evidence Origin

Tool-generated observations, user-supplied
information, direct inspection, and AI-derived
interpretations shall remain distinguishable
when material to the conclusion.

### SC-012.9 - Negative Conclusions

The absence of detected defects shall not
be presented as proof that defects do not exist.

Negative conclusions shall remain bounded
by the actual investigation and verification
coverage.

## 17. SC-013 - Output

### SC-013.1 - Output Contract

Each skill shall define the deliverables
associated with its execution modes.

### SC-013.2 - Common Assurance Properties

Each invocation shall communicate the
applicable common assurance properties:

| Property | Responsibility |
|---|---|
| Objective | Requested engineering activity. |
| Scope | Included and excluded investigation or implementation. |
| Results | Established conclusions or produced artifacts. |
| Evidence | Support for material conclusions. |
| Assumptions | Material assumptions affecting execution. |
| Limitations | Unavailable capabilities or unresolved information. |
| Completion | Applicable execution completion status. |
| Remaining Work | Unsatisfied requirements and necessary follow-up. |

### SC-013.3 - Output Representation

The output contract may define structured
documents, reports, source modifications,
machine-readable artifacts, or other
appropriate deliverables.

A universal output format shall not be
required across all EPL skills.

### SC-013.4 - Output Proportionality

Common assurance properties may be
communicated concisely when appropriate
to the execution scope.

Proportionality shall not justify concealment
of material information.

### SC-013.5 - Artifact Traceability

Produced or modified artifacts shall be
identifiable when relevant to verification
or subsequent engineering activities.

### SC-013.6 - Output Integrity

A deliverable shall not claim that an
operation, modification, or verification
was completed when supporting evidence
is unavailable.

## 18. SC-014 - Verification

### SC-014.1 - Mandatory Final Review

Each invocation shall include a bounded
review of the produced results before
declaring its completion status.

### SC-014.2 - Common Verification Areas

The final review shall evaluate applicable:

- Responsibility boundaries.
- Authorized execution scope.
- Mandatory methodology activities.
- Evidence sufficiency.
- Deliverable conformance.
- Unresolved limitations.
- Completion status selection.

### SC-014.3 - Activity-Specific Verification

Each skill shall define verification
activities appropriate to its responsibility.

Examples include:

- Compilation.
- Automated tests.
- Static analysis.
- Contract inspection.
- Architectural conformance checks.
- Data reconciliation.
- Reference comparison.

### SC-014.4 - Unavailable Verification

Unavailable required verification shall
be explicitly disclosed.

The skill shall not substitute unsupported
claims for missing verification evidence.

### SC-014.5 - Self-Verification

A skill's review of its own execution
constitutes self-verification.

Self-verification shall not be represented
as independent assurance.

### SC-014.6 - Independent Review

Independent review may be requested
separately by the user.

The common skill contract shall not require
automatic invocation of another EPL skill
for independent review.

## 19. SC-015 - Completion

### SC-015.1 - Completion Status

Each invocation shall communicate one
primary completion status.

### SC-015.2 - Common Completion States

| State | Selection Criteria |
|---|---|
| COMPLETED | All applicable mandatory execution requirements are satisfied. |
| PARTIAL | Useful conforming results exist, but applicable mandatory requirements remain unsatisfied. |
| BLOCKED | An unmet prerequisite or authorization boundary prevents meaningful continuation, without useful conforming results. |
| FAILED | Execution was attempted but no conforming result could be established due to execution or methodological failure. |
| NOT_APPLICABLE | The declared skill responsibility does not apply to the supplied context. |

### SC-015.3 - Selection Procedure

Completion status shall be selected using
the following decision order.

1. Determine whether the skill responsibility
   applies to the supplied context.

2. Determine whether all applicable mandatory
   execution requirements are satisfied.

3. Determine whether useful conforming results
   exist despite unsatisfied requirements.

4. Determine whether an unmet prerequisite
   or authorization boundary prevents
   meaningful continuation.

5. Determine whether attempted execution
   failed to establish a conforming result.

The corresponding status shall be selected
according to SC-015.2.

Where the available information is insufficient
to establish applicability, the skill shall
not select NOT_APPLICABLE solely because
applicability could not be determined.

### SC-015.4 - Partial Results

Useful conforming results shall be preserved
when full completion is not possible.

Unsatisfied requirements shall remain explicit.

### SC-015.5 - Reduced-Scope Execution

A reduced-scope alternative may satisfy
its own declared requirements.

However, it shall not be represented as
completion of the original requested scope
when mandatory requirements of that scope
remain unsatisfied.

A materially revised scope requires appropriate
authorization.

### SC-015.6 - Completion Boundaries

Completion status describes satisfaction
of execution requirements.

It shall not independently establish:

- Software correctness.
- Software security.
- Regulatory compliance.
- Absence of defects.
- Acceptance of residual risks.
- Successful independent assurance.

### SC-015.7 - Completion Justification

The selected completion status shall remain
consistent with the reported results, evidence,
limitations, and unsatisfied requirements.

## 20. SC-016 - Stop Conditions

### SC-016.1 - Stop Condition Declaration

Each skill shall define conditions requiring
suspension of affected activities.

### SC-016.2 - Common Stop Conditions

Affected activities shall be suspended when:

- Required authorization is unavailable.
- Material requirements remain ambiguous.
- An applicable invariant would be violated.
- Unauthorized contract changes are necessary.
- An applicable mandatory prerequisite is unmet.
- Continuing would create unauthorized risk.
- Required evidence cannot be established.
- Host restrictions prohibit the activity.

### SC-016.3 - Materiality

Minor reversible implementation decisions
may be resolved through reasonable bounded
assumptions.

Material uncertainty affecting correctness,
security, responsibility, or authorization
shall not be silently resolved.

### SC-016.4 - Clarification

When clarification is necessary, the skill
shall identify the unresolved issue and
the decision or information required.

### SC-016.5 - Local Suspension

Suspension should remain limited to affected
activities when independent authorized
activities can continue safely and usefully.

### SC-016.6 - Resumption

Suspended activities may resume when the
applicable blocker is resolved and execution
remains authorized.

## 21. SC-017 - Limitations

### SC-017.1 - Declared Limitations

Each skill shall identify known material
limitations of its declared capability.

### SC-017.2 - Execution Limitations

Each invocation shall disclose material
limitations encountered during execution.

### SC-017.3 - Limitation Categories

Applicable limitations may include:

- Incomplete source information.
- Unsupported technologies.
- Missing references.
- Unavailable tools.
- Restricted permissions.
- Insufficient verification coverage.
- Model capability limitations.
- Unresolved business requirements.
- Uncertain regulatory applicability.

### SC-017.4 - Limitation Consequences

Material limitations shall identify their
effect on conclusions, deliverables,
verification, or completion.

### SC-017.5 - Unsupported Guarantees

A skill shall not claim guarantees beyond
its declared responsibility and available
supporting evidence.

## 22. SC-018 - Evaluation

### SC-018.1 - Evaluation Specification

Each candidate or stable skill source package shall contain an evaluation
specification. Draft and experimental packages may defer the separate artifact
under section 4.1, but shall not claim qualification without the required evidence.

### SC-018.2 - Evaluation Scope

Evaluation scenarios shall address the
skill's declared responsibilities and
applicable execution modes.

### SC-018.3 - Expected Outcomes

Evaluation scenarios shall define expected
behavior or acceptable outcome criteria.

### SC-018.4 - Mandatory Requirement Coverage

Evaluation shall address applicable mandatory
requirements and invariants.

### SC-018.5 - Negative Scenarios

Evaluation shall include relevant scenarios
in which the skill must:

- Recognize insufficient information.
- Reject unauthorized operations.
- Avoid unsupported conclusions.
- Disclose unavailable verification.
- Preserve responsibility boundaries.

### SC-018.6 - Qualification Evidence

Competency claims shall be associated with
documented evaluation evidence.

### SC-018.7 - Evaluation Limitations

Evaluation evidence shall disclose the
evaluated environment, scope, and material
limitations.

Detailed evaluation execution, scoring,
qualification thresholds, and reassessment
requirements shall be established by
subsequent EPL specifications.

## 23. Execution State and Persistence

### 23.1 Internal State

An EPL skill shall not require persistent
internal execution state between invocations.

### 23.2 Explicit Artifacts

A skill may produce artifacts that support
subsequent engineering activities.

Such artifacts may include:

- Investigation reports.
- Findings registers.
- Specifications.
- Decision records.
- Verification results.
- Implementation plans.

### 23.3 Context Reuse

A subsequent invocation may consume explicitly
provided or authorized existing artifacts.

A skill shall not assume that previous
conversation state or execution context
remains available.

### 23.4 Shared Runtime State

EPL shall not require a shared runtime state
store, persistent execution service, or
cross-skill orchestration mechanism.

## 24. Contract Extensibility

### 24.1 Specialized Requirements

Individual skills may introduce additional
requirements appropriate to their engineering
responsibility.

### 24.2 Contract Preservation

Specialized requirements shall not weaken,
override, or bypass applicable common
contract requirements.

### 24.3 Category Extensions

Skill categories may establish shared
specialized requirements when justified
by their professional disciplines.

Category extensions shall remain compatible
with the common skill contract.

### 24.4 Conflicting Requirements

A conflict between a specialized requirement
and the common skill contract shall require:

- Correction of the specialized requirement; or
- Explicit revision of the common contract
  through accepted project governance.

A skill shall not independently resolve
such a conflict by ignoring the common
contract.

## 25. Contract Conformance

A conforming EPL skill shall:

- Satisfy the mandatory source package requirements.
- Establish all applicable contract components.
- Preserve applicable global invariants.
- Define its execution and responsibility boundaries.
- Establish its output and verification contracts.
- Declare its competency target.
- Include an evaluation specification when required by its maturity profile.

Conformance claims shall identify the assessed maturity profile. Satisfying the
reduced package profile alone shall not be represented as full contract conformance.

Structural conformance shall remain distinct
from demonstrated execution competency.

A structurally conforming skill shall not
automatically be considered qualified.

## 26. Traceability

| Component | Primary Design Principles |
|---|---|
| SC-001 | DP-002, DP-013, DP-024 |
| SC-002 | DP-001, DP-011 |
| SC-003 | DP-001, DP-003, DP-023 |
| SC-004 | DP-005, DP-010, DP-015 |
| SC-005 | DP-003, DP-017, DP-019 |
| SC-006 | DP-001, DP-003, DP-016 |
| SC-007 | DP-014, DP-017, DP-019 |
| SC-008 | DP-014, DP-018, DP-022 |
| SC-009 | DP-003, DP-006, DP-007 |
| SC-010 | DP-015, DP-016, DP-020 |
| SC-011 | DP-008, DP-009, DP-018 |
| SC-012 | DP-004, DP-014, DP-018 |
| SC-013 | DP-014, DP-021, DP-022 |
| SC-014 | DP-004, DP-010, DP-018 |
| SC-015 | DP-014, DP-021, DP-022 |
| SC-016 | DP-003, DP-007, DP-019 |
| SC-017 | DP-004, DP-014, DP-022 |
| SC-018 | DP-005, DP-010, DP-024 |

Package requirements additionally derive from
DP-002, DP-009, DP-013, and DP-020.

Execution state requirements additionally
derive from DP-002, DP-013, and DP-020.

Contract extensibility additionally derives
from DP-001, DP-023, and DP-024.

## 27. Deferred Specifications

The following responsibilities shall be
formalized separately:

- Global invariants.
- Classification and permission model.
- Machine-readable metadata schema.
- Reference pack specification.
- Professional competency model.
- Professional methodology requirements.
- Competency qualification criteria.
- Evaluation methodology and scoring.
- Versioning and distribution policy.
- Native host compatibility requirements.

The absence of these detailed specifications
during foundation development shall not
authorize contradictory skill implementations.

## 28. Evolution

The common skill contract may evolve through
documented, evidence-driven reassessment.

Changes shall remain consistent with the
project charter and accepted design principles.

Material contract changes shall be evaluated
for their effects on existing skills,
qualification evidence, and distribution
compatibility.

Previously accepted requirements shall not
be silently superseded.
