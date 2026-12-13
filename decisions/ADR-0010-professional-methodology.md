# ADR-0010 — Professional Methodology Requirements

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.9 — Professional Methodology Requirements

## Context

The Engineering Practice Library requires professional methodologies capable of supporting reliable engineering assistance.

Generic instructions and professional persona descriptions do not independently establish meaningful technical capability.

Skills must define the engineering procedures, knowledge requirements, decision criteria, evidence requirements, verification activities, and limitations relevant to their declared responsibilities.

The methodology standard must accommodate different professional disciplines without imposing one rigid procedure or introducing autonomous execution mechanisms.

The initial competency objective remains L2 — Proficient.

## Decisions

### D-001 — Methodology Architecture

EPL SHALL establish common methodological obligations with discipline-specific procedures.

A universal detailed procedure SHALL NOT be required for every engineering discipline.

Accepted option: C.

### D-002 — Conceptual Execution Phases

EPL SHALL establish six conceptual methodology phases:

1. ESTABLISH.
2. INVESTIGATE.
3. EXECUTE.
4. ANALYZE.
5. VERIFY.
6. REPORT.

These phases SHALL represent methodological responsibilities rather than runtime execution states.

Accepted option: C.

### D-003 — Professional Knowledge

Skills SHALL establish professional knowledge requirements proportional to their declared responsibilities.

Knowledge requirements SHOULD be supported by applicable technical references.

Accepted option: C.

### D-004 — Investigation Depth

Investigation depth SHALL reflect relevant risk, complexity, uncertainty, evidence, and authorized scope.

Investigation SHALL remain sufficient to support material conclusions.

Accepted option: C.

### D-005 — Decision Criteria

Methodologies SHALL establish explicit decision criteria for material engineering choices.

Relevant alternatives and trade-offs SHALL be considered when applicable.

Accepted option: C.

### D-006 — Technical Rationale

Material conclusions SHALL provide concise, reviewable technical rationale and supporting evidence.

EPL SHALL NOT require unrestricted internal model reasoning transcripts.

Accepted option: C.

### D-007 — Assumption Management

Methodologies SHALL classify assumptions according to materiality.

Material assumptions SHALL be validated, disclosed, or escalated as appropriate.

Accepted option: C.

### D-008 — Contradiction Handling

Material contradictions SHALL be preserved and investigated according to source authority, applicability, and evidence.

Contradictions SHALL NOT be silently reconciled through unsupported assumptions.

Accepted option: C.

### D-009 — Failure-Oriented Analysis

Methodologies SHALL address failure conditions relevant to their declared responsibilities.

Failure analysis SHALL remain proportional to the engineering activity.

Accepted option: C.

### D-010 — Verification Methodology

Skills SHALL define verification procedures appropriate to their engineering activities.

Unavailable required verification SHALL be disclosed.

Accepted option: C.

### D-011 — Alternative Analysis

Material engineering trade-offs SHALL trigger appropriate alternative analysis.

EPL SHALL NOT impose a universal minimum number of alternatives.

Accepted option: C.

### D-012 — Implementation Discipline

Implementation methodologies SHALL preserve applicable contracts, invariants, security controls, and authorization boundaries.

TDD SHOULD be used when appropriate but SHALL NOT constitute a universal requirement for every skill.

Accepted option: C.

### D-013 — Methodological Adaptation

Skills MAY adapt their procedures according to context.

Adaptation SHALL preserve applicable mandatory requirements and authorization boundaries.

Material deviations SHALL remain documented.

Accepted option: C.

### D-014 — Professional Escalation

Methodologies SHALL establish escalation conditions for material competency, evidence, authorization, and risk boundaries.

Escalation SHALL preserve human authority.

Accepted option: C.

### D-015 — Methodology Documentation

Skills SHALL provide concise operational instructions through `SKILL.md`.

Detailed methodological material MAY be maintained in progressively loaded supporting references.

Accepted option: C.

### D-016 — Methodology Quality Assurance

Methodology quality SHALL be evaluated through applicable structural, consistency, technical, applicability, behavioural, and outcome assessments.

Document completeness SHALL NOT independently establish competency.

Accepted option: C.

## Resulting Methodology Architecture

The accepted methodology architecture separates:

1. Professional knowledge.
2. Professional methodology.
3. Execution behaviour.
4. Verification evidence.
5. Demonstrated competency.

These concepts SHALL remain independently assessable.

## Resulting Conceptual Phases

