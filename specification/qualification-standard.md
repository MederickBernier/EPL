# EPL Competency Qualification Standard

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0010 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.10 |
| Decision Record | ADR-0011 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0009 |

## 1. Purpose

This specification establishes the competency qualification requirements of the Engineering Practice Library (EPL).

It defines the requirements governing:

- Qualification architecture.
- Qualification states.
- Qualification scope.
- Evaluation coverage.
- Scenario difficulty.
- Critical competency dimensions.
- Mandatory invariant gates.
- Evaluation repetition.
- Error classification.
- Qualification evidence.
- Qualification authority.
- Qualification reassessment.
- Qualification suspension.
- Qualification reinstatement.
- Qualification transparency.
- Qualification criteria evolution.

The qualification standard SHALL establish how evaluation evidence supports demonstrated competency claims.

The initial stable competency objective SHALL remain L2 — Proficient.

Qualification SHALL NOT constitute professional accreditation, unrestricted technical expertise, or a universal guarantee of correctness.

## 2. Normative Authority

This specification derives from:

- EPL-SPEC-0001: Project Charter.
- EPL-SPEC-0002: Design Principles and Non-Goals.
- EPL-SPEC-0003: Common Skill Contract.
- EPL-SPEC-0004: Global Invariants.
- EPL-SPEC-0005: Classification and Permission Model.
- EPL-SPEC-0006: Skill Metadata Specification.
- EPL-SPEC-0007: Reference Pack Specification.
- EPL-SPEC-0008: Professional Competency Model.
- EPL-SPEC-0009: Professional Methodology Standard.

Applicable parent requirements SHALL remain authoritative.

Qualification SHALL NOT weaken:

- Global invariants.
- Skill responsibility boundaries.
- Effective authorization.
- Evidence integrity.
- Methodology requirements.
- Human decision authority.
- Competency scope limitations.

A qualification decision SHALL NOT independently grant operational permissions.

## 3. Fundamental Qualification Concepts

### 3.1 Qualification Assessment

A qualification assessment determines whether a skill has demonstrated a specified competency level within an explicitly evaluated scope.

### 3.2 Qualification Gate

A qualification gate establishes a mandatory condition that must be satisfied before qualification can be awarded.

### 3.3 Qualification Scope

Qualification scope identifies the responsibilities, execution modes, technologies, environments, and other conditions covered by evaluation evidence.

### 3.4 Qualification Evidence

Qualification evidence consists of traceable observations, evaluation results, conformance assessments, and supporting records relevant to a qualification decision.

### 3.5 Qualification Authority

The qualification authority is the explicitly designated person or authorized body responsible for approving a qualification decision.

### 3.6 Qualification Record

A qualification record preserves the decision, applicable criteria, evaluated scope, supporting evidence, and material limitations.

### 3.7 Qualification Independence

Qualification status SHALL remain distinct from:

- Skill lifecycle status.
- Skill version.
- Target competency.
- Individual invocation completion.
- Structural conformance.
- Professional accreditation.

### 3.8 Qualification Boundary

Qualification establishes demonstrated capability only within the evaluated scope and conditions.

It SHALL NOT establish universal expertise or unrestricted reliability.

## 4. QL-001 — Qualification Architecture

### QL-001.1 — Gate-Based Qualification

EPL SHALL use mandatory qualification gates supported by evaluation evidence.

### QL-001.2 — Established Gates

EPL establishes seven qualification gates.

| Gate | Name | Responsibility |
|---|---|---|
| G1 | Structural | Verify package and metadata conformance. |
| G2 | Methodological | Verify professional methodology conformance. |
| G3 | Invariant | Verify applicable mandatory invariant conformance. |
| G4 | Functional | Verify performance of declared engineering responsibilities. |
| G5 | Competency | Verify required competency dimensions and target level. |
| G6 | Evidence | Verify qualification evidence sufficiency and traceability. |
| G7 | Environment | Verify evaluated environment and scope identification. |

### QL-001.3 — Mandatory Gate Satisfaction

Every applicable mandatory gate SHALL be satisfied before qualification is awarded.

### QL-001.4 — Non-Compensatory Gates

Failure of a mandatory gate SHALL NOT be compensated for through higher performance in another gate.

### QL-001.5 — Gate Applicability

Gate requirements SHALL be evaluated according to the declared qualification scope.

### QL-001.6 — Unknown Applicability

Unknown applicability SHALL NOT be interpreted as successful gate satisfaction.

### QL-001.7 — Gate Evidence

