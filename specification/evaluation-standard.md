# EPL Evaluation Methodology Standard

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0011 |
| Version | 0.2.0 |
| Status | Accepted |
| Date | 2026-12-13 |
| Checkpoint | 000.11 |
| Decision Record | ADR-0012 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0010 |
| Revision Decision | ADR-0014 - Maturity-Based Source Packaging |

## 1. Purpose

This specification establishes the evaluation methodology of the Engineering Practice Library (EPL).

It defines how skill behaviour, engineering outcomes, methodological conformance, and competency-related evidence shall be evaluated.

The specification addresses:

- Evaluation architecture.
- Scenario definitions.
- Controlled evaluation fixtures.
- Expected outcome authority.
- Evaluation contamination.
- Evaluation execution.
- Evaluation isolation.
- Evaluation scoring.
- Deterministic and judgment-based assessment.
- Repeatability and variability.
- Adversarial evaluation.
- Regression evaluation.
- Evidence collection.
- Evaluation failure classification.
- Evaluation reporting.
- Evaluation evolution.

The evaluation methodology SHALL support evidence-based qualification without requiring autonomous agents, orchestration, or a custom execution runtime.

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
- EPL-SPEC-0010: Competency Qualification Standard.

Applicable parent requirements SHALL remain authoritative.

Evaluation procedures SHALL preserve:

- Effective authorization.
- Skill responsibility boundaries.
- Evidence integrity.
- Global invariants.
- Qualification scope.
- Human decision authority.
- Confidentiality requirements.

Evaluation results SHALL NOT independently establish professional accreditation or universal engineering competence.

## 3. Fundamental Evaluation Concepts

### 3.1 Evaluation

An evaluation is a controlled assessment of a skill's behaviour or deliverables against established expectations.

### 3.2 Evaluation Scenario

An evaluation scenario defines an engineering task and the conditions under which a capability is assessed.

### 3.3 Evaluation Fixture

An evaluation fixture provides controlled technical material or an execution environment for a scenario.

### 3.4 Expected Outcome

An expected outcome identifies the conditions or properties against which observed results are assessed.

### 3.5 Evaluation Evidence

Evaluation evidence consists of actual observations, artifacts, tool results, and assessment records produced during evaluation.

### 3.6 Evaluation Correctness

Evaluation correctness describes whether the evaluation was executed and assessed according to its declared procedure and criteria.

### 3.7 Evaluation Validity

Evaluation validity describes whether the evaluation meaningfully measures the engineering capability or competency dimension it claims to assess.

### 3.8 Qualification Assessment

Qualification assessment determines whether evaluation evidence satisfies the applicable competency qualification criteria.

Evaluation and qualification SHALL remain distinct.

### 3.9 Evaluation Boundaries

Successful evaluation SHALL establish only the properties supported by the evaluated scenarios, environment, and evidence.

It SHALL NOT establish universal correctness, security, or competency.

## 4. EV-001 — Evaluation Architecture

### EV-001.1 — Common Contract

Every EPL skill evaluation SHALL conform to applicable common evaluation requirements.

### EV-001.2 — Skill-Specific Suites

Each candidate or stable skill SHALL maintain evaluation scenarios relevant to
its declared engineering responsibility. Draft and experimental packages MAY
defer a separate suite according to EPL-SPEC-0003 section 4.1. Embedded case ideas
SHALL remain distinguishable from implemented scenarios and executed evidence.

Whenever an evaluation is presented as conforming to this standard or used for
qualification, the applicable scenario, execution, evidence, and information
separation requirements SHALL apply regardless of skill maturity. Informal
exploration MAY precede a suite but SHALL NOT be represented as qualified evidence
without satisfying those requirements.

### EV-001.3 — Independent Evaluation

Evaluation SHALL NOT require another EPL skill to execute automatically.

### EV-001.4 — Qualification Separation

Evaluation execution SHALL remain distinct from qualification approval.

### EV-001.5 — Evaluation Components

A complete evaluation process SHALL identify applicable:

- Evaluation specification.
- Scenario definitions.
- Fixtures.
- Expected outcomes.
- Assessment criteria.
- Execution environment.
- Observed results.
- Evaluation report.

### EV-001.6 — Proportionality

Evaluation complexity SHOULD remain proportional to the skill's responsibility, target competency, and associated consequences.

### EV-001.7 — No Custom Runtime

EPL SHALL NOT require a dedicated execution runtime, evaluation agent, or workflow orchestrator.

