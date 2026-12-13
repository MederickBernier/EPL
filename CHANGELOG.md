# Changelog

All notable changes to the Engineering Practice Library (EPL) will be documented in this file.

## [Unreleased]

### Release Preparation

- Diagnosed the non-shell tool backend prerequisite with a no-op check; command-prohibited cases remain blocked without changing permissions or global environment settings.
- Recorded pilot-002 with four additional bounded technical outcomes (mixed language, unknown language, unavailable reference, and legacy runtime). Independent loading evidence remains unavailable; no full scenario pass or qualification is claimed.

- Executed four fresh-context secure-coding exploratory attempts and retained task snapshots, returned responses, provenance, and assessment in pilot-001.
- Observed two useful technical outcomes and two pre-task tool blockages; independent loading traces remain unavailable, so no full scenario pass or qualification is claimed. Six cases and the baseline comparison remain unexecuted.

- Partially validated secure-coding pilot fixtures with Java/C# compilation, SQLite value-binding checks, official source review, and .NET Framework 4.8 API-reference inspection; retained reproduction probe and raw evidence.
- Clarified the mixed-language task's API-specific requirements and advanced its scenario and suite to 0.1.1. Skill runs remain NOT_EXECUTED; host loading, YAML parser validation, and provider integration remain unverified.

- Added ten authored secure-coding pilot scenarios covering language/reference selection, safe and unsafe query construction, ambiguity, unavailable resources, legacy runtime constraints, and authorization/evidence boundaries.
- Separated task inputs from evaluator-only expectations and added an isolation and baseline-comparison procedure. All scenarios remain NOT_EXECUTED; fixture validity and qualification are not established.

- Implemented the secure-coding 0.2.0-draft conditional-reference package with language-agnostic core instructions and selected Java/C# guidance.
- Added version-aware official source links, explicit unsupported-language behavior, and planned selection cases; host loading, behavioral equivalence, and token savings remain unverified.

- Consolidated ai-generated-code-review into code-review, ai-security-review into secure-code-review, and ai-change-impact-review into impact-analysis.
- Preserved useful authorship-independent checks and advanced the three survivors to 0.2.0-draft; no qualification is claimed.
- Removed duplicate active entry points, retained retired names and replacement guidance in the catalog, and updated the active inventory to 99 skills. External installations are not modified.

- Reviewed the planned skill-boundary comparisons and the additional AI change-impact overlap.
- Recorded selection guidance, five retained distinctions, and three pending consolidation recommendations; no skill files, names, counts, or qualifications changed.

- Reconciled source-artifact requirements through ADR-0014 and document version 0.2.0 of the skill contract, metadata, evaluation, and distribution specifications.
- Allowed explicit reduced-profile draft/experimental packages while retaining full metadata and evaluation specifications for candidate/stable source packages.
- Preserved qualification evidence, operational constraints, and schema version 0.1.0; no skill contents or qualifications changed.

- Recorded 102 experimental skill drafts and zero qualifications.
- Corrected README status, foundational specification count, and prototype packaging description.
- Added the active 1.0 preparation path, five initial stable candidates, and reviewable release gates.
- Recorded unresolved packaging, qualification, and cross-specification reconciliation work; foundation acceptance and skill qualification remain incomplete.

### Added

#### Repository Foundation — Checkpoint 000.0

- Initial EPL repository foundation.
- Repository configuration and editor conventions.
- Initial project documentation.
- Development roadmap.
- Apache 2.0 licensing.
- ADR-0001 documenting repository foundation decisions.

#### Project Charter — Checkpoint 000.1

- Project charter (EPL-SPEC-0001).
- Project identity, mission, objectives, and boundaries.
- Initial professional competency objectives.
- Human authority and skill independence policies.
- Evidence-driven project evolution policy.
- ADR-0002 documenting eight accepted decisions.

#### Design Principles — Checkpoint 000.2