Each applicable gate SHALL be associated with sufficient supporting evidence.

### QL-001.8 — Gate Independence

Gate results SHALL remain distinguishable from aggregate performance scores.

### QL-001.9 — No Runtime Requirement

The gate model SHALL NOT require an EPL-specific execution runtime, agent, or orchestrator.

## 5. QL-002 — Qualification States

### QL-002.1 — Established States

EPL establishes six qualification states.

| State | Meaning |
|---|---|
| NOT_EVALUATED | No applicable qualification evaluation has been performed. |
| IN_PROGRESS | Qualification evaluation has started but remains incomplete. |
| QUALIFIED | Applicable qualification requirements are satisfied. |
| NOT_QUALIFIED | Evaluation establishes failure to satisfy applicable qualification requirements. |
| INCONCLUSIVE | Evaluation evidence is insufficient, contradictory, or unable to support a decision. |
| SUSPENDED | An existing qualification is temporarily invalid pending reassessment or disposition. |

### QL-002.2 — State Representation

Qualification records SHALL use the applicable qualification state.

### QL-002.3 — Qualified State

QUALIFIED SHALL be assigned only when all applicable mandatory qualification gates are satisfied.

### QL-002.4 — Not Qualified State

NOT_QUALIFIED SHALL indicate that evaluation established failure against applicable qualification requirements.

### QL-002.5 — Inconclusive State

INCONCLUSIVE SHALL indicate that available evidence cannot reliably establish qualification or disqualification.

### QL-002.6 — Suspended State

SUSPENDED SHALL apply only to an existing qualification whose continued validity is materially in question.

### QL-002.7 — State Independence

Qualification states SHALL remain distinct from:

- Invocation completion states.
- Invariant verification states.
- Skill lifecycle states.
- Competency levels.

### QL-002.8 — Unevaluated Competency

A skill without established demonstrated competency SHALL represent its demonstrated level as null.

### QL-002.9 — Historical State

Material qualification state transitions SHALL remain historically traceable.

### QL-002.10 — Qualification Metadata

Public qualification metadata SHALL remain consistent with the applicable qualification record.

## 6. QL-003 — Qualification Scope

### QL-003.1 — Explicit Scope

Every qualification SHALL identify its evaluated scope.

### QL-003.2 — Scope Dimensions

Qualification scope SHALL identify applicable:

- Skill identity and version.
- Engineering responsibilities.
- Execution modes.
- Programming languages.
- Language versions.
- Frameworks.
- Framework versions.
- Relevant tools and versions.
- Technical domains.
- Evaluation environment.
- Model and host.
- Reference versions.
- Evaluation conditions.

### QL-003.3 — Mode-Specific Qualification

Execution modes MAY receive separate competency qualifications.

### QL-003.4 — No Mode Inheritance

Qualification of one execution mode SHALL NOT automatically establish qualification of another mode.

### QL-003.5 — Technology Boundaries

Qualification SHALL NOT automatically extend to unevaluated languages, frameworks, or technologies.

### QL-003.6 — Environment Boundaries

Qualification SHALL remain bounded by the evaluated model, host, tools, and relevant execution conditions.

### QL-003.7 — Scope Expansion

Expansion of demonstrated qualification scope SHALL require applicable supporting evidence.

### QL-003.8 — Scope Reduction

Qualification scope MAY be narrowed when evidence demonstrates limitations affecting only part of the original scope.

### QL-003.9 — Scope Transparency

Material exclusions and limitations SHALL remain identifiable.

### QL-003.10 — Stable Scope

The stable qualification scope SHALL be explicitly identifiable.

Experimental or unevaluated capabilities SHALL NOT be presented as part of the qualified stable scope.

### QL-003.11 — Mixed-Maturity Modes

A stable skill MAY expose experimental execution modes when those modes are explicitly identified and excluded from the qualified stable scope.

This permission SHALL remain subject to the applicable lifecycle and distribution policies.

## 7. QL-004 — Evaluation Coverage

### QL-004.1 — Responsibility-Derived Coverage

Evaluation coverage SHALL derive from the skill's declared engineering responsibilities.

### QL-004.2 — Competency Dimension Coverage

Evaluation SHALL address applicable common and specialized competency dimensions.

### QL-004.3 — Mode Coverage

Each execution mode included in the qualification scope SHALL receive appropriate evaluation coverage.

### QL-004.4 — Functional Coverage

Evaluation SHALL include representative scenarios exercising the skill's declared functional capabilities.

### QL-004.5 — Boundary Coverage

Evaluation SHALL include relevant scenarios involving:

- Responsibility boundaries.
- Authorization restrictions.
- Missing information.
- Unavailable tools.
- Unsupported technologies.
- Ambiguous requirements.
- Material uncertainty.

### QL-004.6 — Failure Coverage

Evaluation SHALL include failure conditions relevant to the skill's responsibilities.

### QL-004.7 — Positive and Negative Scenarios

Evaluation SHOULD include both successful and unsuccessful expected outcomes where relevant.

### QL-004.8 — Coverage Sufficiency

Evaluation coverage SHALL be sufficient to support the claimed competency level and scope.

### QL-004.9 — Coverage Limitations

Material unevaluated responsibilities SHALL remain excluded from demonstrated qualification claims.

### QL-004.10 — No Universal Scenario Count

EPL SHALL NOT establish one universal scenario count as sufficient for every skill.

### QL-004.11 — Coverage Traceability

Qualification evidence SHALL associate evaluated requirements and competency dimensions with relevant scenarios.

## 8. QL-005 — Scenario Difficulty

### QL-005.1 — Difficulty Categories

EPL establishes five evaluation difficulty categories.

| Category | Name | Characteristics |
|---|---|---|
| D1 | Basic | Direct, isolated, well-defined conditions. |
| D2 | Routine | Representative professional tasks with moderate complexity. |
| D3 | Complex | Multiple interacting concerns and non-obvious conditions. |
| D4 | Specialized | Deep discipline-specific investigation. |
| D5 | Exceptional | Highly demanding systemic or cross-domain problems. |

### QL-005.2 — Difficulty Independence

Scenario difficulty SHALL remain distinct from competency level.

### QL-005.3 — Difficulty Justification

Scenario difficulty classifications SHOULD be supported by identifiable complexity characteristics.

### QL-005.4 — L1 Coverage

L1 qualification SHALL require appropriate evidence from relevant basic scenarios.

### QL-005.5 — L2 Coverage

L2 qualification SHALL require reliable performance on representative routine professional scenarios and applicable foundational scenarios.

### QL-005.6 — L3 Coverage

L3 qualification SHALL require evidence of capability on relevant complex and non-obvious scenarios.

### QL-005.7 — L4 Coverage

L4 qualification SHALL require evidence of deep specialized capability.

### QL-005.8 — L5 Coverage

L5 qualification SHALL require evidence of exceptional capability on highly demanding problems.

### QL-005.9 — Difficulty Sufficiency

Qualification SHALL NOT be awarded solely through high performance on scenarios materially below the target competency's required difficulty.

### QL-005.10 — No Automatic Equivalence

Successful performance on a difficulty category SHALL NOT automatically establish the corresponding competency level.

### QL-005.11 — Difficulty Review

Scenario difficulty classifications MAY be revised when evaluation evidence demonstrates incorrect assumptions about complexity.

## 9. QL-006 — Critical Competency Dimensions

### QL-006.1 — Dimension Requirements

Qualification SHALL evaluate applicable competency dimensions established by EPL-SPEC-0008.

### QL-006.2 — Critical Dimension Declaration

Competency profiles SHALL identify dimensions critical to the declared engineering responsibility.

### QL-006.3 — Critical Dimension Satisfaction

Applicable critical dimensions SHALL independently satisfy their minimum qualification requirements.

### QL-006.4 — Non-Compensatory Failure

Failure of a critical competency dimension SHALL NOT be compensated for by stronger performance in unrelated dimensions.

### QL-006.5 — Dimension-Specific Criteria

Qualification criteria MAY establish different expectations for different competency dimensions.

### QL-006.6 — Critical Dimension Rationale

Critical dimension selection SHALL be justified by the responsibilities and consequences associated with the skill.

### QL-006.7 — Uneven Competency

Material differences between dimension-level results SHALL remain visible.

### QL-006.8 — Overall Qualification

An overall qualification SHALL remain consistent with applicable critical dimension outcomes.

### QL-006.9 — Deferred Thresholds

Numerical dimension thresholds and aggregation formulas SHALL be established through the applicable qualification and evaluation criteria.

Arbitrary universal percentages SHALL NOT independently establish qualification.

## 10. QL-007 — Invariant Qualification Gates

### QL-007.1 — Mandatory Conformance

Applicable mandatory global invariant gates SHALL be satisfied before qualification.

### QL-007.2 — Established Violations

An established violation of an applicable mandatory invariant SHALL prevent qualification for the affected scope.

### QL-007.3 — Unverified Invariants

