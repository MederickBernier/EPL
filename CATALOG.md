# EPL Skill Catalog

99 active independently invocable engineering skills across 12 categories. Select a skill by the task you need to perform; category membership does not require running other skills.

**Status:** All entries are initial drafts. Catalog presence does not establish behavioral evaluation, formal EPL conformance, or competency qualification. The initial competency target is L2 — Proficient.

Each skill name links to its operational instructions. Descriptions below summarize responsibility; consult the linked file for scope, inputs, method, outputs, and limitations.

Core methods are intended to be language-agnostic where the responsibility permits. Available technology guidance and evaluated support remain separate; SQL and Dockerfile skills retain their specific domains. See the [conditional-reference preparation plan](specification/language-agnostic-refactoring-plan.md) for proposed evolution.

## Categories

| Category | Domain | Skills |
|---|---|---:|
| [EPL-01](#epl-01--core-software-engineering) | Core Software Engineering | 8 |
| [EPL-02](#epl-02--software-architecture-and-design) | Software Architecture and Design | 8 |
| [EPL-03](#epl-03--testing-and-verification) | Testing and Verification | 7 |
| [EPL-04](#epl-04--software-security-and-code-assurance) | Software Security and Code Assurance | 16 |
| [EPL-05](#epl-05--product-security-and-compliance) | Product Security and Compliance | 7 |
| [EPL-06](#epl-06--critical-reasoning-and-investigation) | Critical Reasoning and Investigation | 9 |
| [EPL-07](#epl-07--data-engineering-and-persistence) | Data Engineering and Persistence | 9 |
| [EPL-08](#epl-08--integration-and-distributed-systems) | Integration and Distributed Systems | 10 |
| [EPL-09](#epl-09--infrastructure-and-operations) | Infrastructure and Operations | 8 |
| [EPL-10](#epl-10--engineering-governance-and-quality) | Engineering Governance and Quality | 8 |
| [EPL-11](#epl-11--documentation-and-repository-practices) | Documentation and Repository Practices | 6 |
| [EPL-12](#epl-12--ai-engineering-assurance) | AI Engineering Assurance | 3 |
| **Total** | **12 categories** | **99** |

## EPL-01 — Core Software Engineering

| ID | Skill | Description |
|---|---|---|
| 001 | [requirements-analysis](skills/requirements-analysis/SKILL.md) | Analyze requirements, constraints, assumptions, and acceptance criteria. |
| 002 | [implementation-planning](skills/implementation-planning/SKILL.md) | Decompose technical requirements into implementable changes. |
| 003 | [code-implementation](skills/code-implementation/SKILL.md) | Implement functionality while preserving established contracts. |
| 004 | [code-refactoring](skills/code-refactoring/SKILL.md) | Improve internal code structure without unintentionally changing behaviour. |
| 005 | [code-review](skills/code-review/SKILL.md) | Evaluate correctness, maintainability, clarity, and implementation quality. |
| 006 | [dependency-analysis](skills/dependency-analysis/SKILL.md) | Analyze code dependencies and change propagation. |
| 007 | [impact-analysis](skills/impact-analysis/SKILL.md) | Determine the potential consequences of proposed modifications. |
| 008 | [technical-debt-analysis](skills/technical-debt-analysis/SKILL.md) | Identify, classify, and prioritize technical debt. |

## EPL-02 — Software Architecture and Design

| ID | Skill | Description |
|---|---|---|
| 009 | [architecture-review](skills/architecture-review/SKILL.md) | Evaluate architectural correctness, boundaries, and trade-offs. |
| 010 | [system-design](skills/system-design/SKILL.md) | Design systems from functional and nonfunctional requirements. |
| 011 | [domain-modeling](skills/domain-modeling/SKILL.md) | Apply domain-driven design concepts and bounded contexts. |
| 012 | [api-design](skills/api-design/SKILL.md) | Design APIs, contracts, request models, and versioning strategies. |
| 013 | [modularity-analysis](skills/modularity-analysis/SKILL.md) | Evaluate cohesion, coupling, module boundaries, and dependencies. |
| 014 | [design-pattern-selection](skills/design-pattern-selection/SKILL.md) | Identify appropriate patterns without unnecessary abstraction. |
| 015 | [architecture-decision-analysis](skills/architecture-decision-analysis/SKILL.md) | Evaluate alternatives and document architectural decisions. |
| 016 | [legacy-modernization](skills/legacy-modernization/SKILL.md) | Analyze and plan incremental modernization of existing systems. |

## EPL-03 — Testing and Verification

| ID | Skill | Description |
|---|---|---|
| 017 | [test-design](skills/test-design/SKILL.md) | Design tests from requirements, contracts, risks, and expected behaviour. |
| 018 | [unit-testing](skills/unit-testing/SKILL.md) | Develop focused, isolated, maintainable unit tests. |
| 019 | [integration-testing](skills/integration-testing/SKILL.md) | Verify interactions across components and external dependencies. |
| 020 | [regression-testing](skills/regression-testing/SKILL.md) | Detect unintended behavioural changes. |
| 021 | [property-based-testing](skills/property-based-testing/SKILL.md) | Derive and verify properties across generated inputs. |
| 022 | [mutation-testing](skills/mutation-testing/SKILL.md) | Evaluate test effectiveness through controlled code mutations. |
| 023 | [test-coverage-analysis](skills/test-coverage-analysis/SKILL.md) | Assess test coverage, verification gaps, and untested risks. |

## EPL-04 — Software Security and Code Assurance

| ID | Skill | Description |
|---|---|---|
| 024 | [secure-coding](skills/secure-coding/SKILL.md) | Apply secure implementation practices and prevent common vulnerabilities. |
| 025 | [defensive-programming](skills/defensive-programming/SKILL.md) | Design code to preserve invariants and handle unexpected conditions safely. |
| 026 | [static-analysis](skills/static-analysis/SKILL.md) | Execute and interpret static analysis tools and findings. |
| 027 | [secure-code-review](skills/secure-code-review/SKILL.md) | Perform structured security-focused source code reviews. |
| 028 | [vulnerability-analysis](skills/vulnerability-analysis/SKILL.md) | Investigate potential vulnerabilities and their actual exploitability. |
| 029 | [finding-triage](skills/finding-triage/SKILL.md) | Validate, classify, and prioritize security and analyzer findings. |
| 030 | [static-analysis-remediation](skills/static-analysis-remediation/SKILL.md) | Correct verified static analysis findings without introducing regressions. |
| 031 | [input-validation-review](skills/input-validation-review/SKILL.md) | Evaluate input handling, validation boundaries, and injection exposure. |
| 032 | [authentication-review](skills/authentication-review/SKILL.md) | Assess authentication flows and identity verification. |
| 033 | [authorization-review](skills/authorization-review/SKILL.md) | Evaluate access-control enforcement and privilege boundaries. |
| 034 | [cryptographic-implementation-review](skills/cryptographic-implementation-review/SKILL.md) | Assess appropriate cryptographic API usage and implementation risks. |
| 035 | [secrets-management-review](skills/secrets-management-review/SKILL.md) | Identify insecure credential and secret-handling practices. |
| 036 | [dependency-security-analysis](skills/dependency-security-analysis/SKILL.md) | Evaluate vulnerable dependencies and third-party component risks. |
| 037 | [secure-error-handling](skills/secure-error-handling/SKILL.md) | Analyze error propagation, exception handling, and sensitive information disclosure. |
| 038 | [security-regression-testing](skills/security-regression-testing/SKILL.md) | Develop tests that prevent reintroduction of verified security defects. |
| 039 | [software-supply-chain-security](skills/software-supply-chain-security/SKILL.md) | Evaluate build integrity, artifacts, dependencies, and supply-chain risks. |

## EPL-05 — Product Security and Compliance

| ID | Skill | Description |
|---|---|---|
| 040 | [threat-modeling](skills/threat-modeling/SKILL.md) | Identify assets, trust boundaries, threats, and mitigations. |
| 041 | [security-risk-assessment](skills/security-risk-assessment/SKILL.md) | Evaluate product security risks, likelihood, impact, and controls. |
| 042 | [security-requirements-analysis](skills/security-requirements-analysis/SKILL.md) | Derive security requirements from product behaviour and risks. |
| 043 | [secure-development-lifecycle](skills/secure-development-lifecycle/SKILL.md) | Apply security practices throughout the software development lifecycle. |
| 044 | [security-compliance-mapping](skills/security-compliance-mapping/SKILL.md) | Map product controls and evidence to applicable security requirements. |
| 045 | [security-control-verification](skills/security-control-verification/SKILL.md) | Assess whether implemented controls satisfy their intended objectives. |
| 046 | [security-evidence-preparation](skills/security-evidence-preparation/SKILL.md) | Prepare traceable technical evidence for audits and compliance reviews. |

## EPL-06 — Critical Reasoning and Investigation

| ID | Skill | Description |
|---|---|---|
| 047 | [root-cause-analysis](skills/root-cause-analysis/SKILL.md) | Investigate failures and identify supported underlying causes. |
| 048 | [failure-analysis](skills/failure-analysis/SKILL.md) | Analyze failure mechanisms, propagation, and consequences. |
| 049 | [hypothesis-testing](skills/hypothesis-testing/SKILL.md) | Construct and test competing technical explanations. |
| 050 | [assumption-analysis](skills/assumption-analysis/SKILL.md) | Identify assumptions and evaluate their validity. |
| 051 | [contradiction-analysis](skills/contradiction-analysis/SKILL.md) | Detect and investigate inconsistent technical evidence or requirements. |
| 052 | [edge-case-analysis](skills/edge-case-analysis/SKILL.md) | Identify boundary conditions and uncommon failure scenarios. |
| 053 | [failure-mode-analysis](skills/failure-mode-analysis/SKILL.md) | Systematically evaluate potential failure modes and their effects. |
| 054 | [technical-investigation](skills/technical-investigation/SKILL.md) | Conduct structured investigations of unfamiliar systems and problems. |
| 055 | [evidence-assessment](skills/evidence-assessment/SKILL.md) | Evaluate evidence quality, confidence, limitations, and competing explanations. |

## EPL-07 — Data Engineering and Persistence

| ID | Skill | Description |
|---|---|---|
| 056 | [database-schema-review](skills/database-schema-review/SKILL.md) | Evaluate schemas, relationships, constraints, and structural integrity. |
| 057 | [data-modeling](skills/data-modeling/SKILL.md) | Design conceptual, logical, and physical data models. |
| 058 | [sql-review](skills/sql-review/SKILL.md) | Review SQL for correctness, maintainability, and appropriate execution behaviour. |
| 059 | [query-optimization](skills/query-optimization/SKILL.md) | Investigate query performance and optimization opportunities. |
| 060 | [database-migration-planning](skills/database-migration-planning/SKILL.md) | Design controlled database migration strategies. |
| 061 | [data-mapping-analysis](skills/data-mapping-analysis/SKILL.md) | Analyze mappings between source and target representations. |
| 062 | [data-integrity-verification](skills/data-integrity-verification/SKILL.md) | Verify referential integrity, consistency, and business invariants. |
| 063 | [data-reconciliation](skills/data-reconciliation/SKILL.md) | Compare datasets and identify migration or synchronization discrepancies. |
| 064 | [transaction-design](skills/transaction-design/SKILL.md) | Evaluate transaction boundaries, atomicity, isolation, and failure recovery. |

## EPL-08 — Integration and Distributed Systems

| ID | Skill | Description |
|---|---|---|
| 065 | [integration-design](skills/integration-design/SKILL.md) | Design interactions between applications, services, and external systems. |
| 066 | [api-contract-review](skills/api-contract-review/SKILL.md) | Verify API request, response, compatibility, and error contracts. |
| 067 | [message-contract-design](skills/message-contract-design/SKILL.md) | Define message schemas, routing contracts, and delivery expectations. |
| 068 | [event-driven-design](skills/event-driven-design/SKILL.md) | Design event-based interactions and event ownership. |
| 069 | [distributed-failure-analysis](skills/distributed-failure-analysis/SKILL.md) | Investigate failures across distributed components. |
| 070 | [retry-idempotency-design](skills/retry-idempotency-design/SKILL.md) | Design safe retry behaviour and idempotent operations. |
| 071 | [concurrency-analysis](skills/concurrency-analysis/SKILL.md) | Investigate synchronization, race conditions, and shared-state hazards. |
| 072 | [consistency-model-analysis](skills/consistency-model-analysis/SKILL.md) | Evaluate consistency requirements and distributed state guarantees. |
| 073 | [protocol-analysis](skills/protocol-analysis/SKILL.md) | Analyze application protocols, communication contracts, and protocol behaviour. |
| 074 | [integration-testing-design](skills/integration-testing-design/SKILL.md) | Design verification strategies for interconnected systems. |

## EPL-09 — Infrastructure and Operations

| ID | Skill | Description |
|---|---|---|
| 075 | [containerization-review](skills/containerization-review/SKILL.md) | Evaluate container configurations, build practices, and runtime assumptions. |
| 076 | [dockerfile-review](skills/dockerfile-review/SKILL.md) | Review Dockerfiles for correctness, efficiency, and security. |
| 077 | [ci-cd-review](skills/ci-cd-review/SKILL.md) | Assess continuous integration and deployment pipelines. |
| 078 | [configuration-review](skills/configuration-review/SKILL.md) | Evaluate application and infrastructure configuration correctness. |
| 079 | [deployment-planning](skills/deployment-planning/SKILL.md) | Design controlled deployment and rollback procedures. |
| 080 | [observability-design](skills/observability-design/SKILL.md) | Design logging, metrics, tracing, and diagnostic capabilities. |
| 081 | [operational-readiness-review](skills/operational-readiness-review/SKILL.md) | Assess deployment prerequisites and operational risks. |
| 082 | [infrastructure-security-review](skills/infrastructure-security-review/SKILL.md) | Evaluate infrastructure configuration and security boundaries. |

## EPL-10 — Engineering Governance and Quality

| ID | Skill | Description |
|---|---|---|
| 083 | [engineering-standards-review](skills/engineering-standards-review/SKILL.md) | Evaluate adherence to defined engineering standards. |
| 084 | [coding-standards-review](skills/coding-standards-review/SKILL.md) | Assess code against language and project conventions. |
| 085 | [quality-gate-design](skills/quality-gate-design/SKILL.md) | Define measurable verification and acceptance criteria. |
| 086 | [technical-risk-analysis](skills/technical-risk-analysis/SKILL.md) | Identify and prioritize engineering risks. |
| 087 | [change-impact-assessment](skills/change-impact-assessment/SKILL.md) | Evaluate the technical consequences of proposed changes. |
| 088 | [dependency-governance](skills/dependency-governance/SKILL.md) | Assess dependency policies, maintenance, licensing, and lifecycle risks. |
| 089 | [release-readiness-review](skills/release-readiness-review/SKILL.md) | Evaluate whether a release satisfies applicable technical acceptance requirements. |
| 090 | [engineering-process-improvement](skills/engineering-process-improvement/SKILL.md) | Identify evidence-based improvements to engineering workflows. |

## EPL-11 — Documentation and Repository Practices

| ID | Skill | Description |
|---|---|---|
| 091 | [technical-documentation](skills/technical-documentation/SKILL.md) | Create clear, accurate, maintainable technical documentation. |
| 092 | [api-documentation](skills/api-documentation/SKILL.md) | Document API contracts, behaviour, examples, and limitations. |
| 093 | [architecture-documentation](skills/architecture-documentation/SKILL.md) | Document architectural structures, decisions, and system boundaries. |
| 094 | [repository-analysis](skills/repository-analysis/SKILL.md) | Investigate repository structure, conventions, and dependencies. |
| 095 | [change-documentation](skills/change-documentation/SKILL.md) | Document modifications, migration instructions, and release notes. |
| 096 | [specification-review](skills/specification-review/SKILL.md) | Evaluate technical specifications for completeness, ambiguity, and consistency. |

## EPL-12 — AI Engineering Assurance

| ID | Skill | Description |
|---|---|---|
| 099 | [ai-output-verification](skills/ai-output-verification/SKILL.md) | Verify technical claims, implementation results, and supporting evidence. |
| 100 | [ai-requirements-validation](skills/ai-requirements-validation/SKILL.md) | Assess whether AI-generated solutions satisfy the original requirements. |
| 101 | [ai-test-quality-review](skills/ai-test-quality-review/SKILL.md) | Evaluate the usefulness and correctness of AI-generated tests. |

## Choosing Between Overlapping Skills

Choose by the requested outcome:

| Need | Skill |
|---|---|
| Trace affected components and causal consequences | impact-analysis |
| Assess evidence and conditions for a change decision | change-impact-assessment |
| Design an integration verification strategy | integration-testing-design |
| Implement and execute integration tests | integration-testing |
| Identify behavior and code coverage gaps | test-coverage-analysis |
| Evaluate test oracles, assertions, and isolation | ai-test-quality-review; current title is narrower than the useful responsibility |
| Discover unfamiliar structure or behavior | technical-investigation |
| Assess ongoing operational capability | operational-readiness-review |
| Assess a specific release candidate | release-readiness-review |

The [boundary review](specification/release-1.0-plan.md#boundary-review-results)
led to three implemented consolidations. The replacement skills include the
useful checks regardless of authorship. No automatic skill chaining is required.

## Retired Names and Replacements

The following experimental names were consolidated, not independently qualified.
Their last standalone version was 0.1.0-draft. Prior content remains in Git history;
these names are no longer active skill directories or runtime aliases. Update
explicit invocations and installation selections to use the replacement.

| Historical catalog ID | Retired name | Active replacement |
|---|---|---|
| 097 | ai-generated-code-review | [code-review](skills/code-review/SKILL.md) |
| 098 | ai-security-review | [secure-code-review](skills/secure-code-review/SKILL.md) |
| 102 | ai-change-impact-review | [impact-analysis](skills/impact-analysis/SKILL.md) |

The three replacement skills are now version 0.2.0-draft and remain unqualified.
Existing installations need an explicit update; removing repository directories
neither uninstalls external copies nor creates host aliases. Retired catalog IDs
are reserved historical references and are not reassigned.

## Maintaining This Catalog

Update this file when a skill is added, renamed, retired, or materially changes responsibility. Keep descriptions aligned with the linked SKILL.md. Identifiers are catalog references, not execution order or maturity rankings. Categories group related responsibilities; intentional overlaps should be evaluated through use.
