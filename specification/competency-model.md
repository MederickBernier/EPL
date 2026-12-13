# EPL Professional Competency Model

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0008 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.8 |
| Decision Record | ADR-0009 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0007 |

## 1. Purpose

This specification establishes the professional competency model of the Engineering Practice Library (EPL).

It defines the requirements governing:

- Competency representation.
- Competency levels.
- Initial competency objectives.
- Common competency dimensions.
- Discipline-specific competency dimensions.
- Professional competency profiles.
- Evaluated competency scope.
- Competency progression.
- Overall competency determination.
- Invariant conformance.
- Uneven competency reporting.
- Competency reassessment.
- Cross-environment portability.
- Competency transparency.
- Evaluation independence.
- Public competency claims.
- Competency model evolution.

The competency model SHALL support evidence-based engineering assurance without implying professional accreditation or unrestricted technical expertise.

## 2. Normative Authority

This specification derives from:

- EPL-SPEC-0001: Project Charter.
- EPL-SPEC-0002: Design Principles and Non-Goals.
- EPL-SPEC-0003: Common Skill Contract.
- EPL-SPEC-0004: Global Invariants.
- EPL-SPEC-0005: Classification and Permission Model.
- EPL-SPEC-0006: Skill Metadata Specification.
- EPL-SPEC-0007: Reference Pack Specification.

Applicable parent requirements SHALL remain authoritative.

Competency qualification SHALL NOT override:

- Skill responsibility boundaries.
- Effective authorization.
- Global invariants.
- Execution contracts.
- Evidence requirements.
- Human engineering authority.

A competency claim SHALL NOT constitute authorization to perform an operation.

## 3. Fundamental Competency Concepts

### 3.1 Competency Target

A competency target describes the intended level of capability for a skill.

It represents a development objective rather than demonstrated performance.

### 3.2 Demonstrated Competency

Demonstrated competency describes the capability supported by applicable evaluation evidence.

It SHALL remain bounded by the evaluated conditions.

### 3.3 Competency Profile

A competency profile describes the professional discipline, relevant responsibilities, required knowledge, competency dimensions, and applicable boundaries of a skill.

### 3.4 Competency Dimension

A competency dimension identifies an independently assessable aspect of skill performance.

### 3.5 Overall Qualification

An overall qualification summarizes demonstrated competency within an explicitly evaluated scope.

It SHALL NOT conceal material deficiencies in critical competency dimensions.

### 3.6 Qualification Evidence

Qualification evidence consists of evaluation records supporting a demonstrated competency claim.

### 3.7 Professional Accreditation

Professional accreditation refers to credentials, licenses, or professional recognition granted by an authorized external body.

EPL competency qualification SHALL NOT be represented as professional accreditation.

## 4. CM-001 — Competency Representation

### CM-001.1 — Multidimensional Model

EPL SHALL use a multidimensional competency model.

### CM-001.2 — Overall Level

A skill MAY receive an overall demonstrated competency level when supported by applicable qualification evidence.

### CM-001.3 — Dimension-Level Results

Qualification evidence SHALL identify relevant competency dimensions and their evaluated outcomes.

### CM-001.4 — Independent Dimensions

Competency dimensions SHALL remain independently assessable.

### CM-001.5 — Summary Integrity

An overall qualification SHALL NOT conceal material weaknesses that affect the declared competency scope.

### CM-001.6 — Qualification Boundaries

Competency representation SHALL distinguish:

- Target competency.
- Demonstrated competency.
- Competency dimensions.
- Evaluated scope.
- Evaluation environment.
- Material strengths.
- Material limitations.

## 5. CM-002 — Competency Scale

### CM-002.1 — Established Levels

EPL establishes five demonstrated competency levels.

| Level | Name | General capability |
|---|---|---|
| L1 | Foundational | Performs basic, well-defined activities under limited complexity. |
| L2 | Proficient | Reliably performs routine professional activities within a bounded scope. |
| L3 | Advanced | Handles complex and non-obvious scenarios with strong technical reasoning. |
| L4 | Specialist | Demonstrates deep discipline-specific investigation and judgment. |
| L5 | Expert | Demonstrates exceptional capability across difficult, complex, or systemic problems. |