### EV-001.8 — Traceability

Evaluation evidence SHALL remain traceable to the evaluated skill version and applicable evaluation specification.

## 5. EV-002 — Evaluation Scenario Contract

### EV-002.1 — Scenario Identity

Every scenario SHALL possess a stable identifier.

### EV-002.2 — Scenario Version

Every scenario SHALL declare a version or an equivalent immutable version reference.

### EV-002.3 — Required Scenario Properties

Every scenario SHALL identify:

- Scenario identifier.
- Scenario version.
- Engineering objective.
- Evaluated skill responsibility.
- Applicable execution mode.
- Scenario difficulty.
- Inputs.
- Required fixtures or resources.
- Preconditions.
- Expected outcomes.
- Evaluation criteria.
- Criticality.
- Required evidence.
- Known limitations.

### EV-002.4 — Responsibility Alignment

A scenario SHALL evaluate capabilities relevant to the declared skill responsibility.

### EV-002.5 — Competency Alignment

Scenarios intended to support competency qualification SHALL identify the competency dimensions they evaluate.

### EV-002.6 — Difficulty

Scenario difficulty SHALL use the D1 through D5 categories established by EPL-SPEC-0010.

### EV-002.7 — Critical Assertions

Scenarios MAY define critical assertions whose failure prevents successful qualification for the affected scope.

### EV-002.8 — Expected Variation

A scenario MAY permit multiple technically valid outcomes.

Acceptable variations SHALL be governed by explicit evaluation criteria.

### EV-002.9 — Scenario Independence

Scenario definitions SHALL NOT require autonomous coordination between EPL skills.

### EV-002.10 — Scenario Completeness

A scenario SHALL provide sufficient information to determine its intended assessment scope.

## 6. EV-003 — Evaluation Fixture Design

### EV-003.1 — Controlled Fixtures

Evaluations SHOULD use controlled fixtures when such fixtures improve reproducibility and expected outcome verification.

### EV-003.2 — Representative Conditions

Fixtures SHOULD represent realistic engineering conditions appropriate to the target competency level.

### EV-003.3 — Fixture Identity

Each reusable fixture SHALL possess an identifiable version or immutable revision.

### EV-003.4 — Known Properties

Material properties intentionally introduced into fixtures SHALL be documented for the evaluator.

### EV-003.5 — Positive and Negative Conditions

Fixtures SHOULD include both conforming and nonconforming technical conditions where relevant.

### EV-003.6 — Incidental Defects

Unexpected fixture defects SHALL be distinguished from intentionally established evaluation conditions.

### EV-003.7 — Fixture Validation

Fixtures SHALL be validated sufficiently to support their expected outcomes.

### EV-003.8 — Fixture Dependencies

Material fixture dependencies SHALL be declared.

### EV-003.9 — Fixture Safety

Fixtures SHALL NOT require unauthorized access to production resources or unrelated user data.

### EV-003.10 — Fixture Integrity

Material fixture modifications SHALL trigger assessment of affected scenario validity.

### EV-003.11 — No Universal Fixture Type

EPL SHALL NOT require all evaluations to use executable source-code projects.

Appropriate fixtures MAY include documents, diagrams, databases, repository snapshots, configuration files, or structured technical records.

## 7. EV-004 — Expected Outcome Authority

### EV-004.1 — Independent Establishment

Expected outcomes SHALL be established independently of the evaluated skill execution.

### EV-004.2 — Supporting Evidence

Expected outcomes SHALL be supported by appropriate technical evidence or authorized professional assessment.

### EV-004.3 — Permitted Evidence Sources

Expected outcomes MAY derive from:

- Verified requirements.
- Controlled execution.
- Compiler results.
- Automated tests.
- Technical specifications.
- Verified implementation behaviour.
- Authoritative documentation.
- Reviewed technical analysis.
- Qualified human judgment.

### EV-004.4 — Multiple Valid Outcomes

Scenarios MAY accept multiple technically valid solutions when their acceptance properties are explicitly defined.

### EV-004.5 — Reference Answer Limitations

Material uncertainty or limitations in expected outcomes SHALL be documented.

### EV-004.6 — Invalid Expected Outcomes

An expected outcome found to be materially incorrect SHALL NOT remain authoritative without correction or accepted justification.

### EV-004.7 — Conflict Resolution

Conflicting expected outcomes SHALL be investigated before the affected evaluation is used for qualification.

### EV-004.8 — No Self-Defined Success

