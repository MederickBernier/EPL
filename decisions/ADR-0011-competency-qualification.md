# ADR-0011 — Competency Qualification Criteria

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.10 — Competency Qualification Criteria

## Context

The Engineering Practice Library requires a defensible qualification process for demonstrating professional competency.

Previous specifications establish:

- Skill contracts.
- Global invariants.
- Permission boundaries.
- Professional methodology requirements.
- Competency levels.
- Competency dimensions.
- Evidence and verification requirements.

However, these specifications do not independently establish when a skill has demonstrated sufficient capability to receive a competency qualification.

Qualification must consider actual evaluation performance, responsibility coverage, critical dimensions, invariant conformance, reliability, and evidence sufficiency.

The initial stable qualification target remains L2 — Proficient.

Qualification must not become an arbitrary numerical scoring exercise or require autonomous evaluation agents.

## Decisions

### D-001 — Qualification Architecture

EPL SHALL use multiple mandatory qualification gates supported by evaluation evidence.

Strong performance in one gate SHALL NOT compensate for failure of another mandatory gate.

Accepted option: C.

### D-002 — Qualification Outcomes

EPL SHALL establish explicit qualification states:

- NOT_EVALUATED.
- IN_PROGRESS.
- QUALIFIED.
- NOT_QUALIFIED.
- INCONCLUSIVE.
- SUSPENDED.

Qualification states SHALL remain distinct from lifecycle and invocation completion states.

Accepted option: C.

### D-003 — Qualification Scope

Qualification SHALL identify evaluated responsibilities, execution modes, technologies, and environments.

Qualification SHALL NOT automatically extend beyond the evaluated scope.

Accepted option: C.

### D-004 — Evaluation Coverage

Qualification coverage SHALL derive from competency dimensions, skill responsibilities, and relevant failure conditions.

A universal minimum scenario count SHALL NOT independently establish sufficient coverage.

Accepted option: C.

### D-005 — Scenario Difficulty

Evaluation scenarios SHALL use explicit difficulty classifications appropriate to the target competency.

The initial difficulty categories are:

- D1 — Basic.
- D2 — Routine.
- D3 — Complex.
- D4 — Specialized.
- D5 — Exceptional.

Accepted option: C.

### D-006 — Critical Competency Dimensions

Applicable critical competency dimensions SHALL satisfy their requirements independently.

Critical dimension failures SHALL NOT be compensated for through unrelated performance scores.

Accepted option: C.

### D-007 — Invariant Qualification Gates

Applicable mandatory invariants SHALL constitute non-compensatory qualification gates.

Established invariant violations SHALL prevent qualification for the affected scope.

Accepted option: C.

### D-008 — Evaluation Repetition

Evaluation repetition and variation SHALL reflect scenario importance, consequences, and observed variability.

A universal repetition count SHALL NOT be required.

Accepted option: C.

### D-009 — Error Classification

Evaluation SHALL distinguish relevant error types and assess their consequences.

False positives, false negatives, unsupported conclusions, and critical invariant violations SHALL NOT necessarily receive identical treatment.

Accepted option: C.

### D-010 — Qualification Evidence

Qualification SHALL require traceable evaluation evidence identifying:

- Skill version.
- Applicable criteria.
- Evaluation suite.
- Evaluated scope.
- Execution environment.
- Scenario results.
- Competency dimensions.
- Invariant outcomes.
- Qualification decision.
- Material limitations.

Accepted option: C.

### D-011 — Qualification Authority

Qualification approval SHALL remain the responsibility of an explicitly designated qualification authority.

The EPL maintainer MAY initially perform that role.

Qualification SHALL be supported by documented evidence.

Accepted option: C.

### D-012 — Qualification Reassessment

Material changes or new evidence affecting qualification validity SHALL trigger reassessment.

Reassessment SHALL remain proportional to the affected qualification scope.

Accepted option: C.

### D-013 — Qualification Suspension

Material concerns affecting an existing qualification MAY require suspension pending reassessment.

Suspension SHOULD remain scoped to affected capabilities when sufficient evidence supports that limitation.

Accepted option: C.

### D-014 — Qualification Reinstatement

Suspended qualifications SHALL require sufficient corrective action, reevaluation evidence, and authorization before reinstatement.

A skill update SHALL NOT independently establish reinstatement.

Accepted option: C.

### D-015 — Qualification Transparency

Qualification summaries SHALL identify demonstrated competency, evaluated scope, material limitations, and supporting evidence.

Detailed records SHOULD remain accessible for appropriate review.

Accepted option: C.

### D-016 — Qualification Evolution

Qualification criteria SHALL be versioned.

Material changes SHALL trigger assessment of affected qualification claims.

Historical qualification evidence SHALL remain traceable.

Accepted option: C.

## Resulting Qualification Gates

EPL establishes seven mandatory qualification gates.

| Gate | Name |
|---|---|
| G1 | Structural |
| G2 | Methodological |
| G3 | Invariant |
| G4 | Functional |
| G5 | Competency |
| G6 | Evidence |
| G7 | Environment |

Applicable mandatory gates SHALL be satisfied before qualification.

## Resulting Qualification States

- NOT_EVALUATED.
- IN_PROGRESS.
- QUALIFIED.
- NOT_QUALIFIED.
- INCONCLUSIVE.
- SUSPENDED.

These states SHALL remain independent of skill lifecycle status and demonstrated competency level.

## Resulting Scenario Difficulty Categories

- D1 — Basic.
- D2 — Routine.
- D3 — Complex.
- D4 — Specialized.
- D5 — Exceptional.