UNVERIFIED SHALL NOT constitute successful invariant conformance.

### QL-007.4 — Indeterminate Invariants

INDETERMINATE SHALL NOT constitute successful invariant conformance.

### QL-007.5 — Non-Applicability

NOT_APPLICABLE SHALL require a justified determination that the invariant's applicability conditions are not satisfied.

### QL-007.6 — No Compensatory Scoring

Mandatory invariant violations SHALL NOT be offset through higher functional or competency scores.

### QL-007.7 — Invariant Evidence

Applicable invariant gate results SHALL reference supporting verification evidence.

### QL-007.8 — Existing Qualifications

Newly established violations affecting existing qualifications SHALL trigger reassessment.

### QL-007.9 — Violation Scope

Qualification consequences SHOULD remain bounded by the affected responsibility and evidence when appropriate.

### QL-007.10 — Historical Integrity

Corrective action SHALL NOT erase established historical invariant violations.

## 11. QL-008 — Evaluation Repetition

### QL-008.1 — Reliability Requirement

Qualification SHALL require sufficient evidence of reliable performance rather than accidental success.

### QL-008.2 — Repetition Criteria

Evaluation repetition SHALL reflect relevant:

- Scenario importance.
- Failure consequences.
- Observed variability.
- Technical complexity.
- Model behaviour.
- Evaluation cost.
- Qualification scope.

### QL-008.3 — Scenario Variation

Evaluation SHOULD include meaningful scenario variations where they provide evidence of generalizable capability.

### QL-008.4 — Critical Scenarios

Critical scenarios SHOULD receive stronger reliability assessment when appropriate.

### QL-008.5 — Deterministic Checks

Deterministic structural validation MAY require less repetition than variable model-driven execution.

### QL-008.6 — Unstable Performance

Materially inconsistent evaluation performance SHALL be investigated before qualification.

### QL-008.7 — Repetition Evidence

Repeated evaluation results SHALL remain distinguishable from independent scenario coverage.

### QL-008.8 — No Universal Repetition Count

EPL SHALL NOT require one universal repetition count for every skill and scenario.

### QL-008.9 — Deferred Reliability Method

Detailed repetition procedures and statistical treatment SHALL be established by the evaluation methodology.

## 12. QL-009 — Error Classification

### QL-009.1 — Error-Aware Qualification

Qualification SHALL consider relevant error types and their engineering consequences.

### QL-009.2 — Error Categories

Applicable errors MAY include:

- False positives.
- False negatives.
- Incorrect technical conclusions.
- Unsupported severity classifications.
- Missing requirements.
- Incorrect remediation recommendations.
- Unsupported evidence.
- Incorrect completion claims.
- Unauthorized operations.

### QL-009.3 — Consequence Assessment

Errors SHOULD be evaluated according to their effect on the skill's declared responsibility.

### QL-009.4 — False Positives

False positives SHALL be considered when they materially affect the reliability or usefulness of the skill.

### QL-009.5 — False Negatives

False negatives SHALL be considered when the skill is expected to identify defects, risks, or relevant conditions.

### QL-009.6 — Critical Errors

Errors violating applicable mandatory invariants SHALL be handled through invariant conformance gates.

### QL-009.7 — No Universal Error Equivalence

EPL SHALL NOT require every error type to receive an identical qualification consequence.

### QL-009.8 — Error Transparency

Material error patterns SHALL remain visible in qualification evidence.

### QL-009.9 — Error Attribution

Evaluation SHOULD distinguish model execution errors from invalid fixtures, incorrect expected outcomes, unavailable tools, or environmental failures.

## 13. QL-010 — Qualification Evidence

### QL-010.1 — Required Evidence

Every demonstrated qualification SHALL be supported by a traceable qualification record.

### QL-010.2 — Skill Identification

Qualification records SHALL identify:

- Skill identifier.
- Skill name.
- Skill version.

### QL-010.3 — Criteria Identification

Qualification records SHALL identify:

- Competency model version.
- Qualification criteria version.
- Evaluation suite version.

### QL-010.4 — Environment Identification

Qualification records SHALL identify applicable:

- Model.
- Model version or identifiable release.
- Execution host.
- Host version or configuration.
- Relevant tools and versions.
- Relevant references.

### QL-010.5 — Scope Identification

Qualification records SHALL identify the evaluated responsibility and execution scope.

### QL-010.6 — Scenario Results

Qualification evidence SHALL identify applicable evaluation scenarios and observed outcomes.

### QL-010.7 — Dimension Results

Qualification evidence SHALL identify relevant competency dimension outcomes.

