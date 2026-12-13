# Language-Agnostic Skills and Conditional References

Status: First secure-coding reference package implemented; behavioral/loading evaluation pending. Inventory updated after three skill consolidations.
Plan version: 0.1.0-draft.

## Direction

Keep each skill's methodology independent of programming language wherever its
responsibility permits. Move substantial implementation-specific guidance into
explicitly selected references inside that skill's package.

Language independence does not mean technology independence. SQL review remains
about SQL; Dockerfile review remains about Dockerfiles. Domain-modeling language
means business vocabulary, not a programming-language restriction.

Do not imply universal technology support. Separate methodology applicability,
available references, and evaluated technology scope. Generalizing a description
does not qualify the skill on additional languages.

## Package Responsibilities

| Layer | Content | Loading rule |
|---|---|---|
| SKILL.md | Objective, inputs, core procedure, selection rules, essential constraints, output, completion | Entry point for the selected skill |
| Language reference | Language semantics, APIs, idioms, examples, language-specific failure cases | Read only for relevant target languages and tasks |
| Tool or framework reference | Commands, configuration, result interpretation, framework behavior | Read only for tools or frameworks actually involved |
| Engine or platform reference | SQL dialect, transaction behavior, operating system, deployment or provider details | Read only for the actual environment |
| Protocol or obligation reference | Protocol semantics or source-backed instrument/edition guidance | Read only for applicable interfaces or obligations |
| Specialized procedure | A substantial branch of the same responsibility | Read only when that branch applies |

Keep references self-contained within each skill package. Do not require another
EPL skill to execute or rely on an implicitly installed global reference pack.
Start with a flat references directory and explicit filenames; introduce deeper
structure only when actual volume justifies it.

## Complete Catalog Classification

All 99 active skills remain independently invocable. The following inventory identifies
reference candidates, not mandatory new files. Core-first skills can gain a
reference later if real usage produces substantial specialized guidance.

### EPL-01 - Core Software Engineering

| Skill | Preparation |
|---|---|
| requirements-analysis | Core-first; no initial language reference |
| implementation-planning | Core-first; inspect repository tooling rather than embed command catalogs |
| code-implementation | Optional language/framework references as implementation guidance grows |
| code-refactoring | Optional language references for semantics-sensitive transformations |
| code-review | Optional language/framework references for recurring semantic pitfalls |
| dependency-analysis | Optional build-system and ecosystem references |
| impact-analysis | Core-first; no initial language reference |
| technical-debt-analysis | Core-first; no initial language reference |

### EPL-02 - Software Architecture and Design

| Skill | Preparation |
|---|---|
| architecture-review | Core-first; optional substantial domain-specific review guidance |
| system-design | Core-first; platform references only for concrete decisions |
| domain-modeling | Core-first; preserve business-language terminology |
| api-design | Protocol/framework references; language bindings only when needed |
| modularity-analysis | Optional language/build references for boundary enforcement |
| design-pattern-selection | Core-first; language examples only where semantics affect selection |
| architecture-decision-analysis | Core-first; no initial language reference |
| legacy-modernization | Specialized discovery/coexistence/data procedures; ecosystem references when justified |

### EPL-03 - Testing and Verification

| Skill | Preparation |
|---|---|
| test-design | Core-first; no initial language reference |
| unit-testing | Test-framework references; language semantics where relevant |
| integration-testing | Dependency/environment/framework references |
| regression-testing | Core-first; harness-specific guidance only when substantial |
| property-based-testing | Framework references and specialized generator/stateful procedures |
| mutation-testing | Mutation-tool references and result interpretation |
| test-coverage-analysis | Coverage-tool references; keep evidence assessment in the core |

### EPL-04 - Software Security and Code Assurance

| Skill | Preparation |
|---|---|
| secure-coding | Generalize core; initial Java and C# references plus justified sensitive-operation guidance |
| defensive-programming | Generalize core; initial Java and C# references for lifecycle, ownership, exceptions, and concurrency |
| static-analysis | Generalize entry description; analyzer references for SonarQube, Roslyn, and SpotBugs |
| secure-code-review | Optional language/framework references; core remains source-to-sink reasoning |
| vulnerability-analysis | Core-first; technology-specific applicability guidance only when reusable |
| finding-triage | Core-first; tool fields and status mapping only when needed |
| static-analysis-remediation | Analyzer and language references; keep validated-finding workflow in core |
| input-validation-review | Optional parser/framework and input-category guidance |
| authentication-review | Authentication mechanism and framework references |
| authorization-review | Policy-model/framework and specialized enforcement guidance |
| cryptographic-implementation-review | Operation/library references; no custom cryptographic language |
| secrets-management-review | Provider, CI, runtime, and specialized lifecycle guidance |
| dependency-security-analysis | Ecosystem/scanner references; shared applicability method in core |
| secure-error-handling | Optional language/framework references for propagation and diagnostics |
| security-regression-testing | Optional framework/control-specific procedures |
| software-supply-chain-security | CI, signing, provenance, and verification-tool references |