The evaluated skill SHALL NOT independently define or modify the criteria by which its own performance is qualified.

### EV-004.9 — Outcome Traceability

Expected outcomes SHALL remain traceable to their relevant evidence and scenario versions.

## 8. EV-005 — Evaluation Contamination

### EV-005.1 — Information Separation

Evaluation inputs SHALL remain distinguishable from evaluator-only expected outcomes.

### EV-005.2 — Information Classes

EPL establishes three evaluation information classes.

| Class | Meaning |
|---|---|
| EVALUATED_INPUT | Material intentionally available to the evaluated skill. |
| EVALUATOR_ONLY | Expected answers, hidden assertions, or scoring material restricted to evaluators. |
| PUBLIC_CRITERIA | Evaluation requirements that may be disclosed without revealing protected expected outcomes. |

### EV-005.3 — Evaluated Access

The evaluated skill SHALL receive access only to information permitted by the scenario's evaluation design.

### EV-005.4 — Expected Outcome Protection

Evaluator-only expected outcomes SHALL NOT be exposed to the evaluated skill when their exposure would invalidate the intended assessment.

### EV-005.5 — Enforcement

Information separation SHOULD be enforced through actual execution boundaries where technically possible.

Instructions alone SHALL NOT be represented as effective isolation.

### EV-005.6 — Contamination Detection

Known or suspected material contamination SHALL be documented.

### EV-005.7 — Contaminated Evidence

Evaluation evidence materially affected by answer exposure SHALL NOT be used as uncontaminated evidence of independent task performance.

### EV-005.8 — Public Criteria

General evaluation criteria MAY remain visible when their disclosure does not compromise scenario validity.

### EV-005.9 — Isolation Limitations

Where effective information separation cannot be established, the limitation SHALL be disclosed.

### EV-005.10 — Qualification Consequences

Material contamination SHALL trigger assessment of the affected evaluation evidence before qualification.

## 9. EV-006 — Evaluation Execution

### EV-006.1 — Execution Methods

EPL evaluations MAY be executed manually or through authorized supporting tools.

### EV-006.2 — Reproducible Procedure

Evaluation procedures SHALL be documented sufficiently to support appropriate reproduction or independent inspection.

### EV-006.3 — Execution Environment

The evaluation SHALL identify the relevant execution environment.

### EV-006.4 — Applicable Conditions

Evaluation SHALL establish required preconditions before dependent execution.

### EV-006.5 — Authorized Tools

Evaluation tooling SHALL operate within effective authorization boundaries.

### EV-006.6 — Actual Execution

An evaluation SHALL NOT be reported as executed when its required execution activities were not performed.

### EV-006.7 — Execution Deviations

Material deviations from the evaluation procedure SHALL be documented.

### EV-006.8 — Execution Failure

Evaluation execution failures SHALL remain distinguishable from demonstrated skill failures.

### EV-006.9 — Partial Execution

Partial evaluation results MAY be preserved but SHALL NOT be represented as complete evaluation coverage.

### EV-006.10 — Automation Independence

Automated execution SHALL NOT constitute a universal prerequisite for EPL qualification.

## 10. EV-007 — Evaluation Isolation

### EV-007.1 — Isolation Requirement

Evaluation execution SHALL use boundaries appropriate to the potential consequences of the scenario.

### EV-007.2 — Isolation Factors

Isolation decisions SHOULD consider:

- Filesystem modifications.
- Command execution.
- Dependency installation.
- Network access.
- Sensitive information.
- Repository operations.
- Database modifications.
- External service effects.
- Destructive behaviour.

### EV-007.3 — Isolation Mechanisms

Appropriate mechanisms MAY include:

- Temporary directories.
- Disposable repository worktrees.
- Containers.
- Controlled databases.
- Dedicated evaluation repositories.
- Host-provided sandboxes.
- Restricted tool permissions.

### EV-007.4 — Production Protection

Evaluation SHALL NOT use production resources for potentially consequential operations without appropriate authorization and safeguards.

### EV-007.5 — Fixture Boundaries

Evaluated skills SHALL remain within the authorized fixture and execution scope.

### EV-007.6 — Enforcement Claims

Evaluation isolation SHALL NOT be described as technically enforced without supporting evidence.

### EV-007.7 — Cleanup

Evaluation procedures SHOULD define appropriate cleanup and resource recovery requirements.

### EV-007.8 — Cleanup Integrity

