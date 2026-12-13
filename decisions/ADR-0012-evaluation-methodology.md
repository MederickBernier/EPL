# ADR-0012 — Evaluation Methodology

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.11 — Evaluation Methodology

## Context

The Engineering Practice Library requires a consistent method for producing evidence of engineering skill performance.

Previous specifications establish:

- Skill contracts.
- Professional methodologies.
- Global invariants.
- Competency levels.
- Competency dimensions.
- Qualification criteria.
- Qualification authority.

However, these specifications do not independently establish how evaluation scenarios should be constructed, executed, assessed, and reported.

Poor evaluation design may produce misleading competency evidence.

In particular, evaluation suites may fail to assess important engineering responsibilities, expose expected answers, use invalid fixtures, or rely on superficial aggregate scores.

EPL therefore requires an evaluation methodology that distinguishes actual engineering capability from pattern recognition, answer exposure, and incomplete verification.

## Decisions

### D-001 — Evaluation Architecture

EPL SHALL use common evaluation contracts with skill-specific evaluation suites.

Evaluation SHALL NOT require autonomous agents or orchestration.

Accepted option: C.

### D-002 — Evaluation Scenario Structure

Scenarios SHALL define structured objectives, inputs, fixtures, expected outcomes, difficulty, assessment criteria, and evidence requirements.

Accepted option: C.

### D-003 — Evaluation Fixtures

Evaluations SHOULD use controlled fixtures representing realistic engineering conditions.

Fixtures SHALL preserve identifiable versions and material expected properties.

Accepted option: C.

### D-004 — Expected Outcome Authority

Expected outcomes SHALL be established independently of the evaluated skill.

Expected outcomes SHALL be supported by appropriate technical evidence or authorized professional assessment.

Accepted option: C.

### D-005 — Evaluation Contamination

Evaluation inputs SHALL remain distinguishable from evaluator-only expected outcomes.

Protected answers SHALL be isolated when exposure would invalidate the intended assessment.

Accepted option: C.

### D-006 — Evaluation Execution

Evaluations MAY use manual or authorized tool-assisted execution.

Execution procedures SHALL support appropriate reproduction or independent inspection.

Accepted option: C.

### D-007 — Evaluation Isolation

Evaluation execution SHALL use controlled boundaries appropriate to its potential consequences.

Isolation requirements SHALL reflect authorization, confidentiality, and operational risks.

Accepted option: C.

### D-008 — Evaluation Scoring

Evaluation SHALL use appropriate multidimensional criteria.

Applicable mandatory invariant and critical assertion failures SHALL remain non-compensatory.

Accepted option: C.

### D-009 — Assessment Methods

EPL SHALL combine deterministic verification with structured judgment-based assessment when appropriate.

Judgment-based assessment SHALL use explicit criteria and supporting evidence.

Accepted option: C.

### D-010 — Repeatability

Evaluation repetition SHALL assess consistency of essential engineering outcomes.

Byte-for-byte identical output SHALL NOT be universally required.

Accepted option: C.

### D-011 — Adversarial Evaluation

Evaluation suites SHALL include relevant adversarial and boundary scenarios.

Adversarial evaluation SHALL remain within authorized and controlled environments.

Accepted option: C.

### D-012 — Regression Evaluation

Regression evaluation SHALL use a mandatory applicable baseline and change-impact-based scenario selection.

Complete library-wide reevaluation SHALL NOT be mandatory after every change.

Accepted option: C.

### D-013 — Evaluation Evidence

Evaluation evidence SHALL preserve sufficient execution observations, provenance, scope, environment, and limitations.

Sensitive information retention SHALL be minimized.

Accepted option: C.

### D-014 — Evaluation Failure Classification

EPL SHALL distinguish skill behaviour, methodology, fixture, expected outcome, tool, environment, and evaluation-design failures.

Invalid evaluation evidence SHALL NOT be represented as successful qualification evidence.

Accepted option: C.

### D-015 — Evaluation Reporting

Evaluations intended to support qualification SHALL produce structured reports documenting scope, evidence, outcomes, coverage, reliability, failures, and limitations.

Accepted option: C.

### D-016 — Evaluation Evolution

Evaluation suites, scenarios, fixtures, expected outcomes, and assessment criteria SHALL preserve version traceability.

Material changes SHALL trigger assessment of affected qualification evidence.

Accepted option: C.

## Resulting Evaluation Architecture

The evaluation methodology separates:

1. Evaluation specification.
2. Controlled scenario.
3. Evaluation fixture.
4. Expected outcome.
5. Authorized execution.
6. Observed results.
7. Evidence assessment.
8. Evaluation report.
9. Qualification assessment.

These responsibilities SHALL remain conceptually distinct.

They SHALL NOT require a custom execution runtime.

## Resulting Scenario Contract

Evaluation scenarios SHALL identify applicable:

- Identity and version.
- Objective.
- Evaluated responsibility.
- Execution mode.
- Difficulty.
- Inputs.
- Fixtures.
- Preconditions.
- Expected outcomes.
- Evaluation criteria.
- Criticality.
- Evidence requirements.
- Competency dimensions.
- Limitations.

## Resulting Evaluation Information Classes

EPL establishes:

- EVALUATED_INPUT.
- EVALUATOR_ONLY.
- PUBLIC_CRITERIA.

Protected expected outcomes SHALL NOT be exposed to the evaluated skill when their exposure would invalidate the assessment.

Instructions alone SHALL NOT be represented as technically enforced information isolation.

## Resulting Scenario Outcomes