### EPL-05 - Product Security and Compliance

| Skill | Preparation |
|---|---|
| threat-modeling | Optional product-domain and lifecycle guidance; no initial language files |
| security-risk-assessment | Core-first; organizational method only if supplied and applicable |
| security-requirements-analysis | Core-first; source-backed obligation references when needed |
| secure-development-lifecycle | Core-first; product-specific lifecycle guidance only when substantial |
| security-compliance-mapping | Instrument/edition references with authoritative sources and access limits |
| security-control-verification | Control-specific verification procedures |
| security-evidence-preparation | Artifact-format, provenance, and redaction procedures |

### EPL-06 - Critical Reasoning and Investigation

| Skill | Preparation |
|---|---|
| root-cause-analysis | Core-first; no initial language reference |
| failure-analysis | Core-first; no initial language reference |
| hypothesis-testing | Core-first; no initial language reference |
| assumption-analysis | Core-first; no initial language reference |
| contradiction-analysis | Core-first; no initial language reference |
| edge-case-analysis | Core-first; language semantics only when substantial guidance develops |
| failure-mode-analysis | Core-first; organization/domain methods only when applicable |
| technical-investigation | Core-first; no initial language reference |
| evidence-assessment | Core-first; no initial language reference |

### EPL-07 - Data Engineering and Persistence

| Skill | Preparation |
|---|---|
| database-schema-review | Database-engine references |
| data-modeling | Optional model-family and physical-engine guidance |
| sql-review | Preserve SQL scope; dialect/engine references |
| query-optimization | Database-engine and measurement-tool references |
| database-migration-planning | Engine-pair guidance and transition/recovery procedures |
| data-mapping-analysis | Specialized identity, merge/split, temporal, and numeric procedures |
| data-integrity-verification | Engine-specific query and snapshot guidance |
| data-reconciliation | Snapshot/streaming and record/aggregate procedures |
| transaction-design | Engine/framework and cross-resource coordination references |

### EPL-08 - Integration and Distributed Systems

| Skill | Preparation |
|---|---|
| integration-design | Core-first; protocol/platform references when justified |
| api-contract-review | Protocol/schema/framework references |
| message-contract-design | Serialization/broker references |
| event-driven-design | Specialized publication, projection, coordination, and replay procedures |
| distributed-failure-analysis | Core-first; diagnostic-tool references only when useful |
| retry-idempotency-design | Storage/provider references and specialized processing procedures |
| concurrency-analysis | Language/runtime/engine references |
| consistency-model-analysis | Store, replication, cache, and projection references |
| protocol-analysis | Protocol/version, framing, and offline-analysis references |
| integration-testing-design | Core-first; environment-family procedures as needed |

### EPL-09 - Infrastructure and Operations

| Skill | Preparation |
|---|---|
| containerization-review | Runtime/orchestrator references |
| dockerfile-review | Preserve Dockerfile scope; builder/version references where necessary |
| ci-cd-review | CI-provider and runner references |
| configuration-review | Framework/loader and platform references |
| deployment-planning | Rollout, migration, firmware/device, and platform procedures |
| observability-design | Signal-family and instrumentation-platform references |
| operational-readiness-review | Core-first; environment-specific evidence needs when substantial |
| infrastructure-security-review | Provider, operating-system, orchestrator, and network references |

### EPL-10 - Engineering Governance and Quality

| Skill | Preparation |
|---|---|
| engineering-standards-review | Core-first; exact applicable standards remain authoritative inputs |
| coding-standards-review | Language/linter references; project conventions remain authoritative inputs |
| quality-gate-design | Core-first; enforcement-platform reference only when needed |
| technical-risk-analysis | Core-first; no initial language reference |
| change-impact-assessment | Core-first; no initial language reference |
| dependency-governance | Ecosystem and source-backed lifecycle/license guidance |
| release-readiness-review | Core-first; no initial language reference |
| engineering-process-improvement | Core-first; no initial language reference |

### EPL-11 - Documentation and Repository Practices