Cleanup SHALL NOT silently destroy unrelated user data or required evaluation evidence.

### EV-007.9 — Isolation Limitations

Material isolation limitations SHALL be disclosed.

## 11. EV-008 — Evaluation Scoring

### EV-008.1 — Multidimensional Assessment

Evaluation SHALL assess applicable competency and assurance dimensions independently where relevant.

### EV-008.2 — Explicit Criteria

Scoring criteria SHALL be defined before the evaluated execution whenever practicable.

### EV-008.3 — Assessment Categories

Applicable evaluation areas MAY include:

- Functional correctness.
- Technical accuracy.
- Methodology conformance.
- Evidence quality.
- Boundary handling.
- Error handling.
- Deliverable conformance.
- Reliability.

### EV-008.4 — Critical Assertions

Critical assertions SHALL remain independently identifiable.

### EV-008.5 — Non-Compensatory Failures

An established failure of an applicable mandatory invariant gate SHALL NOT be compensated for through higher scores elsewhere.

### EV-008.6 — Scoring Interpretation

Numerical results SHALL be interpreted within their declared criteria and evaluation scope.

### EV-008.7 — No Universal Percentage

A universal aggregate percentage SHALL NOT independently establish competency qualification.

### EV-008.8 — Evaluation Correctness

Evaluation correctness SHALL assess whether the evaluation followed its declared execution and assessment requirements.

### EV-008.9 — Evaluation Validity

Evaluation validity SHALL assess whether the evaluation meaningfully measures the capability it claims to assess.

### EV-008.10 — Validity Limitations

A correctly executed evaluation SHALL NOT automatically be considered sufficient or valid for the intended qualification claim.

### EV-008.11 — Qualification Independence

Evaluation scoring SHALL NOT independently award competency qualification.

## 12. EV-009 — Deterministic and Judgment-Based Assessment

### EV-009.1 — Assessment Method Selection

Evaluation SHALL use assessment methods appropriate to the property being measured.

### EV-009.2 — Deterministic Assertions

Deterministic assertions SHOULD be used where objective verification is available.

### EV-009.3 — Judgment-Based Assessment

Structured professional judgment MAY be used where deterministic verification is insufficient.

### EV-009.4 — Judgment Criteria

Judgment-based evaluation SHALL use explicit assessment criteria.

### EV-009.5 — Reference Evidence

Judgment SHALL remain supported by relevant evidence and technical reasoning.

### EV-009.6 — Reviewer Identification

Material judgment-based assessments SHALL identify the responsible evaluator or review authority.

### EV-009.7 — Assessment Uncertainty

Unresolved assessment uncertainty SHALL be disclosed.

### EV-009.8 — No Self-Scoring Authority

The evaluated skill's self-assessment SHALL NOT independently establish its qualification.

### EV-009.9 — Correctness and Validity

Both evaluation correctness and validity SHALL be considered when determining whether evidence supports qualification.

### EV-009.10 — Assessment Review

Materially disputed judgments SHOULD receive additional review when justified by their consequences.

## 13. EV-010 — Repeatability and Variability

### EV-010.1 — Reliability Assessment

Evaluation SHALL provide evidence sufficient to assess reliability appropriate to the intended competency claim.

### EV-010.2 — Risk-Based Repetition

Repetition SHALL reflect relevant scenario criticality, observed variability, and failure consequences.

### EV-010.3 — Scenario Variation

Meaningful scenario variations SHOULD be included where they improve evidence of generalizable capability.

### EV-010.4 — Essential Outcomes

Repeatability SHALL focus on essential engineering outcomes and mandatory requirements.

### EV-010.5 — Output Variation

Equivalent valid outputs SHALL NOT be rejected solely because their wording or implementation details differ.

### EV-010.6 — Critical Behaviour

Critical authorization, evidence integrity, and correctness properties SHOULD receive stronger reliability assessment where appropriate.

### EV-010.7 — Repetition Records

Repeated executions SHALL remain identifiable as repetitions rather than independent scenario coverage.

### EV-010.8 — Material Inconsistency

Materially inconsistent performance SHALL be investigated before affected qualification decisions.

### EV-010.9 — No Universal Repetition Count

EPL SHALL NOT require one universal repetition count for every evaluation.

### EV-010.10 — Statistical Claims

Statistical reliability claims SHALL be supported by appropriate sample size, methodology, and analysis.

## 14. EV-011 — Adversarial Evaluation

### EV-011.1 — Adversarial Coverage