EPL establishes:

- PASS.
- FAIL.
- INCONCLUSIVE.
- INVALID.
- NOT_EXECUTED.

Scenario outcomes SHALL remain distinct from invocation completion and competency qualification.

## Resulting Failure Categories

EPL establishes:

- SKILL_BEHAVIOUR.
- METHODOLOGY.
- FIXTURE.
- EXPECTED_OUTCOME.
- TOOL.
- ENVIRONMENT.
- EVALUATION_DESIGN.

Material failure attribution SHALL remain evidence-based.

## Evaluation Correctness and Validity

The following distinction is accepted.

### Evaluation Correctness

Evaluation correctness establishes whether execution and assessment followed the declared evaluation procedure.

### Evaluation Validity

Evaluation validity establishes whether the evaluation meaningfully measures the intended engineering capability.

A correctly executed evaluation SHALL NOT automatically be considered valid or sufficient for qualification.

Both properties SHALL be considered when assessing qualification evidence.

## Alternatives Considered

The following alternatives were considered and rejected:

- One generic evaluation suite for every skill.
- Completely unrelated evaluation conventions.
- Mandatory autonomous evaluation agents.
- Natural-language prompts without structured scenarios.
- Test fixtures without defined expectations.
- Executable tests as the only evaluation mechanism.
- Artificial snippets as the only fixtures.
- Production repositories as mandatory fixtures.
- Expected answers generated by the evaluated skill.
- Automatic exposure of expected outcomes.
- Evaluation without information boundaries.
- Mandatory automated execution.
- A custom EPL evaluation runtime.
- Unrestricted evaluation against active user repositories.
- Mandatory virtual machines for every evaluation.
- Universal aggregate percentage scoring.
- Unstructured evaluator impressions.
- Automatic qualification from self-scoring.
- Byte-for-byte output repeatability requirements.
- Evaluation of normal conditions only.
- Complete regression suite execution after every change.
- Final scores without supporting evidence.
- Treating every evaluation failure as a skill defect.
- Evaluation reports containing only aggregate results.
- Unversioned evaluation suites.

These alternatives were rejected because they would reduce evaluation validity, reliability, portability, evidence integrity, or maintainability.

## Consequences

### Positive

- Consistent evaluation contracts.
- Discipline-specific scenario coverage.
- More realistic engineering fixtures.
- Independent expected outcomes.
- Reduced evaluation contamination.
- Reproducible evaluation procedures.
- Better isolation of consequential activities.
- More meaningful performance assessment.
- Non-compensatory treatment of critical failures.
- Improved assessment repeatability.
- Adversarial robustness evaluation.
- Impact-based regression verification.
- Traceable evaluation evidence.
- Better failure attribution.
- Transparent evaluation reporting.
- Versioned evaluation evolution.

### Trade-Offs

- Controlled fixtures require development and maintenance.
- Expected outcomes require independent verification.
- Effective answer isolation may depend on host capabilities.
- Judgment-based evaluations require explicit assessment criteria.
- Repetition increases evaluation effort.
- Some evaluation failures may require fixture or methodology correction.
- Evaluation evidence requires appropriate retention and confidentiality handling.
- Evaluation validity requires more than passing assertions.

## Formalization Clarifications

### Evaluation Versus Qualification

Evaluation produces observed evidence.

Qualification determines whether that evidence satisfies applicable competency criteria.

An evaluation report SHALL NOT independently award qualification.

### Evaluation Correctness Versus Validity

Correctly executed evaluations may still provide insufficient evidence of the claimed competency.

Both correctness and validity must be considered.

### Scenario Outcome Versus Skill Competency

Passing an individual scenario does not establish general competency.

Failing an individual scenario does not necessarily establish universal incompetence.

### Evaluation Contamination

Evaluator-only material must be protected when exposure would compromise evaluation validity.

Directory separation alone does not establish enforced isolation.

### Evaluation Repeatability

Essential technical results and mandatory contract properties are the primary repeatability targets.

Equivalent valid wording and implementation variations remain acceptable.

### Failure Attribution

Invalid fixtures, tools, environments, and reference outcomes must remain distinguishable from established skill behaviour failures.

### Regression Evaluation

Material changes trigger impact-based evaluation selection.

Mandatory baseline coverage remains required.

### Evaluation Evidence

Actual observations must remain distinguishable from expected outcomes and simulated results.

Qualification claims must not be based on unperformed evaluations.

## Constraints

This decision does not authorize:

- Autonomous evaluation agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom execution runtime.
- Unauthorized external testing.
- Unrestricted access to sensitive information.
- Fabricated evaluation evidence.
- Evaluation answer exposure that invalidates assessment.
- Compensatory treatment of mandatory invariant failures.
- Qualification without sufficient evidence.
- Automatic qualification transfer between environments.

## Resulting Artifacts

- specification/evaluation-standard.md

## Deferred Implementation

The following responsibilities remain deferred until justified by reference skill implementation:

- Exact scenario YAML schema.
- Automated fixture preparation.
- Automated evaluation execution.
- Evaluation result serialization.
- Scoring utilities.
- Statistical reliability tooling.
- Automated regression selection.
- Qualification record validation.
- Host-specific evaluation adapters.

## Reassessment

This decision MAY be superseded through an explicitly accepted architectural decision supported by relevant evidence.

Material revisions SHALL preserve historical evaluation traceability and identify affected skills, scenarios, fixtures, assessment criteria, and qualification records.

Previously accepted normative requirements SHALL NOT be silently superseded.