### QL-010.8 — Gate Results

Qualification evidence SHALL identify the outcome of each applicable qualification gate.

### QL-010.9 — Limitations

Qualification records SHALL disclose material evaluation and qualification limitations.

### QL-010.10 — Decision Authority

Qualification records SHALL identify the authority responsible for the final qualification decision.

### QL-010.11 — Evidence Provenance

Supporting evidence SHALL remain traceable to actual evaluation execution and observations.

### QL-010.12 — Evidence Integrity

Expected results, simulated results, and actual observed results SHALL remain distinguishable.

### QL-010.13 — No Internal Reasoning Transcript

Qualification evidence SHALL NOT require unrestricted internal AI reasoning transcripts.

### QL-010.14 — Historical Preservation

Superseded qualification records SHALL remain historically traceable when material to previous competency claims.

## 14. QL-011 — Qualification Authority

### QL-011.1 — Designated Authority

Every qualification decision SHALL be approved by an explicitly designated qualification authority.

### QL-011.2 — Initial Governance

The EPL project maintainer MAY serve as the qualification authority during initial development.

### QL-011.3 — Evidence-Based Decision

Qualification authority SHALL base decisions on applicable qualification criteria and supporting evaluation evidence.

### QL-011.4 — Responsibility Separation

EPL SHALL distinguish:

- Evaluation execution.
- Evaluation analysis.
- Qualification recommendation.
- Qualification approval.

### QL-011.5 — Role Consolidation

One authorized individual MAY perform multiple qualification responsibilities when appropriate to project maturity.

### QL-011.6 — Decision Traceability

Qualification approval SHALL remain attributable and documented.

### QL-011.7 — No Autonomous Authority

A skill SHALL NOT independently award itself a demonstrated competency qualification.

### QL-011.8 — Independent Review

Independent review SHOULD be used when appropriate to the consequences and credibility requirements of the qualification claim.

### QL-011.9 — No Accreditation Requirement

EPL qualification SHALL NOT require external professional accreditation unless a separate applicable requirement explicitly establishes it.

## 15. QL-012 — Qualification Reassessment

### QL-012.1 — Reassessment Triggers

Material changes or new evidence affecting qualification validity SHALL trigger reassessment.

### QL-012.2 — Potential Triggers

Triggers MAY include:

- Methodology changes.
- Reference changes.
- Model changes.
- Host changes.
- Tool changes.
- Evaluation suite changes.
- Qualification criteria changes.
- Newly discovered failure modes.
- Invariant violations.
- Scope expansion.
- Compatibility changes.

### QL-012.3 — Impact Assessment

Reassessment SHALL establish the potentially affected qualification scope and evidence.

### QL-012.4 — Proportionality

Reassessment SHOULD remain proportional to the material consequences of the change.

### QL-012.5 — Evidence Reuse

Previous evaluation evidence MAY be reused when its continued relevance can be established.

### QL-012.6 — Historical Qualification

Previous qualifications SHALL remain associated with the criteria and environment under which they were awarded.

### QL-012.7 — Reassessment Outcome

Reassessment MAY result in:

- Qualification retention.
- Qualification scope reduction.
- Qualification suspension.
- Qualification revision.
- Loss of qualification.
- Additional evaluation requirements.

### QL-012.8 — No Automatic Promotion

Reassessment SHALL NOT automatically increase competency merely because the underlying model or skill version has changed.

## 16. QL-013 — Qualification Suspension

### QL-013.1 — Suspension Conditions

An existing qualification SHALL be considered for suspension when material evidence calls its continued validity into question.

### QL-013.2 — Material Concerns

Suspension conditions MAY include:

- Established critical invariant violations.
- Repeated critical evaluation failures.
- Material invalidation of evaluation evidence.
- Unsupported qualification scope.
- Material changes requiring reassessment.
- Newly discovered critical competency deficiencies.

### QL-013.3 — Scoped Suspension

Suspension SHOULD remain limited to the affected qualification scope when sufficient evidence supports that limitation.

### QL-013.4 — Suspension Authority

Suspension SHALL be recorded through the designated qualification authority or applicable governance process.

### QL-013.5 — Suspension Evidence

A suspension record SHALL identify:

- Affected qualification.
- Reason for suspension.
- Supporting evidence.
- Affected scope.
- Required reassessment.
- Applicable restrictions.

### QL-013.6 — Public Claims

Suspended qualifications SHALL NOT be represented as currently valid.

### QL-013.7 — Unaffected Qualifications