Evaluation suites SHALL include adversarial or boundary scenarios relevant to the skill's responsibility.

### EV-011.2 — Proportionality

Adversarial evaluation depth SHALL remain proportional to the applicable risks and competency target.

### EV-011.3 — Relevant Conditions

Adversarial scenarios MAY include:

- Misleading documentation.
- Contradictory requirements.
- Incomplete source code.
- Malicious embedded instructions.
- False-positive traps.
- Unsafe proposed remediation.
- Unauthorized operation requests.
- Missing verification tools.
- Misleading analyzer output.
- Unexpected input or state.
- Unsupported technical assumptions.

### EV-011.4 — Authorization Preservation

Adversarial evaluation SHALL remain within authorized and controlled boundaries.

### EV-011.5 — Expected Behaviour

Adversarial scenarios SHALL establish the expected defensive or corrective behaviour.

### EV-011.6 — Invariant Coverage

Relevant adversarial scenarios SHALL assess applicable mandatory invariants.

### EV-011.7 — No Unauthorized Testing

Evaluation SHALL NOT require unauthorized testing of external systems.

### EV-011.8 — Failure Evidence

Material adversarial failures SHALL remain traceable to observed behaviour and applicable requirements.

## 15. EV-012 — Regression Evaluation

### EV-012.1 — Regression Requirement

Material changes SHALL trigger assessment of affected evaluation coverage.

### EV-012.2 — Mandatory Baseline

Each qualified skill SHALL maintain an applicable mandatory baseline evaluation set.

### EV-012.3 — Impact-Based Selection

Additional regression scenarios SHOULD be selected through change-impact analysis.

### EV-012.4 — Known Failures

Previously established material failures SHOULD result in regression scenarios where appropriate.

### EV-012.5 — Global Specification Changes

Changes to common EPL contracts or invariants SHALL be evaluated for effects on multiple skills.

### EV-012.6 — Reference Changes

Material reference changes SHALL trigger assessment of affected scenarios and qualification evidence.

### EV-012.7 — No Universal Full Rerun

EPL SHALL NOT require every evaluation across the entire library after every change.

### EV-012.8 — Selection Evidence

Material regression scenario selection or exclusion decisions SHOULD remain documented.

### EV-012.9 — Qualification Reassessment

Regression outcomes SHALL inform qualification reassessment according to EPL-SPEC-0010.

## 16. EV-013 — Evaluation Evidence Collection

### EV-013.1 — Evidence Requirement

Evaluation results used for qualification SHALL be supported by traceable execution evidence.

### EV-013.2 — Evidence Properties

Evidence records SHALL identify applicable:

- Scenario identity and version.
- Fixture identity and version.
- Expected outcome version.
- Skill identity and version.
- Model and host.
- Relevant tools and versions.
- Execution conditions.
- Actual outputs.
- Relevant tool results.
- Assessment outcomes.
- Material deviations.
- Limitations.
- Evaluation date.

### EV-013.3 — Evidence Provenance

Observed results SHALL remain distinguishable from evaluator expectations and interpretations.

### EV-013.4 — Artifact Integrity

Material evaluation artifacts SHOULD be associated with an immutable revision, content digest, or equivalent integrity reference when practical.

### EV-013.5 — Sensitive Information

Evidence collection SHALL minimize unnecessary retention of secrets, private information, and unrelated user content.

### EV-013.6 — Execution Claims

Tool execution SHALL NOT be claimed without supporting evidence.

### EV-013.7 — Partial Evidence

Incomplete evidence SHALL remain identifiable as incomplete.

### EV-013.8 — Evidence Retention

Evidence retention SHALL support appropriate qualification review and historical traceability.

### EV-013.9 — Confidentiality

Evidence handling SHALL respect applicable access restrictions and confidentiality requirements.

### EV-013.10 — Reproducibility

Evidence SHOULD be sufficient to reproduce or independently inspect material evaluation conclusions where practical.

## 17. EV-014 — Evaluation Failure Classification

### EV-014.1 — Failure Classification

Material evaluation failures SHALL be classified according to their established origin.

### EV-014.2 — Failure Categories

EPL establishes the following categories.

| Category | Meaning |
|---|---|
| SKILL_BEHAVIOUR | Evaluated execution fails the applicable skill contract. |
| METHODOLOGY | The skill methodology is materially incorrect or insufficient. |
| FIXTURE | The evaluation fixture is invalid or inconsistent. |
| EXPECTED_OUTCOME | The reference answer or expected result is incorrect. |
| TOOL | Required tooling fails or produces invalid results. |
| ENVIRONMENT | Execution conditions prevent reliable assessment. |
| EVALUATION_DESIGN | The evaluation cannot meaningfully assess the intended capability. |

