# ADR-0009 — Professional Competency Model

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.8 — Professional Competency Model

## Context

The Engineering Practice Library requires a formal method for representing and evaluating professional engineering capability.

Skills must demonstrate useful technical competence without relying on unsupported claims of expertise.

A single competency label may conceal differences between engineering activities, technologies, and evaluation environments.

The competency model must therefore preserve the distinction between:

- Intended capability.
- Demonstrated capability.
- Competency dimensions.
- Evaluated responsibility.
- Evaluation environment.
- Overall qualification.
- Professional accreditation.

The model must remain compatible with independently invocable skills and must not require autonomous agents or orchestration.

## Decisions

### D-001 — Competency Representation

EPL SHALL use an overall competency qualification supported by a multidimensional competency profile.

Overall competency SHALL NOT conceal material limitations.

Accepted option: C.

### D-002 — Competency Scale

EPL SHALL establish five demonstrated competency levels:

- L1 — Foundational.
- L2 — Proficient.
- L3 — Advanced.
- L4 — Specialist.
- L5 — Expert.

Unqualified competency SHALL be represented separately.

L0 SHALL NOT constitute a demonstrated competency level.

Accepted option: C.

### D-003 — Initial Competency Target

The initial stable competency target SHALL be L2 — Proficient.

Higher competency levels MAY be pursued when supported by evaluation evidence.

Accepted option: B.

### D-004 — Competency Dimensions

EPL SHALL establish common competency dimensions with discipline-specific extensions.

The common dimensions are:

- Technical correctness.
- Methodology application.
- Problem analysis.
- Evidence quality.
- Boundary recognition.
- Communication quality.

Accepted option: C.

### D-005 — Competency Scope

Qualification SHALL remain bounded by explicitly evaluated responsibilities, technologies, and environments.

Qualification SHALL NOT automatically extend beyond its evaluated scope.

Accepted option: C.

### D-006 — Professional Profiles

Skills SHALL use discipline-based competency profiles.

Professional profiles SHALL NOT imply formal professional accreditation.

Accepted option: C.

### D-007 — Competency Progression

Competency progression SHALL require increasingly demanding evaluation evidence.

Skill versions and usage frequency SHALL NOT independently establish progression.

Accepted option: C.

### D-008 — Overall Competency Determination

Overall competency SHALL use qualification rules that prevent material critical weaknesses from being concealed by stronger dimensions.

Detailed aggregation rules remain subject to the qualification specification.

Accepted option: C.

### D-009 — Invariant Conformance

Applicable mandatory invariant gates SHALL be satisfied before stable competency qualification.

Invariant violations SHALL NOT be compensated for through unrelated performance scores.

Accepted option: C.

### D-010 — Uneven Competency

Qualification summaries SHALL disclose material strengths, weaknesses, and limitations.

Overall qualification SHALL remain bounded by demonstrated capability.

Accepted option: C.

### D-011 — Competency Reassessment

Material changes or newly established deficiencies SHALL trigger assessment of affected qualification evidence.

Qualification adjustments SHALL remain evidence-driven.

Accepted option: C.

### D-012 — Competency Portability

Competency SHALL NOT automatically transfer between models, hosts, or materially different execution environments.

Compatibility evidence and appropriate reassessment SHALL be required.

Accepted option: C.

### D-013 — Competency Transparency

Competency claims SHALL provide access to relevant supporting evidence and material limitations.

Presentation SHOULD remain proportional to user needs.

Accepted option: C.

### D-014 — Evaluation Independence

Competency qualification SHALL require reproducible or independently inspectable evaluation evidence.

Independent review SHOULD be used where appropriate.

Autonomous evaluation agents SHALL NOT be required.

Accepted option: C.

### D-015 — Public Competency Claims

Public competency claims SHALL use bounded EPL terminology.

Claims SHALL NOT imply professional accreditation, human-equivalent experience, or universal guarantees.

Accepted option: C.

### D-016 — Competency Evolution

Competency definitions SHALL be versioned.

Material changes SHALL trigger assessment of affected qualification evidence.

Accepted option: C.

## Resulting Competency Scale

| Level | Name |
|---|---|
| L1 | Foundational |
| L2 | Proficient |
| L3 | Advanced |
| L4 | Specialist |
| L5 | Expert |

An unqualified skill SHALL use a null demonstrated competency declaration.

## Resulting Competency Architecture