| Skill | Preparation |
|---|---|
| technical-documentation | Core-first; format-specific procedures only when substantial |
| api-documentation | Protocol/schema/generator references |
| architecture-documentation | Core-first; notation/tool guidance only when needed |
| repository-analysis | Build-system/ecosystem references as navigation guidance grows |
| change-documentation | Core-first; repository templates remain task inputs |
| specification-review | Core-first; no initial language reference |

### EPL-12 - AI Engineering Assurance

| Skill | Preparation |
|---|---|
| ai-output-verification | Core-first; no initial language reference |
| ai-requirements-validation | Core-first; no initial language reference |
| ai-test-quality-review | Core-first; no initial language reference |

## First Implementation Candidates

| Order | Skill | Proposed work |
|---|---|---|
| 1 | secure-coding | Remove Java/C# restriction from generic objective and trigger; preserve explicit initial reference/evaluation scope; add useful Java and C# guidance |
| 2 | defensive-programming | Replace Java/C#-specific core wording with generic resource/lifecycle rules; move actual language behavior to references |
| 3 | static-analysis | Keep discovery/execution/evidence method generic; move analyzer-specific commands and interpretation to selected references |
| 4 | static-analysis-remediation | Keep correction workflow generic; add tool/language guidance only for demonstrated recurring needs |
| 5 | authentication-review | Pilot functionality-specific loading with mechanism/framework references rather than one file per programming language |

Proposed first package examples:

```text
skills/secure-coding/SKILL.md
skills/secure-coding/references/java.md
skills/secure-coding/references/csharp.md

skills/static-analysis/SKILL.md
skills/static-analysis/references/sonarqube.md
skills/static-analysis/references/roslyn.md
skills/static-analysis/references/spotbugs.md
```

The secure-coding paths now exist in the first pilot package. The static-analysis paths remain planned. File existence does not establish evaluated support or host loading behavior.

## Entry-Point Selection Contract

1. Determine the task mode, actual languages, framework, tool, platform, and
   versions from accessible project evidence before asking the user.
2. Select references from a small explicit table in SKILL.md with exact relative
   paths and applicability conditions. Do not load every reference by default.
3. Read multiple references when actual boundaries require them. Read a language
   guide only for relevant code, not merely because that language exists elsewhere
   in the repository.
4. For unsupported technology, apply only the justified generic methodology and
   use authoritative project/platform evidence. Disclose missing specialized
   guidance and avoid claiming evaluated support. Ask only if the missing detail
   blocks a correct or authorized next step.
5. Keep authorization, evidence integrity, output, and completion rules in the
   entry point. Keep references subordinate to user and host instructions.
6. Make any dependent reference reads explicit and bounded; avoid recursive
   reference chains or hidden cross-skill dependencies.

## Reference Content Contract

Each introduced reference should state:

- Responsibility and applicability, including relevant versions or conditions.
- Concrete semantic differences, pitfalls, procedures, and useful examples.
- Authoritative sources and verification date for version-sensitive guidance.
- Limits, prerequisites, and checks appropriate to its claims.

Do not create empty templates, repeat the entire core method, or add files merely
to make every package structurally identical. Do not embed secrets or reproduce
restricted standards without appropriate rights.

## Validation and Rollout

Keep existing single-file drafts as the comparison baseline in Git. Do not change
compact notation and packaging simultaneously in the first pilot: isolate the
effect of conditional loading before evaluating stronger prose compression.

For each pilot, check:

- Same essential behavior and decision boundaries as the baseline.
- Exact reference paths exist and applicability rules are unambiguous.
- Java-only, C#-only, mixed, and unsupported-language tasks select appropriate
  references for language pilots.
- Tool absent, stale report, partial scan, and actual-tool selection behave
  correctly for the static-analysis pilot.
- Normal, ambiguous, failure, and authorization-sensitive tasks remain reliable.
- Actual loaded files and total context tokens are measured in the target host,
  including entry point, references, and discovery overhead where observable.
- No claims of qualification, universal support, or lower token usage without
  evidence. Reading a reference does not guarantee it will later be unloaded.

Roll out one skill at a time after reviewing pilot results. Keep one commit per
skill change, including its entry point and required references together. Keep
planning-only changes separate. Do not bulk-generate reference catalogs before
their content has demonstrated value.

## Consolidated Historical Entries

The original inventory contained 102 skills. ai-generated-code-review was merged
into code-review, ai-security-review into secure-code-review, and
ai-change-impact-review into impact-analysis. Their useful checks remain in the
survivors; reference planning now covers 99 active skills. See the catalog for
retired names and migration guidance. No conditional-reference pilot is completed
by these consolidations.
