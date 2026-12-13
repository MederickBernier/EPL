# EPL Development Roadmap

## Current Status

| Property | Value |
|---|---|
| Project | Engineering Practice Library |
| Version | 0.1.0-draft |
| Current Work | 0.2 milestone - Project and Specification Reconciliation |
| Foundation Checkpoint | 000.13 - Acceptance remains incomplete |
| Development Methodology | Iterative Cascade |
| Foundation Status | In progress |
| Active Draft Skills | 99 |
| Consolidated Historical Names | 3 |
| Behaviorally Evaluated Skills | 0 |
| Exploratory Pilot | secure-coding: partial; no completed qualification |
| Qualified Skills | 0 |
| Stable Release | Not published |

## Active Path to 1.0

The [1.0 Release Plan](specification/release-1.0-plan.md) defines active work,
reconciliation items, and release gates. Target a qualified subset, with the
remaining catalog explicitly experimental. Initial candidates are secure-coding,
defensive-programming, static-analysis, static-analysis-remediation, and
authentication-review.

Packaging applicability is reconciled by [ADR-0014](decisions/ADR-0014-maturity-based-source-packaging.md): reduced draft/experimental sources and full candidate/stable sources. Metadata proportionality, usable evaluation records, boundary review, and foundation acceptance remain open.

The initial boundary review is recorded in the release plan: five responsibility
distinctions are retained and three AI-authorship variants are consolidated into
their general counterparts. The inventory is 99 active drafts plus three historical
names. Host-selection validation remains pending; milestone 0.2 is not complete.

- [ ] 0.2 - Reconcile requirements, project status, and skill boundaries.
- [ ] 0.3 - Pilot language-agnostic cores and conditional references.
- [ ] 0.4 - Establish and exercise meaningful evaluation cases.
- [ ] 0.5 - Refine stable candidates and necessary technical guidance.
- [ ] 0.6 - Validate host behavior and representative real usage.
- [ ] 0.9 - Prepare qualified, verified release candidate packages.
- [ ] 1.0 - Review and publish the authorized stable release.

Milestones are planning labels; library and skill versions remain unchanged.
Historical phase sections below retain the original foundation sequence; they
do not imply existing drafts are absent or formally qualified. Foundation
acceptance remains incomplete.

## Development Philosophy

EPL follows an incremental development model.

The foundation establishes the necessary engineering contracts, but implementation evidence may reveal weaknesses requiring specification revisions.

The project prioritizes:

- Reliable capabilities over catalog size.
- Demonstrated competency over claimed expertise.
- Standalone execution over orchestration.
- Correctness and security over superficial completion.
- Practical usefulness over unnecessary complexity.

## Phase 000 — Foundation

**Status:** In progress

### Repository and Architecture

- [x] 000.0 — Repository initialization
- [x] 000.1 — Project charter
- [x] 000.2 — Design principles and non-goals
- [x] 000.3 — Skill contract specification
- [x] 000.4 — Global invariants
- [x] 000.5 — Classification and permission model

### Skill Specification

- [x] 000.6 — Metadata specification
- [x] 000.7 — Reference pack specification

### Professional Competency

- [x] 000.8 — Professional competency model
- [x] 000.9 — Professional methodology requirements
- [x] 000.10 — Competency qualification criteria

### Evaluation and Distribution

- [x] 000.11 — Evaluation methodology
- [x] 000.12 — Versioning and distribution policy
- [ ] 000.13 — Foundation acceptance review

### Foundation Completion Criteria

Phase 000 shall be considered complete when:

- All foundational specifications are established.
- All associated architectural decisions are documented.
- Specification identifiers are consistent.
- Applicable global invariants are preserved.
- Cross-specification contradictions are resolved or explicitly recorded.
- Deferred implementation responsibilities are identified.
- Initial reference implementation requirements are established.
- Foundation acceptance criteria are satisfied.

Completion of Phase 000 does not imply that individual skills have been implemented or qualified.

## Phase 001 — Secure Coding

**Status:** Planned

### Objective

Establish the first independently invocable EPL reference skill for secure software implementation and review.

### Initial Scope

- Secure coding methodology.
- Java and C# reference support.
- Relevant security principles.
- Implementation and review modes.
- Skill metadata.
- Evaluation scenarios.
- Qualification evidence.

### Target Competency

L2 — Proficient.

## Phase 002 — Defensive Programming

**Status:** Planned

### Objective

Establish the second EPL reference skill for correctness, invariant preservation, and failure handling.

### Initial Scope