- Design principles and non-goals specification (EPL-SPEC-0002).
- Twenty-four design principles.
- Conceptual methodology requirement categories.
- Evidence classifications.
- Skill completion states.
- Project non-goal interpretation.
- ADR-0003 documenting twelve accepted decisions.

#### Common Skill Contract — Checkpoint 000.3

- Common skill contract specification (EPL-SPEC-0003).
- Eighteen common skill contract components.
- Minimum skill source package requirements.
- Stable skill identity and execution mode requirements.
- Input and precondition contracts.
- Evidence and output contracts.
- Verification and completion semantics.
- Supporting utility and contract extension requirements.
- ADR-0004 documenting sixteen accepted decisions.

#### Global Invariants — Checkpoint 000.4

- Global invariant specification (EPL-SPEC-0004).
- Forty global invariants across eight integrity domains.
- Invariant applicability requirements.
- Five invariant verification states.
- Violation handling and evidence preservation.
- Prohibition of invocation-level invariant waivers.
- Mandatory invariant qualification gates.
- Specialized invariant preservation requirements.
- ADR-0005 documenting twelve accepted decisions.

#### Classification and Permission Model — Checkpoint 000.5

- Classification and permission model (EPL-SPEC-0005).
- Six functional skill classifications.
- Sixteen operational capability categories.
- Four authorization requirement categories.
- Five authorization decision states.
- Seven environment classifications.
- Task-scoped authorization.
- Filesystem, command, network, and repository operation boundaries.
- Dependency installation authorization requirements.
- Credential and sensitive information protections.
- Destructive and high-impact operation requirements.
- Host enforcement and portability boundaries.
- ADR-0006 documenting sixteen accepted decisions.

#### Skill Metadata — Checkpoint 000.6

- Skill metadata specification (EPL-SPEC-0006).
- Declarative YAML metadata requirements.
- Required metadata groups and field constraints.
- Independent metadata schema versioning.
- Six skill lifecycle states.
- Execution mode and capability declarations.
- Structured competency and evaluation references.
- Intended versus verified compatibility.
- Fourteen metadata-specific requirements.
- Structural, semantic, and cross-artifact validation.
- Controlled extension namespaces.
- ADR-0007 documenting sixteen accepted decisions.

#### Reference Packs — Checkpoint 000.7

- Reference pack specification (EPL-SPEC-0007).
- Sixteen reference management components.
- Central reference maintenance and independent distribution.
- Stable reference identifiers.
- Multidimensional reference classification.
- Technical knowledge and source provenance requirements.
- Third-party licensing and attribution requirements.
- Independent reference versioning.
- Explicit, acyclic reference dependencies.
- Progressive reference loading.
- External reference availability requirements.
- Volatility-dependent freshness requirements.
- Reference trust and authorization boundaries.
- Independent reference packaging.
- Layered reference verification.
- Change impact and qualification reassessment.
- ADR-0008 documenting sixteen accepted decisions.

#### Professional Competency Model — Checkpoint 000.8

- Professional competency model (EPL-SPEC-0008).
- Five demonstrated competency levels: L1 through L5.
- Explicit unqualified competency representation.
- L2 proficiency established as the initial stable target.
- Six common competency dimensions.
- Discipline-specific competency extensions.
- Multidimensional competency profiles.
- Explicit qualification scope boundaries.
- Evidence-based competency progression.
- Non-compensatory critical competency requirements.
- Uneven competency reporting and limitation disclosure.
- Competency reassessment and portability requirements.
- Public competency claim restrictions.
- Versioned competency model evolution.
- ADR-0009 documenting sixteen accepted decisions.

#### Professional Methodology — Checkpoint 000.9