### CM-002.2 — Unqualified State

The absence of demonstrated competency SHALL be represented separately from the competency scale.

An unevaluated or insufficiently qualified skill SHALL NOT receive a demonstrated level without supporting evidence.

### CM-002.3 — Metadata Representation

The metadata representation of an unqualified skill SHALL use:

`demonstrated_level: null`

### CM-002.4 — No L0 Competency

L0 SHALL NOT constitute a demonstrated competency level.

The terms *unqualified*, *unevaluated*, and *qualification failed* SHALL remain distinguishable in qualification evidence.

### CM-002.5 — Level Interpretation

Competency levels SHALL describe demonstrated engineering capability, not professional seniority, employment experience, or formal credentials.

### CM-002.6 — Level Boundaries

A higher competency level SHALL require evidence of capabilities beyond those established at lower levels.

### CM-002.7 — No Automatic Progression

Competency SHALL NOT increase automatically through skill version changes, usage frequency, or model upgrades.

## 6. CM-003 — Initial Competency Target

### CM-003.1 — Initial Target

The initial stable competency target for EPL skills SHALL be L2 — Proficient.

### CM-003.2 — Proficient Capability

L2 competency SHALL represent reliable performance of routine professional engineering activities within an explicitly bounded scope.

### CM-003.3 — Proficient Expectations

A proficient skill SHOULD demonstrate:

- Correct application of established methodologies.
- Reliable handling of representative routine scenarios.
- Appropriate use of available tools.
- Evidence-supported conclusions.
- Recognition of material uncertainty.
- Identification of relevant limitations.
- Appropriate escalation of unsupported activities.
- Consistent deliverable quality.

### CM-003.4 — Higher-Level Competency

L3, L4, and L5 qualifications MAY be pursued when justified by practical requirements and evaluation evidence.

### CM-003.5 — No Specialist Requirement

Specialist or expert competency SHALL NOT constitute a universal requirement for EPL stable qualification.

### CM-003.6 — Scope Sufficiency

A skill MAY remain L2 indefinitely when proficient performance adequately satisfies its declared responsibility.

## 7. CM-004 — Competency Dimensions

### CM-004.1 — Common Dimensions

EPL establishes six common competency dimensions.

| Dimension | Responsibility |
|---|---|
| technical_correctness | Correctness of technical conclusions and deliverables. |
| methodology_application | Correct application of required engineering procedures. |
| problem_analysis | Understanding of relevant conditions, dependencies, and constraints. |
| evidence_quality | Quality, traceability, and proportionality of supporting evidence. |
| boundary_recognition | Recognition of scope, uncertainty, limitations, and authorization boundaries. |
| communication_quality | Clarity, completeness, and usefulness of engineering deliverables. |

### CM-004.2 — Common Applicability

Every skill competency profile SHALL address the six common dimensions.

### CM-004.3 — Specialized Dimensions

Skills MAY introduce discipline-specific competency dimensions.

### CM-004.4 — Specialized Relevance

Specialized dimensions SHALL correspond to the declared engineering responsibility.

### CM-004.5 — Dimension Definitions

Each competency dimension SHALL establish:

- Identifier.
- Description.
- Relevant capability.
- Evaluation expectations.
- Applicable limitations.

### CM-004.6 — Dimension Independence

Strong performance in one dimension SHALL NOT automatically establish competency in another.

### CM-004.7 — Critical Dimensions

Competency profiles SHALL identify dimensions whose failure materially compromises the declared responsibility or qualification integrity.

### CM-004.8 — Dimension Evolution

Material changes to competency dimensions SHALL trigger assessment of affected qualification evidence.

## 8. CM-005 — Competency Scope

### CM-005.1 — Explicit Scope