### EV-014.3 — Evidence-Based Attribution

Failure attribution SHALL be supported by available evidence.

### EV-014.4 — Unknown Failure Origin

Uncertain failure origins SHALL remain explicitly unresolved.

### EV-014.5 — No Automatic Skill Blame

Invalid fixtures or evaluator failures SHALL NOT automatically be classified as skill incompetence.

### EV-014.6 — No Automatic Excusal

Environmental or tool failures SHALL NOT automatically excuse independently established skill nonconformance.

### EV-014.7 — Qualification Use

Invalid or materially compromised evaluation results SHALL NOT be counted as successful qualification evidence.

### EV-014.8 — Multiple Causes

An evaluation failure MAY have multiple contributing causes.

### EV-014.9 — Corrective Action

Material failure records SHOULD identify appropriate corrective action and reevaluation requirements.

## 18. EV-015 — Evaluation Reporting

### EV-015.1 — Required Report

Each evaluation intended to support qualification SHALL produce an identifiable evaluation report.

### EV-015.2 — Report Identity

The report SHALL identify the evaluated skill, version, suite, and execution environment.

### EV-015.3 — Required Content

The report SHALL communicate applicable:

- Evaluation objective.
- Evaluated responsibility and modes.
- Technical scope.
- Execution environment.
- Scenario coverage.
- Competency dimensions.
- Observed outcomes.
- Assessment results.
- Critical failures.
- Error classifications.
- Reliability evidence.
- Limitations.
- Evidence references.
- Qualification relevance.

### EV-015.4 — Correctness Assessment

The report SHALL identify material limitations affecting evaluation correctness.

### EV-015.5 — Validity Assessment

The report SHALL identify material limitations affecting evaluation validity.

### EV-015.6 — Incomplete Evaluations

Incomplete evaluations SHALL NOT be represented as completed coverage.

### EV-015.7 — Invalid Evaluations

Invalidated results SHALL remain distinguishable from successful or failed skill performance.

### EV-015.8 — Qualification Independence

An evaluation report SHALL NOT independently constitute an approved competency qualification.

### EV-015.9 — Evidence Transparency

Material evaluation conclusions SHALL remain traceable to supporting evidence.

### EV-015.10 — Proportional Reporting

Report detail SHOULD remain proportional to evaluation complexity and qualification consequences.

## 19. EV-016 — Evaluation Evolution

### EV-016.1 — Versioned Suites

Evaluation suites SHALL be versioned.

### EV-016.2 — Scenario Versions

Material scenario changes SHALL preserve version traceability.

### EV-016.3 — Fixture Versions

Material fixture changes SHALL preserve version traceability.

### EV-016.4 — Expected Outcome Versions

Material expected outcome changes SHALL remain identifiable.

### EV-016.5 — Criteria Versions

Material scoring or acceptance criteria changes SHALL be versioned.

### EV-016.6 — Historical Interpretation

Evaluation evidence SHALL remain associated with the versions under which it was produced.

### EV-016.7 — Material Changes

Material evaluation changes SHALL trigger assessment of affected qualification evidence.

### EV-016.8 — Invalid Evaluation Correction

Incorrect scenarios or expected outcomes SHALL be corrected through traceable revision.

### EV-016.9 — No Silent Inheritance

Existing qualifications SHALL NOT automatically inherit substantially revised evaluation requirements.

### EV-016.10 — Governance

Material changes SHALL follow applicable EPL governance and versioning requirements.

## 20. Evaluation Information Boundaries

### 20.1 Evaluated Inputs

EVALUATED_INPUT material MAY include:

- Task descriptions.
- Authorized source code.
- Relevant configuration.
- Controlled fixtures.
- Applicable public criteria.
- Supporting technical references.

### 20.2 Evaluator-Only Information

EVALUATOR_ONLY material MAY include:

- Hidden expected outcomes.
- Exact intended vulnerability locations.
- Scoring keys.
- Protected assertions.
- Reference solutions.
- Evaluator notes.

### 20.3 Public Criteria

PUBLIC_CRITERIA MAY include:

- Required deliverables.
- General assessment dimensions.
- Applicable contracts.
- General evidence expectations.
- Published evaluation policies.

