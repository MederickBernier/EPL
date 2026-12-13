# EPL 1.0 Release Plan

Version: 0.1.0-draft.
Status: Working plan; specification reconciliation remains incomplete.

## Release Scope

Target a stable, qualified subset with the remaining catalog clearly experimental.
The original 102 drafts now comprise 99 active skills and three consolidated
historical names, not 99 demonstrated capabilities.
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
| Skill boundaries | Initial review complete; three authorship-based duplicates consolidated | Validate remaining distinctions through usage and host-selection cases |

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

### Boundary Review Results

Status: Initial source review complete; three recommended consolidations are now
implemented. The tables below preserve the review rationale; they are not
host-selection test results. The active inventory is 99 drafts; no qualification
has been established.

Selection should follow the requested engineering outcome, not the author's
identity. Supporting analysis may overlap without requiring automatic invocation
of another skill. A general review may report a security defect it encounters;
that does not establish comprehensive security-review coverage.

| Comparison | Source-based conclusion | Selection boundary and output |
|---|---|---|
| impact-analysis / change-impact-assessment | Retain; make selection wording explicit during refinement | First traces what can be affected and why, producing causal impact paths. Second assesses whether evidence, transition needs, and blockers support a bounded change decision, producing a recommendation without authorization. |
| integration-testing / integration-testing-design | Retain | First implements and executes tests, reporting actual outcomes. Second designs boundaries, environments, cases, and evidence strategy; a plan is not a test run. |
| code-review / ai-generated-code-review | Recommend consolidating the latter into code-review | Their defect, API, contract, maintainability, and test checks apply regardless of authorship. Preserve useful generated-artifact checks as conditional guidance rather than a second broad review entry point. |
| secure-code-review / ai-security-review | Recommend consolidating the latter into secure-code-review | Both trace attacker influence, controls, reachability, and consequences. Generated shortcuts are examples of weaknesses, not a separate security method. Product AI execution/tool boundaries remain applicable specialist guidance when actually present. |
| test-coverage-analysis / ai-test-quality-review | Retain distinct responsibilities; revisit authorship-limited naming | Coverage assesses which behaviors have evidence and where gaps remain. Test-quality review examines oracle independence, path execution, assertions, isolation, and defect sensitivity. Weak tests deserve review regardless of author; no rename is implemented here. |
| technical-investigation / specialized investigation skills | Retain with question-driven selection | Broad investigation establishes unknown structure or behavior. Root-cause analysis explains why an observed failure occurred; failure-analysis traces propagation and recovery; hypothesis-testing discriminates explanations. Choose the requested deliverable, without automatic chaining. |
| operational-readiness-review / release-readiness-review | Retain | Operational review assesses the ability to operate under stated conditions, including an already deployed system. Release review binds acceptance evidence to a particular candidate artifact. Neither grants release authority. |

An additional overlap surfaced during review:

| Comparison | Source-based conclusion | Preserved value |
|---|---|---|
| impact-analysis / ai-change-impact-review | Recommend consolidating the latter into impact-analysis | Preserve comparison of requested, claimed, and actual scope; weakened verification; and omitted collateral edits. These checks apply to human-produced changes too. |

Keep ai-output-verification and ai-requirements-validation in the current scope:
their immediate questions are whether reported results are supported and whether
the delivered solution satisfies the original request. Neither is a replacement
for code review. Their broader naming and remaining overlaps should be tested
through real use rather than resolved by speculative renaming.

### Implemented Consolidations

- ai-generated-code-review into code-review.
- ai-security-review into secure-code-review.
- ai-change-impact-review into impact-analysis.

The three survivors advance from 0.1.0-draft to 0.2.0-draft. Their added checks
cover actual APIs and runtime versions, weak or self-confirming tests, unsupported
claims, unsafe controls, actual product AI boundaries when present, and collateral
changes. Core operating constraints remain intact. No specialized reference files
were needed for these concise additions.

Old entry points are removed from the active skills directory, with names and
replacement links retained in the catalog and full prior content in Git history.
Old catalog IDs are reserved, not reassigned. These are source consolidations,
not runtime aliases or automatic uninstallations of external copies.

### Selection Cases for Later Evaluation

These are expected selection outcomes for review, not executed evaluations.