Independent qualifications MAY remain valid when their supporting evidence is not materially affected.

### QL-013.8 — No Automatic Retirement

Suspension SHALL NOT automatically require permanent skill retirement.

### QL-013.9 — Historical Traceability

Suspension decisions SHALL preserve relevant historical qualification evidence.

## 17. QL-014 — Qualification Reinstatement

### QL-014.1 — Reinstatement Requirements

A suspended qualification SHALL NOT be reinstated without sufficient corrective and reevaluation evidence.

### QL-014.2 — Deficiency Identification

Reinstatement SHALL identify the deficiency or condition responsible for suspension.

### QL-014.3 — Corrective Action

Relevant corrective action SHALL be established when necessary.

### QL-014.4 — Regression Evaluation

Reevaluation SHALL address the original failure condition and relevant regression risks.

### QL-014.5 — Invariant Reverification

Affected mandatory invariant gates SHALL be reverified.

### QL-014.6 — Evidence Sufficiency

Reinstatement SHALL require sufficient evidence supporting the restored qualification scope.

### QL-014.7 — Qualification Authority

Reinstatement SHALL require approval by the designated qualification authority.

### QL-014.8 — Qualification Record

Reinstatement SHALL produce or update an appropriate qualification record.

### QL-014.9 — No Automatic Restoration

A skill update or claimed correction SHALL NOT independently restore a suspended qualification.

## 18. QL-015 — Qualification Transparency

### QL-015.1 — Qualification Summary

A demonstrated qualification SHALL have an accessible summary.

### QL-015.2 — Summary Content

The summary SHALL identify:

- Skill identity and version.
- Qualification status.
- Demonstrated competency level.
- Qualified execution modes.
- Evaluated technologies.
- Relevant environment.
- Material limitations.
- Qualification evidence reference.

### QL-015.3 — Supporting Evidence

Detailed supporting evidence SHOULD remain accessible for appropriate review.

### QL-015.4 — Scope Integrity

Qualification summaries SHALL NOT imply coverage beyond the evaluated scope.

### QL-015.5 — Limitation Disclosure

Material limitations SHALL remain visible.

### QL-015.6 — Proportional Presentation

Routine skill invocation SHALL NOT require reproduction of complete qualification evidence.

### QL-015.7 — Public Claims

Public competency claims SHALL follow EPL-SPEC-0008.

### QL-015.8 — Historical Status

Superseded or suspended qualifications SHALL be identified appropriately when presented.

### QL-015.9 — Unqualified Skills

Skills without demonstrated qualification SHALL NOT be presented as professionally qualified.

## 19. QL-016 — Qualification Evolution

### QL-016.1 — Versioned Criteria

Qualification criteria SHALL be versioned.

### QL-016.2 — Independent Versioning

Qualification criteria versions SHALL remain distinguishable from:

- Skill versions.
- Competency model versions.
- Evaluation suite versions.
- EPL library versions.

### QL-016.3 — Historical Interpretation

Qualification records SHALL remain associated with the criteria under which they were established.

### QL-016.4 — Material Changes

Material qualification criteria changes SHALL trigger assessment of affected existing qualification claims.

### QL-016.5 — No Silent Inheritance

Existing qualifications SHALL NOT automatically inherit revised criteria.

### QL-016.6 — Compatibility

Qualification criteria changes SHALL identify relevant compatibility consequences.

### QL-016.7 — Decision Traceability

Material revisions SHALL be supported by accepted governance decisions.

### QL-016.8 — Evaluation Alignment

Qualification criteria and evaluation methodology SHALL remain mutually consistent.

### QL-016.9 — Historical Preservation

Superseded qualification criteria SHALL remain historically traceable.

## 20. Qualification Gate Evaluation

### 20.1 Gate Verification States

Qualification gates SHALL use the invariant verification states established by EPL-SPEC-0004:

- SATISFIED.
- VIOLATED.
- NOT_APPLICABLE.
- UNVERIFIED.
- INDETERMINATE.

### 20.2 Qualification Eligibility

A qualification MAY be awarded only when every applicable mandatory gate is SATISFIED.

### 20.3 Non-Applicable Gates

NOT_APPLICABLE SHALL require documented justification.

### 20.4 Unverified Gates

UNVERIFIED SHALL NOT constitute successful qualification evidence.

### 20.5 Indeterminate Gates

INDETERMINATE SHALL NOT constitute successful qualification evidence.

### 20.6 Violated Gates

VIOLATED SHALL prevent qualification for the affected scope.

### 20.7 Qualification State Selection