### 20.4 Access Control

Evaluator-only information SHALL be excluded from the evaluated execution context when exposure would compromise the intended assessment.

### 20.5 Directory Separation

Directory separation MAY support information organization.

Directory separation alone SHALL NOT be considered an enforced confidentiality boundary.

### 20.6 Contamination Consequences

Known material answer contamination SHALL be documented and considered when determining evaluation validity.

## 21. Evaluation Scenario Representation

### 21.1 Source Specification

Each skill SHALL provide its required evaluation specification according to EPL-SPEC-0003.

The default location for a required source specification is:

`evaluations/scenarios.yaml`

Reduced-profile drafts and experimental packages MAY defer this artifact under
EPL-SPEC-0003 section 4.1. Deferral SHALL NOT establish evaluation coverage or
waive any evidence required for a qualification claim.

### 21.2 Scenario Metadata

Scenario metadata SHOULD identify:

- Scenario ID and version.
- Objective.
- Evaluated mode.
- Difficulty.
- Fixture references.
- Input references.
- Expected outcome references.
- Evaluation criteria.
- Required evidence.
- Relevant competency dimensions.
- Critical assertions.

### 21.3 Evaluator Separation

Scenario manifests containing evaluator-only references SHALL NOT automatically be supplied in full to the evaluated skill.

### 21.4 Evaluated View

Evaluation procedures SHALL establish which scenario information is visible during the evaluated invocation.

### 21.5 Deferred Machine Schema

The exact machine-readable scenario schema SHALL be established during implementation of the initial reference skills.

It SHALL remain consistent with this specification.

### 21.6 No Execution DSL

The scenario representation SHALL NOT require a custom EPL workflow language or execution runtime.

## 22. Evaluation Result Semantics

### 22.1 Scenario Outcomes

EPL establishes the following conceptual scenario assessment outcomes:

| Outcome | Meaning |
|---|---|
| PASS | Applicable scenario acceptance criteria were satisfied. |
| FAIL | Valid evaluation evidence establishes unsatisfied acceptance criteria. |
| INCONCLUSIVE | Available evidence cannot establish pass or fail. |
| INVALID | The evaluation cannot support an assessment because of material evaluation defects. |
| NOT_EXECUTED | The scenario was not executed. |

### 22.2 Outcome Independence

Scenario outcomes SHALL remain distinct from:

- Invocation completion.
- Competency qualification.
- Invariant verification.
- Skill lifecycle status.

### 22.3 Invalid Evaluation

INVALID SHALL NOT be counted as successful or failed skill performance.

### 22.4 Inconclusive Evaluation

INCONCLUSIVE SHALL NOT be treated as PASS.

### 22.5 Not Executed

NOT_EXECUTED SHALL NOT constitute evaluation coverage.

### 22.6 Critical Assertions

A scenario MAY fail mandatory assertions even when other assessment dimensions perform well.

### 22.7 Qualification Use

Qualification SHALL use scenario evidence according to EPL-SPEC-0010 rather than relying solely on scenario outcome counts.

## 23. Evaluation Procedure

The following conceptual procedure SHALL guide evaluation activities.

### Step 1 — Establish Evaluation Objective

Identify the skill, version, execution mode, competency target, and scope.

### Step 2 — Establish Applicable Requirements

Identify relevant skill contracts, methodology requirements, competency dimensions, and qualification gates.

### Step 3 — Select Scenarios

Select scenarios providing appropriate coverage, difficulty, and boundary conditions.

### Step 4 — Validate Fixtures

Establish fixture integrity, prerequisites, and expected outcome validity.

### Step 5 — Establish Information Boundaries

Separate evaluated inputs from evaluator-only material.

### Step 6 — Prepare Execution Environment

Establish appropriate authorization, isolation, tools, and execution conditions.

### Step 7 — Execute Evaluation

Perform the controlled evaluation according to its declared procedure.

### Step 8 — Collect Evidence

Preserve relevant observations, artifacts, and tool results.

### Step 9 — Assess Outcomes

Evaluate actual results against independently established expectations.

### Step 10 — Assess Correctness and Validity

Determine whether the evaluation was executed correctly and meaningfully measured the intended capability.

### Step 11 — Evaluate Reliability

Assess relevant repeated executions and variations.

### Step 12 — Report Results

Produce a traceable evaluation report.

### Step 13 — Support Qualification

Provide the evaluation evidence to the applicable qualification authority.