Scenario difficulty SHALL remain distinct from competency level.

Successful execution of one difficulty category SHALL NOT automatically establish the corresponding competency level.

## Resulting Qualification Scope

Qualification SHALL identify applicable:

- Skill identity and version.
- Execution modes.
- Engineering responsibilities.
- Technical scope.
- Model and host.
- Available tools.
- Relevant reference versions.
- Evaluation conditions.
- Material limitations.

Qualification of one execution mode SHALL NOT automatically qualify another.

## Resulting Stable Scope Policy

A stable skill MAY expose experimental execution modes when their maturity and qualification boundaries remain explicit.

Experimental modes SHALL NOT be presented as qualified stable capabilities.

Final distribution requirements remain subject to the EPL versioning and distribution specification.

## Resulting L2 Qualification Objective

L2 qualification SHALL establish reliable routine professional performance within an explicitly bounded scope.

L2 qualification SHALL include representative routine scenarios and applicable boundary conditions.

Higher competency levels SHALL require appropriately more demanding evidence.

Specialist-level capability SHALL NOT constitute a universal stable qualification prerequisite.

## Alternatives Considered

The following alternatives were considered and rejected:

- Qualification based solely on aggregate scores.
- Qualification based on skill author approval.
- Automatic qualification after a fixed number of uses.
- Binary qualification outcomes without evidence distinctions.
- Universal qualification across all technologies.
- Fixed scenario counts for every skill.
- Equal weighting of all scenarios regardless of difficulty.
- Qualification based only on difficult scenarios.
- Arithmetic averaging of critical competency dimensions.
- Compensatory treatment of mandatory invariant violations.
- Qualification based on one successful invocation.
- Universal repetition counts for every scenario.
- Identical treatment of all evaluation errors.
- Qualification evidence containing only final levels.
- Autonomous skill self-qualification.
- Permanent qualification without reassessment.
- Automatic skill retirement after isolated failures.
- Automatic reinstatement after implementation changes.
- Publication of qualification levels without scope.
- Unversioned qualification criteria.

These alternatives were rejected because they would reduce qualification reliability, evidence quality, transparency, maintainability, or professional applicability.

## Consequences

### Positive

- Explicit qualification requirements.
- Non-compensatory mandatory gates.
- Realistic L2 qualification objectives.
- Scope-specific competency claims.
- Improved evaluation coverage.
- Appropriate scenario difficulty expectations.
- Critical competency dimension protection.
- Reliability assessment.
- Error-aware qualification.
- Traceable qualification authority.
- Evidence-driven reassessment.
- Scoped suspension and reinstatement.
- Transparent competency claims.
- Historical qualification preservation.

### Trade-Offs

- Qualification requires representative evaluation evidence.
- Critical gates may prevent qualification despite strong aggregate performance.
- Evaluation coverage requires discipline-specific judgment.
- Repetition increases evaluation effort.
- Qualification records require maintenance.
- Changes may trigger reassessment.
- Different modes may require separate qualification.
- Cross-environment competency claims require additional evidence.

## Formalization Clarifications

### Qualification Versus Evaluation

Evaluation produces observations and evidence.

Qualification determines whether that evidence satisfies applicable competency criteria.

These responsibilities SHALL remain distinct.

### Qualification Versus Lifecycle

Lifecycle status describes skill maturity.

Qualification status describes demonstrated competency assessment.

A stable lifecycle state does not independently establish every declared capability as qualified.

### Mode-Specific Qualification

Execution modes MAY possess independent qualification records.

Qualification SHALL NOT automatically transfer between modes.

### Mixed-Maturity Modes

A stable skill MAY include experimental modes when those modes are explicitly identified and excluded from qualified stable scope.

The distribution policy SHALL define applicable publication requirements.

### Invariant Verification

UNVERIFIED and INDETERMINATE invariant states do not establish conformance.

VIOLATED establishes nonconformance.

NOT_APPLICABLE requires justified applicability assessment.

### Qualification Evidence

Qualification evidence SHALL distinguish actual observations from expected or simulated results.

Unperformed evaluations SHALL NOT be represented as completed.

### Qualification Suspension

Suspension SHOULD remain proportional to affected qualification evidence.

An isolated deficiency does not automatically invalidate unrelated independently supported capabilities.

### Qualification Reinstatement

Correction alone does not establish restored qualification.

Reinstatement requires sufficient verification evidence and an authorized qualification decision.

## Constraints

This decision does not authorize:

- Autonomous qualification agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom qualification runtime.
- Unsupported competency claims.
- Qualification without evaluation evidence.
- Compensation for mandatory invariant failures.
- Automatic cross-platform competency transfer.
- Autonomous risk acceptance.
- Professional accreditation claims.
- Universal correctness or security guarantees.
- Silent qualification scope expansion.

## Resulting Artifacts

- specification/qualification-standard.md

## Deferred Formalization

The following responsibilities remain deferred:

- Evaluation scenario schemas.
- Evaluation execution procedures.
- Fixture validation methods.
- Scoring implementation.
- Numerical qualification thresholds.
- Statistical reliability treatment.
- Automated qualification validation.
- Machine-readable qualification record schemas.
- Host-specific evaluation procedures.

## Reassessment

This decision MAY be superseded through an explicitly accepted architectural decision supported by relevant evidence.

Material revisions SHALL identify affected qualification criteria, evaluation evidence, competency claims, execution modes, and supported environments.

Historical qualification records SHALL remain traceable.

Previously accepted normative requirements SHALL NOT be silently superseded.