| Request | Intended primary responsibility |
|---|---|
| What callers and data paths can this signature change affect? | impact-analysis |
| Does the available evidence support proceeding with this change? | change-impact-assessment |
| Design checks for our service-to-broker workflow. | integration-testing-design |
| Implement and run the broker interaction checks. | integration-testing |
| Review this generated implementation for defects. | code-review after proposed consolidation |
| Can this generated endpoint expose another tenant's data? | secure-code-review after proposed consolidation |
| We have high line coverage; which required behaviors remain unverified? | test-coverage-analysis |
| These tests mock the operation they claim to verify; are their assertions useful? | test-quality responsibility, currently ai-test-quality-review |
| Establish how this unfamiliar application loads plugins. | technical-investigation |
| Explain why the observed startup failed. | root-cause-analysis |
| What committed and what needs recovery after this timeout? | failure-analysis |
| Which experiment distinguishes stale configuration from a code defect? | hypothesis-testing |
| Can we support and recover this deployed service? | operational-readiness-review |
| Is artifact version X ready against its release acceptance criteria? | release-readiness-review |
| The assistant claims all checks passed; what actually ran? | ai-output-verification |
| The code passes tests, but did it implement the user's requested behavior? | ai-requirements-validation |

Combined requests may require several responsibilities within the authorized
task. A primary selection is not an exclusivity rule and does not automatically
authorize tool execution or invocation of another skill.

### Consolidation Preparation

For each of the three recommended consolidations:

1. Preserve unique useful checks in the surviving skill, directly or through a
   justified conditional reference. Do not add an empty reference solely to split
   a short method.
2. Revise trigger descriptions and selection guidance; update the affected skill
   version and relevant evaluation ideas.
3. Record the old name and replacement explicitly. Preserve source history and
   do not silently delete an identity or leave an active duplicate with misleading
   status. Decide the transitional representation before changing directories.
4. Update catalog, preparation inventory, counts, and status together. Three
   implemented consolidations would yield 99 active skills with three historical
   names; that is a forecast, not the current inventory.
5. Check package independence, preserved constraints, link integrity, and the
   selection cases above. Behavioral and host-selection validation remain open.

Do not promote the remaining skills to stable or claim that the whole catalog
has been audited based on this limited boundary review.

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

The three consolidations are implemented with historical names and replacement
guidance in the catalog. The secure-coding conditional-reference package is now
implemented as 0.2.0-draft, with a generic core and Java/C# references. Structural
inspection is not behavioral or host-loading evaluation. The original baseline
remains in Git history; no context token savings have been measured.

Ten concrete pilot scenarios now exist in
[the evaluator manifest](../skills/secure-coding/evaluations/scenarios.yaml), with
separate task inputs, expected outcomes, and execution procedure. All are
defined; a first partial exploratory run is now recorded below. Partial fixture validation and limitations are recorded in
[VALIDATION.md](../skills/secure-coding/evaluations/VALIDATION.md): Java/C# snippets
compile in the recorded environment, Python binding examples pass in memory,
and legacy API expectations have supporting reference evidence. This is not an
evaluated skill run; provider integration and YAML parser checks remain absent.
No host-loading, behavioral, token-saving, or qualification result is implied.

The [first run report](../skills/secure-coding/evaluations/runs/pilot-001/REPORT.md)
records two useful technical outcomes (SC-P01/P02) and two tool-blocked attempts
(SC-P09/P10). All four are INCONCLUSIVE overall because independent loading
evidence is missing or execution was blocked; six other cases remain NOT_EXECUTED.
No qualification, host compatibility, or token-saving claim is established.

The [second run report](../skills/secure-coding/evaluations/runs/pilot-002/REPORT.md)
adds useful technical results for SC-P03/P05/P06/P07. A no-op non-shell tool check
returned a managed-execution prerequisite error requiring a usable CODEX_CLI_PATH;
no repository or global environment changes were made. SC-P09/P10 remain blocked,
not passed. SC-P04/P08 and a matched single-file baseline remain unattempted.

Next exercise supported remaining cases and the matched baseline. Retain the
restricted cases until a responsive permitted file-access backend is available;
do not weaken their permissions. Independent loading evidence is still absent,
so these results do not justify catalog-wide progressive loading. Foundation
acceptance and milestone 0.2 remain incomplete.