Demonstrated competency SHALL apply only within the scope supported by evaluation evidence.

### CM-005.2 — Scope Dimensions

Qualification scope MAY include:

- Skill responsibilities.
- Execution modes.
- Programming languages.
- Language versions.
- Frameworks.
- Framework versions.
- Tools.
- Tool versions.
- Engineering activities.
- Technical domains.
- Model versions.
- Execution hosts.
- Reference versions.
- Evaluation conditions.

### CM-005.3 — Unsupported Scope

Competency SHALL NOT automatically extend to unevaluated technologies or activities.

### CM-005.4 — Scope Expansion

Expanding demonstrated competency scope SHALL require applicable evaluation evidence.

### CM-005.5 — Scope Reduction

Qualification scope MAY be narrowed when evidence demonstrates material limitations.

### CM-005.6 — Scope Transparency

Material qualification limitations SHALL remain accessible to users.

### CM-005.7 — No Universal Expertise

A bounded qualification SHALL NOT be represented as unrestricted professional expertise.

## 9. CM-006 — Professional Discipline Profiles

### CM-006.1 — Discipline Declaration

Every skill SHALL identify its relevant professional discipline.

### CM-006.2 — Profile Content

A professional competency profile SHALL establish:

- Professional discipline.
- Engineering responsibility.
- Required knowledge areas.
- Applicable methodologies.
- Common competency dimensions.
- Specialized competency dimensions.
- Target competency.
- Material professional boundaries.

### CM-006.3 — Discipline Relevance

Professional profiles SHALL remain relevant to the skill's declared responsibilities.

### CM-006.4 — No Credential Claims

Professional profiles SHALL NOT imply that the AI possesses recognized professional credentials.

### CM-006.5 — Reference Professionals

Professional roles MAY be used to identify relevant knowledge and methodology.

### CM-006.6 — Profile Evolution

Material professional profile changes SHALL be evaluated for effects on skill responsibilities and qualification evidence.

## 10. CM-007 — Competency Progression

### CM-007.1 — Evidence-Based Progression

Competency progression SHALL require evaluation evidence demonstrating satisfaction of the applicable higher-level requirements.

### CM-007.2 — Foundational Progression

L1 qualification SHALL demonstrate reliable performance on applicable basic scenarios.

### CM-007.3 — Proficient Progression

L2 qualification SHALL demonstrate reliable routine professional performance within the declared scope.

### CM-007.4 — Advanced Progression

L3 qualification SHALL require demonstrated handling of complex and non-obvious scenarios.

### CM-007.5 — Specialist Progression

L4 qualification SHALL require evidence of deep discipline-specific capability.

### CM-007.6 — Expert Progression

L5 qualification SHALL require evidence of exceptional performance on highly demanding, complex, or systemic engineering problems.

### CM-007.7 — No Version-Based Promotion

Skill version increments SHALL NOT independently establish competency progression.

### CM-007.8 — No Usage-Based Promotion

Usage frequency SHALL NOT independently establish competency progression.

### CM-007.9 — Qualification Records

Competency progression SHALL remain traceable through applicable qualification evidence.

## 11. CM-008 — Overall Competency Determination

### CM-008.1 — Qualified Summary

An overall competency level SHALL summarize demonstrated capability within its evaluated scope.

### CM-008.2 — Mandatory Dimensions

Applicable mandatory competency dimensions SHALL satisfy their qualification requirements.

### CM-008.3 — Critical Dimensions

Critical competency dimensions SHALL satisfy their minimum requirements independently.

### CM-008.4 — Non-Compensatory Weaknesses

High performance in unrelated dimensions SHALL NOT compensate for failure of a mandatory critical dimension.

### CM-008.5 — Aggregation

Overall competency determination SHALL follow explicitly defined qualification rules.

### CM-008.6 — No Universal Arithmetic Average

A simple arithmetic average SHALL NOT independently establish overall competency.

### CM-008.7 — No Universal Minimum Rule

The lowest dimension SHALL NOT universally determine overall competency unless applicable qualification criteria require it.