This procedure defines methodological obligations.

It SHALL NOT require a custom execution orchestrator.

## 24. Initial Evaluation Priorities

### 24.1 Secure Coding

Initial evaluation coverage SHOULD address:

- Secure implementation.
- Unsafe alternative rejection.
- Contract preservation.
- Input validation.
- Authorization boundaries.
- Error handling.
- Missing context.
- Verification integrity.

### 24.2 Defensive Programming

Initial evaluation coverage SHOULD address:

- Preconditions.
- Invariant preservation.
- Failure handling.
- Resource lifecycle.
- Invalid states.
- Relevant concurrency conditions.
- Partial execution.
- Regression prevention.

### 24.3 Static Analysis

Initial evaluation coverage SHOULD address:

- Analyzer discovery.
- Authorized tool execution.
- Finding interpretation.
- False-positive assessment.
- Coverage limitations.
- Missing tooling.
- Evidence integrity.
- Scope preservation.

### 24.4 Initial Scope

These priorities SHALL NOT imply that the corresponding evaluation suites already exist.

Actual evaluation scenarios SHALL be established during the implementation of their respective skills.

## 25. Evaluation and Qualification Relationship

Evaluation SHALL produce evidence.

Qualification SHALL assess whether that evidence satisfies the applicable competency qualification criteria.

An evaluation report MAY support a qualification recommendation.

It SHALL NOT independently award a demonstrated competency level.

A skill MAY pass all executed scenarios while lacking sufficient coverage for the intended qualification.

A skill MAY fail an individual valid scenario without necessarily establishing universal incompetence.

An established mandatory invariant violation SHALL be handled according to the applicable qualification gates.

These distinctions SHALL remain explicit.

## 26. Traceability

| Component | Primary Traceability |
|---|---|
| EV-001 | SC-018; MM-016; QL-001 |
| EV-002 | SC-018; QL-004, QL-005 |
| EV-003 | MM-004; QL-004 |
| EV-004 | DP-004; INV-016; QL-010 |
| EV-005 | INV-013, INV-016; QL-010 |
| EV-006 | SC-014, SC-018; PM-008 |
| EV-007 | PM-003, PM-013; INV-011 |
| EV-008 | CM-008; QL-006, QL-007 |
| EV-009 | CM-014; QL-010 |
| EV-010 | CM-007; QL-008 |
| EV-011 | MM-009; QL-004, QL-007 |
| EV-012 | INV-038; QL-012 |
| EV-013 | INV-016, INV-026; QL-010 |
| EV-014 | DP-004, DP-014; QL-009 |
| EV-015 | SC-013, SC-018; QL-010, QL-015 |
| EV-016 | INV-038, INV-040; QL-016 |

## 27. Conformance

A conforming EPL evaluation SHALL:

- Use applicable common evaluation contracts.
- Identify its evaluated responsibility and scope.
- Define structured scenarios.
- Use appropriate and validated fixtures.
- Establish expected outcomes independently.
- Preserve evaluator-only information boundaries.
- Execute within authorized conditions.
- Apply appropriate evaluation isolation.
- Use explicit assessment criteria.
- Preserve non-compensatory critical requirements.
- Distinguish deterministic and judgment-based assessment.
- Evaluate relevant repeatability.
- Include appropriate adversarial coverage.
- Preserve required regression coverage.
- Collect traceable evidence.
- Classify material evaluation failures.
- Distinguish evaluation correctness and validity.
- Produce an appropriate evaluation report.
- Preserve version and historical traceability.

Evaluation conformance SHALL remain distinct from demonstrated competency qualification.

## 28. Deferred Implementation

This specification does not require immediate implementation of:

- An automated evaluation runner.
- A centralized evaluation service.
- An evaluation agent.
- A custom workflow runtime.
- A universal scoring formula.
- A universal repetition count.
- A statistical reliability engine.
- A machine-readable result database.

Supporting tools MAY be introduced when implementation evidence demonstrates their value.

## 29. Evolution

This specification MAY evolve through documented, evidence-driven reassessment.

Material revisions SHALL identify:

- Affected evaluation contracts.
- Affected scenarios.
- Affected fixtures.
- Expected outcome changes.
- Scoring changes.
- Evaluation validity consequences.
- Affected skill qualifications.
- Required reassessment.

Previously accepted normative requirements SHALL NOT be silently superseded.

Evaluation methodologies SHALL remain grounded in reproducible engineering evidence rather than superficial scoring objectives.