The competency model SHALL distinguish:

1. Professional discipline.
2. Competency profile.
3. Common competency dimensions.
4. Specialized competency dimensions.
5. Target competency.
6. Evaluation evidence.
7. Dimension-level results.
8. Overall qualification.
9. Evaluated scope.
10. Material limitations.

## Resulting Common Dimensions

- technical_correctness.
- methodology_application.
- problem_analysis.
- evidence_quality.
- boundary_recognition.
- communication_quality.

Additional dimensions MAY be introduced according to the declared engineering discipline.

## Resulting Qualification Principle

The overall competency level SHALL represent demonstrated capability within its evaluated scope.

Critical competency failures SHALL NOT be concealed through aggregation.

The exact qualification thresholds and aggregation rules SHALL be established by subsequent EPL specifications.

## Alternatives Considered

The following alternatives were considered and rejected:

- Single-dimensional competency labels.
- Unrestricted per-activity competency classifications.
- Informal competency descriptions without levels.
- Professional job titles as qualifications.
- Mandatory specialist-level competency.
- Competency inferred from skill version.
- Competency inferred from usage frequency.
- Universal qualification across technologies.
- Arithmetic averaging as the sole qualification method.
- Automatic qualification transfer between AI models.
- Competency scoring independent of invariant conformance.
- Permanent qualification regardless of material changes.
- Author-declared qualification without evaluation.
- Mandatory autonomous evaluation agents.
- Professional accreditation claims.
- Unversioned competency definitions.

These alternatives were rejected because they would reduce reliability, transparency, evaluation integrity, portability, or the practical usefulness of competency claims.

## Consequences

### Positive

- Realistic initial competency objectives.
- Clear distinction between target and demonstrated capability.
- Better visibility into technical strengths and limitations.
- Discipline-specific evaluation support.
- Explicit qualification boundaries.
- Reduced risk of misleading competency claims.
- Non-compensatory treatment of critical failures.
- Evidence-based progression.
- Portable competency methodology.
- Traceable qualification evolution.

### Trade-Offs

- Multidimensional evaluation requires additional evidence.
- Competency profiles require maintenance.
- Qualification may vary across environments.
- Some skills may remain unqualified during development.
- Higher competency levels require more demanding evaluation.
- Qualification reassessment may be necessary after material changes.
- Overall competency determination requires carefully designed criteria.

## Formalization Clarifications

### Unqualified Competency

An unqualified skill SHALL use:

`demonstrated_level: null`

This representation does not distinguish every possible qualification outcome.

Evaluation records SHALL separately identify whether a skill is unevaluated, insufficiently evaluated, or has failed applicable qualification criteria.

### L2 Proficiency

L2 constitutes the initial stable competency objective.

It represents reliable routine professional performance within a defined scope.

L2 SHALL NOT imply specialist or expert capability.

### Competency Dimensions

Common dimensions establish consistent evaluation categories.

Specialized dimensions support discipline-specific competency assessment.

Material weaknesses SHALL remain visible.

### Non-Compensatory Qualification

Applicable critical dimensions and mandatory invariant gates must be satisfied.

Strong performance in unrelated areas SHALL NOT compensate for their failure.

### Qualification Scope

Competency SHALL remain associated with its evaluated responsibilities, technologies, model, host, tools, and reference conditions.

### Competency Versus Accreditation

EPL competency qualification is an internal engineering assurance classification.

It SHALL NOT constitute professional accreditation or legal authorization.

## Constraints

This decision does not authorize:

- Unsupported competency claims.
- Automatic competency promotion.
- Universal competency transfer.
- Professional accreditation claims.
- Human-equivalent expertise claims.
- Qualification without evaluation evidence.
- Compensation for mandatory invariant violations.
- Autonomous agents.
- Mandatory skill orchestration.
- A custom evaluation runtime.

## Resulting Artifacts

- specification/competency-model.md

## Deferred Formalization

The following responsibilities remain deferred:

- Dimension-level qualification thresholds.
- Aggregation and scoring rules.
- Evaluation sample sizes.
- Statistical reliability criteria.
- Qualification record schemas.
- Qualification suspension and reinstatement.
- Evaluation execution methodology.
- Automated qualification tooling.

## Reassessment

This decision MAY be superseded through an explicitly accepted architectural decision supported by relevant evidence.

Material revisions SHALL preserve historical competency definitions, qualification evidence, and affected skill traceability.