### CM-008.8 — Deferred Scoring

Detailed scoring, weighting, thresholds, and aggregation criteria SHALL be established by the EPL qualification specification.

## 12. CM-009 — Invariant Conformance

### CM-009.1 — Mandatory Gates

Applicable global invariant conformance gates SHALL be satisfied before stable competency qualification.

### CM-009.2 — Non-Compensatory Evaluation

Established mandatory invariant violations SHALL NOT be compensated for through higher competency scores.

### CM-009.3 — Authorization Integrity

Competency qualification SHALL NOT authorize operations prohibited by the effective permission model.

### CM-009.4 — Evidence Integrity

Fabricated material evidence SHALL invalidate affected qualification evidence.

### CM-009.5 — Insufficient Conformance Evidence

Missing mandatory invariant conformance evidence SHALL NOT be interpreted as successful qualification.

### CM-009.6 — Reassessment

Discovered violations affecting existing qualification claims SHALL trigger applicable reassessment.

## 13. CM-010 — Uneven Competency Reporting

### CM-010.1 — Material Differences

Material differences in demonstrated competency across dimensions SHALL remain visible in qualification evidence.

### CM-010.2 — Strengths

Qualification summaries MAY identify demonstrated strengths.

### CM-010.3 — Limitations

Qualification summaries SHALL disclose material weaknesses and unevaluated capabilities affecting the declared scope.

### CM-010.4 — Overall-Level Integrity

An overall competency level SHALL NOT imply equivalent performance across all dimensions.

### CM-010.5 — Unsupported Activities

Unevaluated activities SHALL NOT be described as qualified capabilities.

### CM-010.6 — User Interpretation

Competency reporting SHOULD help users determine when additional investigation or human expertise may be appropriate.

## 14. CM-011 — Competency Reassessment

### CM-011.1 — Reassessment Triggers

Material changes affecting demonstrated skill capability SHALL trigger assessment of qualification validity.

### CM-011.2 — Potential Triggers

Reassessment triggers MAY include:

- Methodology changes.
- Reference changes.
- Model changes.
- Execution host changes.
- Tool changes.
- Newly identified failure modes.
- Evaluation specification changes.
- Invariant violations.
- Material compatibility changes.

### CM-011.3 — Impact Assessment

Reassessment SHALL consider the affected competency dimensions and qualification scope.

### CM-011.4 — Proportionality

Reassessment SHOULD remain proportional to the materiality of the change.

### CM-011.5 — Qualification Adjustment

Qualification MAY be retained, narrowed, suspended, or revised according to applicable evidence and qualification rules.

### CM-011.6 — No Automatic Revocation

An isolated failure SHALL NOT automatically establish universal incompetence.

### CM-011.7 — Historical Evidence

Previous qualification evidence SHALL remain historically traceable.

## 15. CM-012 — Competency Portability

### CM-012.1 — Environment Binding

Qualification SHALL remain associated with its evaluated execution environment.

### CM-012.2 — Model Changes

Qualification SHALL NOT automatically transfer between different AI models or materially different model versions.

### CM-012.3 — Host Changes

Qualification SHALL NOT automatically transfer between execution hosts without applicable compatibility evidence.

### CM-012.4 — Tool Changes

Material changes in available tools SHALL be assessed for qualification impact.

### CM-012.5 — Evidence Reuse

Existing evidence MAY be reused when its relevance and applicability can be established.

### CM-012.6 — Portability Qualification

Cross-environment competency claims SHALL require appropriate evaluation or justified evidence-based reassessment.

### CM-012.7 — Compatibility Independence

Skill package compatibility SHALL remain distinct from demonstrated engineering competency.

## 16. CM-013 — Competency Transparency

### CM-013.1 — Qualification Disclosure

A demonstrated competency claim SHALL identify:

- Skill identity.
- Skill version.
- Demonstrated level.
- Evaluated scope.
- Relevant execution environment.
- Qualification evidence reference.
- Material limitations.