- Professional methodology standard (EPL-SPEC-0009).
- Sixteen methodology components.
- Six conceptual methodology phases.
- Professional knowledge requirements.
- Risk-proportional investigation.
- Explicit technical decision criteria.
- Reviewable rationale and supporting evidence.
- Minor, material, and blocking assumption classifications.
- Contradiction preservation and investigation.
- Proportional failure-oriented analysis.
- Activity-specific verification requirements.
- Material alternative and trade-off analysis.
- Contract-preserving implementation discipline.
- Bounded methodological adaptation.
- Professional escalation requirements.
- Progressive methodology documentation.
- Structural, technical, behavioural, and outcome evaluation.
- Sixteen methodology-specific requirements.
- ADR-0010 documenting sixteen accepted decisions.

#### Competency Qualification — Checkpoint 000.10

- Competency qualification standard (EPL-SPEC-0010).
- Seven mandatory qualification gates.
- Six qualification assessment states.
- Explicit qualification scope requirements.
- Mode-specific competency qualification.
- Five scenario difficulty classifications.
- Responsibility-derived evaluation coverage.
- Non-compensatory critical competency requirements.
- Mandatory invariant qualification gates.
- Risk-based evaluation repetition.
- Consequence-sensitive error classification.
- Traceable qualification evidence.
- Designated qualification authority.
- Qualification reassessment requirements.
- Scoped qualification suspension.
- Evidence-based qualification reinstatement.
- Transparent qualification reporting.
- Versioned qualification criteria.
- ADR-0011 documenting sixteen accepted decisions.

#### Evaluation Methodology — Checkpoint 000.11

- Evaluation methodology standard (EPL-SPEC-0011).
- Sixteen evaluation methodology components.
- Structured evaluation scenarios.
- Controlled and versioned evaluation fixtures.
- Independent expected outcomes.
- Evaluation contamination and information boundaries.
- Manual and tool-assisted evaluation execution.
- Consequence-appropriate evaluation isolation.
- Multidimensional evaluation scoring.
- Deterministic and judgment-based assessment.
- Risk-based repeatability requirements.
- Proportional adversarial evaluation.
- Impact-based regression evaluation.
- Traceable evaluation evidence.
- Seven evaluation failure categories.
- Five scenario assessment outcomes.
- Structured evaluation reporting.
- Distinction between evaluation correctness and validity.
- Versioned evaluation suite evolution.
- ADR-0012 documenting sixteen accepted decisions.

#### Versioning and Distribution — Checkpoint 000.12

- Versioning and distribution policy (EPL-SPEC-0012).
- Sixteen normative versioning and distribution components.
- Independent semantic versioning for EPL artifacts.
- Contract-based compatibility requirements.
- Independent skill and specification versioning.
- Development, preview, and stable release classes.
- Canonical SKILL.md-based operational package.
- Optional evidence-driven host adapters.
- Source and distribution package separation.
- Reference dependency packaging requirements.
- Release manifests and content integrity requirements.
- Qualification-aware publication requirements.
- Mixed-maturity execution mode distribution.
- Native host installation and update requirements.
- Controlled deprecation and retirement.
- Layered release validation.
- Versioned distribution policy evolution.
- ADR-0013 documenting sixteen accepted decisions.

### Documentation

- Reconciled README foundational specification references.
- Reconciled foundation checkpoint statuses in ROADMAP.md.
- Consolidated changelog entries through checkpoint 000.11.
- Preserved traceability to EPL-SPEC-0001 through EPL-SPEC-0011.
- Preserved traceability to ADR-0001 through ADR-0013.
- Corrected ADR-0001 filename to conform to the
  four-digit identifier convention.
- Reconciled the active foundation checkpoint in ROADMAP.md.
- Updated architectural decision traceability through ADR-0013.

### Status

- Foundation development in progress.
- Eleven foundational specifications established.
- Twelve architectural decision records established.
- Checkpoints 000.0 through 000.11 completed, pending final foundation reconciliation.
- Checkpoints 000.12 and 000.13 remain pending.
- No EPL skills implemented.
- No competency qualifications established.
- No stable release published.