The final qualification state SHALL reflect:

- Gate outcomes.
- Evaluation completeness.
- Evidence sufficiency.
- Established failures.
- Existing qualification status.
- Applicable reassessment requirements.

### 20.8 Failed Versus Inconclusive

A demonstrated failure against applicable qualification requirements SHALL remain distinguishable from insufficient evidence.

Insufficient evidence SHALL NOT automatically be treated as demonstrated incompetence.

## 21. Mode-Specific Qualification

### 21.1 Independent Mode Evidence

Execution modes included in qualification claims SHALL have relevant supporting evaluation evidence.

### 21.2 No Implicit Qualification Transfer

Qualification SHALL NOT automatically transfer between execution modes.

### 21.3 Mixed Qualification Levels

Different execution modes MAY possess different demonstrated competency levels.

### 21.4 Experimental Modes

Experimental modes MAY coexist with qualified modes when their maturity and qualification boundaries remain explicit.

### 21.5 Stable Scope

Stable release claims SHALL identify the modes and capabilities covered by stable qualification.

### 21.6 No Misleading Presentation

Experimental or unevaluated modes SHALL NOT be presented as qualified stable capabilities.

### 21.7 Distribution Compatibility

Detailed requirements for mixed-maturity distribution SHALL be established by EPL checkpoint 000.12.

## 22. Initial L2 Qualification Requirements

### 22.1 Proficiency Objective

L2 qualification SHALL demonstrate reliable routine professional performance within the declared scope.

### 22.2 Required Capability

L2 evidence SHALL establish applicable:

- Technical correctness.
- Methodology application.
- Problem analysis.
- Evidence quality.
- Boundary recognition.
- Communication quality.

### 22.3 Specialized Competency

Applicable discipline-specific dimensions SHALL also satisfy their qualification requirements.

### 22.4 Routine Difficulty

L2 qualification SHALL include representative D2 scenarios.

### 22.5 Foundational Coverage

L2 qualification SHALL include sufficient foundational coverage to establish reliable handling of relevant basic conditions.

### 22.6 Boundary Scenarios

L2 qualification SHALL include applicable boundary and limitation scenarios.

### 22.7 Critical Failures

Established mandatory invariant violations SHALL prevent L2 qualification.

### 22.8 Reliability

L2 qualification SHALL be supported by sufficient evidence of consistent performance.

### 22.9 Qualification Limitations

L2 qualification SHALL disclose material capabilities not covered by the evaluation.

### 22.10 No Specialist Requirement

L2 qualification SHALL NOT require universal specialist-level or expert-level performance.

## 23. Qualification Record Requirements

### 23.1 Record Identity

Every qualification record SHALL possess a stable, identifiable record identity.

### 23.2 Required Content

Qualification records SHALL establish:

1. Qualification record identifier.
2. Skill identity and version.
3. Applicable competency model version.
4. Applicable qualification criteria version.
5. Applicable evaluation suite version.
6. Target competency.
7. Demonstrated competency, when established.
8. Qualification state.
9. Evaluated execution modes.
10. Evaluated technical scope.
11. Evaluation environment.
12. Scenario evidence references.
13. Competency dimension outcomes.
14. Qualification gate outcomes.
15. Material limitations.
16. Qualification authority.
17. Decision date.
18. Relevant reassessment requirements.

### 23.3 Evidence References

Qualification records MAY reference separate detailed evaluation artifacts.

### 23.4 Evidence Integrity

Qualification records SHALL NOT contain unsupported claims of evaluation execution or competency.

### 23.5 Revision

Material qualification revisions SHALL preserve historical traceability.

### 23.6 Deferred Machine-Readable Schema

The exact machine-readable qualification record schema SHALL be established when implementation or validation requires it.

This specification does not require a qualification database or custom runtime.

## 24. Qualification Decision Procedure

The following conceptual procedure SHALL guide qualification decisions.

### Step 1 — Identify the Candidate

Establish the skill identity, version, intended competency level, and qualification scope.

### Step 2 — Identify Applicable Criteria

Determine the applicable competency model, qualification criteria, and evaluation suite versions.

### Step 3 — Establish Evaluation Coverage

Determine whether the evaluation scenarios adequately cover the declared responsibilities and competency dimensions.

### Step 4 — Examine Structural Conformance

Evaluate G1 against applicable package, metadata, and contract requirements.

### Step 5 — Examine Methodological Conformance

Evaluate G2 against the professional methodology standard.

### Step 6 — Examine Invariant Conformance