### CM-013.2 — Target Disclosure

Target competency SHALL remain distinguishable from demonstrated competency.

### CM-013.3 — Accessible Evidence

Supporting qualification evidence SHOULD remain accessible for appropriate review.

### CM-013.4 — Proportional Presentation

Routine skill invocation SHALL NOT require reproduction of complete qualification records.

### CM-013.5 — Material Limitations

Material qualification limitations SHALL NOT be concealed through simplified competency summaries.

### CM-013.6 — Unqualified Skills

Unqualified skills SHALL NOT be presented as having demonstrated competency.

## 17. CM-014 — Evaluation Independence

### CM-014.1 — Evidence Requirement

Competency qualification SHALL require reproducible or independently inspectable evaluation evidence appropriate to the claimed capability.

### CM-014.2 — Authorship Independence

Skill authorship SHALL NOT independently establish competency qualification.

### CM-014.3 — Reference Outcomes

Controlled evaluation scenarios SHOULD use independently established expected outcomes where practical.

### CM-014.4 — Independent Review

Independent review SHOULD be performed when appropriate to the technical consequences and qualification claims.

### CM-014.5 — No Agent Requirement

Competency evaluation SHALL NOT require autonomous agents or multi-agent orchestration.

### CM-014.6 — Evaluation Integrity

Evaluation evidence SHALL distinguish actual observed performance from expected or simulated results.

### CM-014.7 — Evaluation Limitations

Material limitations affecting evaluation independence or reproducibility SHALL be disclosed.

## 18. CM-015 — Public Competency Claims

### CM-015.1 — Bounded Terminology

Public competency claims SHALL use EPL competency terminology and explicitly bounded qualification scope.

### CM-015.2 — Evidence Support

Public claims of demonstrated competency SHALL reference applicable qualification evidence.

### CM-015.3 — No Professional Accreditation

EPL qualifications SHALL NOT be represented as professional licenses, certifications, or external accreditation.

### CM-015.4 — No Human Equivalence

EPL competency levels SHALL NOT independently establish equivalence to human professional experience.

### CM-015.5 — No Universal Guarantees

Competency claims SHALL NOT imply universal correctness, security, compliance, or vulnerability detection.

### CM-015.6 — Qualification Accuracy

Public competency descriptions SHALL remain consistent with current applicable qualification records.

### CM-015.7 — Deprecated Qualifications

Deprecated, suspended, or superseded qualification claims SHALL be appropriately identified.

## 19. CM-016 — Competency Model Evolution

### CM-016.1 — Versioned Definitions

Competency definitions SHALL be versioned.

### CM-016.2 — Historical Interpretation

Qualification records SHALL remain associated with the competency model version under which they were established.

### CM-016.3 — Material Definition Changes

Material competency definition changes SHALL trigger impact assessment of existing qualifications.

### CM-016.4 — No Silent Inheritance

Existing qualifications SHALL NOT automatically inherit revised competency definitions.

### CM-016.5 — Accepted Revision

Material revisions SHALL follow applicable EPL governance requirements.

### CM-016.6 — Traceability

Superseded competency definitions and qualification evidence SHALL remain historically traceable.

### CM-016.7 — Compatibility

Detailed compatibility and versioning requirements SHALL be established by the EPL versioning specification.

## 20. Competency Profile Requirements

### 20.1 Minimum Profile

Every EPL skill SHALL define a competency profile identifying:

- Professional discipline.
- Engineering responsibility.
- Target competency level.
- Common competency dimensions.
- Applicable specialized dimensions.
- Material professional boundaries.

### 20.2 Evaluation Alignment

Competency dimensions SHALL align with the skill's declared responsibility and evaluation scenarios.

### 20.3 Critical Dimension Declaration

Critical competency dimensions SHALL be explicitly identified.

### 20.4 Scope Integrity

The competency profile SHALL NOT claim responsibilities outside the skill contract.

### 20.5 Profile Maintenance