- Preconditions and postconditions.
- Invariant enforcement.
- Invalid state prevention.
- Exception handling.
- Resource ownership.
- Failure recovery.
- Relevant concurrency conditions.
- Regression prevention.

### Target Competency

L2 — Proficient.

## Phase 003 — Static Analysis

**Status:** Planned

### Objective

Establish the third EPL reference skill for tool-based source analysis and evidence-supported findings.

### Initial Scope

- Analyzer discovery.
- Tool capability assessment.
- Authorized analyzer execution.
- Finding interpretation.
- False-positive investigation.
- Verification coverage.
- Evidence integrity.
- Structured reporting.

### Initial Tooling Priorities

- SonarQube.
- Roslyn analyzers.
- SpotBugs.

Additional tools may be introduced when justified.

### Target Competency

L2 — Proficient.

## Phase 004 — Reference Implementation Reconciliation

**Status:** Planned

### Objective

Evaluate the foundational EPL specifications against the first three reference implementations.

### Activities

- Validate skill contracts.
- Evaluate methodology applicability.
- Assess metadata complexity.
- Verify reference packaging.
- Evaluate permission boundaries.
- Examine competency qualification evidence.
- Identify contradictions and unnecessary complexity.
- Correct accepted specification deficiencies.

### Completion Criteria

The foundation shall be sufficiently validated against practical implementations to support controlled expansion.

## Phase 005 — Secure Code Review

**Status:** Planned

Establish a dedicated skill for evidence-based security review of existing source code.

## Phase 006 — Finding Triage

**Status:** Planned

Establish a skill for validating, classifying, and prioritizing analyzer and security findings.

## Phase 007 — Static Analysis Remediation

**Status:** Planned

Establish a skill for authorized remediation of verified analyzer findings while preserving contracts and preventing regressions.

## Phase 008 — First Usable Library Release

**Status:** Planned

### Objective

Publish the first usable EPL library release containing independently distributable and appropriately evaluated skills.

### Release Requirements

- Stable applicable specifications.
- Qualified stable skill scope.
- Verified distribution packages.
- Documented host compatibility.
- Versioned references.
- Applicable evaluation evidence.
- Known limitations disclosed.
- Release documentation.

The release is not dependent on implementation of the entire candidate skill catalog.

## Roadmap Governance

The roadmap is provisional.

It may evolve through documented, evidence-driven reassessment.

Material scope changes shall be recorded through the applicable architectural decision process.

Roadmap completion does not independently establish specification conformance or professional competency.

## Long-Term Direction

EPL may progressively expand into:

- Core software engineering.
- Architecture and domain design.
- Testing and verification.
- Software security and code assurance.
- Product security and compliance.
- Critical reasoning and investigation.
- Data engineering.
- Integration and distributed systems.
- Infrastructure and operations.
- Engineering governance.
- Documentation and repository practices.
- AI-assisted engineering assurance.

The candidate catalog provides a development direction rather than a mandatory implementation commitment.

## Candidate Experiment - Compact Instructions and Progressive Loading

**Status:** Proposed; no skill packaging change approved or implemented.

Evaluate reducing skill context cost while preserving understandable instructions,
independent invocation, authorization boundaries, and evidence integrity.

- Try compact structured Markdown before introducing a custom instruction language.
- Remove redundant wording while keeping conditions, control flow, deliverables,
  and completion rules explicit. Measure tokens rather than assuming fewer
  characters or abbreviated notation is cheaper.
- Consider a small SKILL.md entry point with task-specific or language-specific
  reference files, loaded only when the selected task needs them.
- Keep objective, scope, mode selection, essential constraints, and reference
  loading instructions in the entry point. Conditional references must not hide
  rules needed to select or execute the task safely.
- Split into separately invocable skills only when responsibilities are independently
  useful; use internal references for variants of the same responsibility.
- Preserve the current single-file drafts as the baseline until an experiment
  justifies a packaging change. Do not bulk-restructure the catalog yet.

Pilot one representative skill and compare the existing and candidate versions
on equivalent normal, ambiguous, failure, and authorization-sensitive tasks.
Assess task quality, missed instructions, unsupported claims, clarification
behavior, actual reference loading, and total context tokens. Record the host
and version because discovery and loading behavior can vary by environment.

If shared instructions later require centralized maintenance, evaluate assembling
them into standalone distribution packages rather than requiring implicit
cross-skill dependencies.

Preparation inventory: [Language-Agnostic Skills and Conditional References](specification/language-agnostic-refactoring-plan.md).
This proposal classifies all 99 active skills and defines pilot sequencing, reference
selection, support boundaries, and validation before any skill restructuring.