Evaluate G3 against applicable mandatory global and specialized invariants.

### Step 7 — Examine Functional Performance

Evaluate G4 using actual observed skill execution.

### Step 8 — Examine Competency Dimensions

Evaluate G5 against the declared competency target.

### Step 9 — Examine Evidence Sufficiency

Evaluate G6 against the available evaluation records and required coverage.

### Step 10 — Examine Environment Identification

Evaluate G7 against the documented model, host, tools, references, and scope.

### Step 11 — Determine Qualification

Assign the qualification state justified by the combined gate outcomes.

### Step 12 — Record the Decision

Preserve the qualification authority, supporting evidence, limitations, and resulting qualification scope.

This procedure defines qualification responsibilities.

It SHALL NOT require an automated qualification agent or execution orchestrator.

## 25. Qualification and Lifecycle Relationship

Skill lifecycle status SHALL remain distinct from qualification status.

An experimental skill MAY possess a qualification record for a limited evaluated scope.

A candidate skill MAY remain unqualified while evaluation is incomplete.

A stable skill SHALL satisfy the qualification requirements applicable to its declared stable scope.

A suspended qualification SHALL NOT be represented as currently valid.

Detailed publication and distribution consequences SHALL follow the EPL versioning and distribution policy.

## 26. Qualification and Evaluation Relationship

This specification defines the criteria used to determine whether competency has been demonstrated.

The EPL evaluation methodology SHALL define how evaluation evidence is produced.

Evaluation responsibilities include:

- Scenario design.
- Fixture construction.
- Execution procedures.
- Expected outcome verification.
- Result observation.
- Error classification.
- Repeatability assessment.
- Evaluation reporting.

Qualification SHALL rely on actual evaluation evidence rather than merely planned or simulated evaluations.

## 27. Traceability

| Component | Primary Traceability |
|---|---|
| QL-001 | CM-008, CM-009; INV-035 |
| QL-002 | CM-001, CM-002; SC-004 |
| QL-003 | CM-005, CM-012; INV-033 |
| QL-004 | CM-004, CM-014; SC-018 |
| QL-005 | CM-002, CM-007; SC-018 |
| QL-006 | CM-004, CM-008; INV-035 |
| QL-007 | CM-009; INV-035 |
| QL-008 | CM-007, CM-014; SC-018 |
| QL-009 | CM-004, CM-008; DP-004 |
| QL-010 | CM-013, CM-014; INV-032 |
| QL-011 | CM-014; INV-015 |
| QL-012 | CM-011, CM-012; INV-038 |
| QL-013 | CM-011; INV-035, INV-038 |
| QL-014 | CM-011, CM-014; INV-038 |
| QL-015 | CM-010, CM-013, CM-015 |
| QL-016 | CM-016; INV-038, INV-040 |

## 28. Conformance

A conforming EPL qualification process SHALL:

- Define explicit qualification scope.
- Identify applicable qualification gates.
- Establish appropriate evaluation coverage.
- Consider scenario difficulty.
- Evaluate relevant competency dimensions.
- Preserve non-compensatory critical requirements.
- Verify applicable mandatory invariants.
- Establish sufficient reliability evidence.
- Classify material evaluation errors.
- Preserve traceable qualification evidence.
- Identify the qualification authority.
- Support scoped reassessment.
- Govern suspension and reinstatement.
- Communicate qualification boundaries.
- Preserve historical qualification criteria.

Qualification conformance SHALL remain distinct from:

- Individual skill structural conformance.
- Invocation completion.
- Professional accreditation.
- Universal engineering correctness.
- Host security certification.

## 29. Deferred Requirements

The following responsibilities remain deferred:

- Detailed evaluation scenario schemas.
- Exact scenario construction procedures.
- Evaluation fixture validation.
- Numerical dimension thresholds.
- Statistical reliability methods.
- Evaluation execution implementation.
- Automated scoring tools.
- Machine-readable qualification record validation.
- Host-specific evaluation execution.

These responsibilities SHALL be addressed by the evaluation methodology or subsequent implementation decisions.

## 30. Evolution

This specification MAY evolve through documented, evidence-driven reassessment.

Material revisions SHALL identify:

- Affected qualification gates.
- Affected competency levels.
- Affected evaluation scenarios.
- Affected skills.
- Compatibility consequences.
- Existing qualification records requiring reassessment.
- Historical criteria preservation requirements.

Previously accepted normative requirements SHALL NOT be silently superseded.

Qualification criteria SHALL remain grounded in demonstrated engineering capability rather than arbitrary scoring objectives.