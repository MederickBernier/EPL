# EPL 1.0 Release Plan

Version: 0.1.0-draft.
Status: Working plan; specification reconciliation remains incomplete.

## Release Scope

Target a stable, qualified subset with the remaining catalog clearly experimental.
The repository contains 102 initial skill drafts, not 102 demonstrated capabilities.
No behavioral qualification or host compatibility has been established by the
structural checks performed so far.

Initial stable candidates, in development order:

1. secure-coding
2. defensive-programming
3. static-analysis
4. static-analysis-remediation
5. authentication-review

Candidate status is not readiness. If a candidate cannot meet release criteria,
narrow its scope or explicitly revise release membership; do not silently waive
failed criteria. Library and individual skill versions remain distinct.

## Draft Versus Stable

| Property | Experimental draft | Stable candidate and release |
|---|---|---|
| Package | Reduced profile under skill contract section 4.1 | Full metadata, evaluation specification, and required operational resources |
| Method | Bounded procedure, constraints, outputs, completion | Refined through evaluation and actual use |
| References | Introduced only when useful | All required operational resources included and verified |
| Technology | Applicability and limitations stated | Generic applicability, available guidance, and evaluated scope separated |
| Evidence | Embedded case ideas are planning only | Scenarios, independent expected outcomes, actual run artifacts, and reviewed dispositions |
| Competency | Target only | Evidence-backed L2 qualification in an explicit evaluated scope |
| Host support | Not established | Actual discovery, invocation, loading, and permission checks |

The single-file profile is established by
[ADR-0014](../decisions/ADR-0014-maturity-based-source-packaging.md). It does not
establish conformance to all foundation specifications or qualify existing drafts.
Authorization, confidentiality, evidence integrity, independence, and honest
qualification claims remain essential throughout development.

## Reconciliation Backlog

| Area | Mismatch or open question | Required action |
|---|---|---|
| Project status | Historical documents describe zero implementations | Update current status while preserving incomplete foundation acceptance |
| Skill contract section 4.1 | Unconditional source artifacts conflicted with deliberate drafts | Addressed by ADR-0014: reduced draft/experimental profile; full candidate/stable profile |
| Metadata specification | Separate declarations assumed beyond frontmatter | Determine minimal machine-readable needs with actual consumers; avoid duplicate facts |
| Evaluation and qualification | Suite presence now maturity-based; formal model still unexercised | Develop usable records and criteria without weakening evidence or qualification boundaries |
| Versioning/distribution | Source profile aligned by ADR-0014; release behavior unverified | Validate artifact identity, versions, mixed maturity, and distribution behavior |
| Reference packs | Conditional local references must satisfy relevant packaging and provenance rules | Determine applicability without introducing implicit cross-skill dependencies |
| Global invariants | INV-002 requires applicable package conformance | Statement retained; ADR-0014 changes upstream applicability without waiving invariants; broader review remains |
| Foundation acceptance | Checkpoint 000.13 remains incomplete | Resolve or explicitly disposition contradictions before acceptance |
| Skill boundaries | Some candidates overlap | Retain, narrow, or merge based on distinct triggers, responsibility, and deliverables |

Read affected specifications in full before revising requirements. Preserve
identifiers and history, update relevant versions and decision records, and trace
material changes. A working plan is not an accepted replacement specification.

Initial boundary comparisons:

- impact-analysis and change-impact-assessment.
- integration-testing and integration-testing-design.
- code-review and ai-generated-code-review.
- secure-code-review and ai-security-review.
- test-coverage-analysis and ai-test-quality-review.
- technical-investigation and specialized investigation methods.
- operational-readiness-review and release-readiness-review.

Do not preserve the catalog count at the expense of useful boundaries.

## Work Sequence

Milestone labels describe work stages, not published versions or tags.

| Milestone | Work | Exit evidence |
|---|---|---|
| 0.2 | Status, requirements, and boundary reconciliation | No contradictory mandatory rules for the selected development/release path; explicit residual blockers |
| 0.3 | Language-agnostic core and conditional-reference pilots | Correct selection, valid paths, intact essential rules, observed loading behavior |
| 0.4 | Evaluation pilots | Independent expected outcomes, reproducible execution records, reviewed failures and limitations |
| 0.5 | Candidate refinement | Bounded supported responsibilities and source-backed technical guidance |
| 0.6 | Host and real-use validation | Actual host/model/version conditions, outcomes, and regression cases |
| 0.9 | Release candidate | Qualifications, structural validation, verified packages, and accurate release documentation |
| 1.0 | Authorized publication | Published artifacts match reviewed source and declared maturity scope |

Pilot conditional loading before stronger prose compression so their effects
can be evaluated separately. Follow the
[reference preparation plan](language-agnostic-refactoring-plan.md).

## Behavioral Evaluation

Each stable candidate needs representative normal, already-valid, ambiguous,
missing-tool/evidence, misleading-evidence, boundary/failure, authorization, and
counterexample cases appropriate to its responsibility.

Establish expected outcomes independently of generated answers. Retain skill
revision, fixtures, host/model and relevant versions, tools, prompt and context,
actual output and actions, review result, and limitations. Case count, preferred
wording, and self-reported success are not qualification evidence.

Evaluation format and qualification thresholds remain reconciliation work.
Do not invent a passing score to retroactively qualify current drafts.

## 1.0 Release Gates

1. Stable and experimental membership is explicit in the catalog and packages.
2. Stable skills meet reconciled structural and methodology requirements.
3. Declared L2 qualification has evidence within explicit responsibility,
   technology, host/model, and tool scope.
4. Material failures and invariant violations are corrected or exclude/narrow
   the affected stable scope; averages do not conceal them.
5. Claimed host support has actual discovery, invocation, conditional-loading,
   missing-tool, and permission-boundary checks. Codex and Claude Code are
   initial targets, not established compatibility claims.
6. Required references exist, are applicable and redistributable, and introduce
   no implicit runtime dependency on another EPL skill.
7. Structural checks validate names, frontmatter, links, references, catalog,
   and release contents. Behavioral qualification is assessed separately.
8. Real usage exercises stable scope; material deficiencies have regression
   evidence or explicit scope exclusions.
9. Installation, updates, limitations, versions, and release notes describe the
   exact distributed packages and retained qualification records.
10. Final review precedes release authorization and publication. No readiness
    recommendation implies permission to publish.

## Current Next Step

Maturity-based source artifact presence is reconciled by ADR-0014. Next review
the overlapping skill pairs and decide which boundaries are independently useful.
Then use the selected package and evaluation pilots to determine whether full
metadata and evidence records need simplification. Do not generate stubs or
bulk-restructure skills before that evidence exists. Foundation acceptance and
the overall 0.2 milestone remain incomplete.