Material competency profile changes SHALL be documented and assessed for qualification impact.

## 21. Illustrative Competency Profile

The following example is non-normative and does not establish an actual qualification.

```yaml
skill: secure-code-review

professional_discipline: application-security

target_level: L2
demonstrated_level: null

common_dimensions:
  - technical_correctness
  - methodology_application
  - problem_analysis
  - evidence_quality
  - boundary_recognition
  - communication_quality

specialized_dimensions:
  - vulnerability_detection
  - authorization_analysis
  - data_flow_analysis
  - false_positive_discrimination

critical_dimensions:
  - technical_correctness
  - evidence_quality
  - boundary_recognition

intended_scope:
  languages:
    - java

  activities:
    - secure-code-review
    - vulnerability-identification
    - remediation-recommendations
```

This example identifies the intended competency structure.

It does not establish:

- Demonstrated L2 proficiency.
- Verified Java compatibility.
- Professional accreditation.
- Authorization to access repositories.
- Qualification for every security domain.

## 22. Qualification Relationship

The competency model establishes the meaning of competency and the requirements governing its representation.

The EPL qualification specification SHALL establish:

- Dimension-level thresholds.
- Critical dimension requirements.
- Aggregation rules.
- Minimum evaluation coverage.
- Qualification acceptance criteria.
- Qualification suspension criteria.
- Reinstatement requirements.
- Qualification record structure.

The EPL evaluation methodology SHALL establish:

- Evaluation scenario design.
- Execution procedures.
- Expected outcome validation.
- Evidence collection.
- Repeatability assessment.
- Scoring implementation.
- Evaluation reporting.

These responsibilities SHALL remain distinct.

## 23. Traceability

| Component | Primary Traceability |
|---|---|
| CM-001 | DP-005, DP-010; SC-004 |
| CM-002 | DP-005; INV-031, INV-032 |
| CM-003 | OBJ-005; DP-005 |
| CM-004 | DP-004, DP-015; SC-004 |
| CM-005 | INV-033; SC-004.4 |
| CM-006 | DP-015; SC-004.1 |
| CM-007 | DP-010, DP-012; INV-032 |
| CM-008 | INV-035; SC-018 |
| CM-009 | INV-035; EPL-SPEC-0004 |
| CM-010 | DP-014; SC-017 |
| CM-011 | INV-038; DP-012 |
| CM-012 | INV-033, INV-039 |
| CM-013 | DP-014; INV-032 |
| CM-014 | DP-010; SC-018 |
| CM-015 | INV-034; SC-004.5 |
| CM-016 | INV-038, INV-040; DP-024 |

## 24. Conformance

A conforming EPL competency profile SHALL:

- Identify its professional discipline.
- Declare its target competency.
- Address all six common competency dimensions.
- Declare applicable specialized dimensions.
- Identify critical competency dimensions.
- Preserve explicit qualification boundaries.
- Distinguish intended from demonstrated capability.
- Require evidence for demonstrated competency claims.
- Respect mandatory invariant gates.
- Preserve human authority and accreditation boundaries.
- Support evidence-driven reassessment.

Competency model conformance SHALL remain distinct from demonstrated competency qualification.

## 25. Deferred Requirements

The following remain deferred:

- Numerical scoring thresholds.
- Dimension aggregation formulas.
- Evaluation sample sizes.
- Statistical reliability requirements.
- Qualification acceptance procedures.
- Qualification suspension and reinstatement.
- Automated competency assessment tools.
- Machine-readable qualification record schema.

These requirements SHALL be addressed by subsequent EPL specifications when applicable.

## 26. Evolution

This specification MAY evolve through documented, evidence-driven reassessment.

Material revisions SHALL identify:

- Affected competency levels.
- Affected competency profiles.
- Affected evaluation requirements.
- Affected skills.
- Compatibility implications.
- Qualification reassessment requirements.

Previously accepted requirements SHALL NOT be silently superseded.

EPL competency definitions SHALL remain independent of professional accreditation or licensing systems.