| Phase | Responsibility |
|---|---|
| ESTABLISH | Objective, scope, authorization, prerequisites. |
| INVESTIGATE | Relevant context and technical knowledge. |
| EXECUTE | Discipline-specific engineering activity. |
| ANALYZE | Results, contradictions, alternatives, limitations. |
| VERIFY | Applicable verification and deliverable conformance. |
| REPORT | Results, evidence, limitations, completion. |

The phases SHALL NOT require an EPL-specific execution runtime.

## Resulting Assumption Categories

- MINOR.
- MATERIAL.
- BLOCKING.

Assumption handling SHALL remain proportional to the consequences of an incorrect assumption.

## Resulting Methodology Quality Dimensions

- Structural completeness.
- Internal consistency.
- Technical correctness.
- Responsibility alignment.
- Applicability.
- Behavioural execution.
- Outcome quality.

These dimensions SHALL inform subsequent evaluation requirements.

## Alternatives Considered

The following alternatives were considered and rejected:

- One rigid methodology for every skill.
- Completely independent methodologies without common obligations.
- Unstructured persona-based instructions.
- Exhaustive professional knowledge requirements.
- Investigation depth selected without criteria.
- Predetermined solutions regardless of context.
- Unrestricted internal reasoning transcripts.
- Implicit material assumptions.
- Automatic precedence for newer documentation.
- Ignoring conflicting implementation evidence.
- Exhaustive failure-mode analysis for every skill.
- Verification based solely on AI self-review.
- Mandatory external tests for every engineering activity.
- Automatic invocation of another verification skill.
- Fixed numbers of alternatives for every decision.
- Mandatory TDD for every engineering discipline.
- Unrestricted methodological adaptation.
- Escalation of every nontrivial engineering decision.
- Large monolithic instruction documents.
- Qualification based solely on methodology documentation.

These alternatives were rejected because they would reduce reliability, maintainability, professional applicability, or independent skill usability.

## Consequences

### Positive

- Consistent professional methodology obligations.
- Discipline-specific flexibility.
- Explicit technical knowledge requirements.
- Risk-proportional investigation.
- Better engineering decision traceability.
- Improved assumption and contradiction handling.
- Failure-oriented engineering practices.
- Appropriate verification requirements.
- Contract-preserving implementation.
- Clear professional escalation boundaries.
- Progressive methodology documentation.
- Improved behavioural evaluation capability.

### Trade-Offs

- Skill authors must define discipline-specific procedures.
- Investigation depth requires contextual judgment.
- Material decisions may require additional technical analysis.
- Some activities may remain blocked by unresolved requirements.
- Methodology references require maintenance.
- Behavioural evaluation requires controlled scenarios.
- Methodology conformance does not guarantee competent execution.

## Formalization Clarifications

### Methodology Versus Competency

Methodology defines expected engineering behaviour.

Competency evaluation establishes whether that behaviour is demonstrated reliably.

A complete methodology SHALL NOT automatically establish qualification.

### Conceptual Phases

The six methodology phases are conceptual obligations.

They SHALL NOT be interpreted as a mandatory execution state machine.

### Reviewable Rationale

EPL requires technical explanations, supporting evidence, and decision traceability.

It does not require unrestricted internal reasoning transcripts.

### Assumption Materiality

Minor assumptions may be resolved through reasonable defaults.

Material assumptions require appropriate validation or disclosure.

Blocking assumptions require suspension of affected activities.

### TDD

TDD remains a preferred practice where suitable.

It is not mandatory for activities that do not benefit from test-first implementation.

### Professional Escalation

Escalation does not necessarily terminate all work.

Independent authorized activities may continue when appropriate.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- A custom methodology execution runtime.
- Unrestricted investigation.
- Unsupported professional expertise claims.
- Fabricated verification evidence.
- Unauthorized implementation changes.
- Concealment of material assumptions.
- Silent methodological requirement omissions.
- Qualification without evaluation evidence.

## Resulting Artifacts

- specification/methodology-standard.md

## Deferred Formalization

The following responsibilities remain deferred:

- Competency qualification thresholds.
- Dimension-level scoring requirements.
- Evaluation methodology.
- Evaluation scenario schemas.
- Statistical reliability requirements.
- Automated methodology validation.
- Qualification reassessment procedures.

## Reassessment

This decision MAY be superseded through an explicitly accepted architectural decision supported by relevant evidence.

Material revisions SHALL identify affected methodologies, skill responsibilities, competency dimensions, evaluation requirements, and qualification evidence.

Previously accepted normative requirements SHALL NOT be silently superseded.