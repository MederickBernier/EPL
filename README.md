# Engineering Practice Library (EPL)

Portable, professionally grounded, evidence-driven engineering practices for AI-assisted software development.

## Project Status

- **Version:** `0.1.0-draft`
- **Status:** 99 active experimental skill drafts; three consolidated historical names; none qualified
- **Current phase:** 000 — Foundation
- **Current checkpoint:** 000.12 — Versioning and Distribution Policy
- **License:** Apache-2.0

## Overview

The Engineering Practice Library (EPL) is a library of engineering methodologies distributed as independently invocable AI skills.

EPL supports software development, architecture, investigation, verification, security, modernization, and technical assurance.

The project emphasizes professional methodologies, explicit contracts, evidence-based conclusions, and progressively demonstrated competency.

The initial competency objective is **L2 — Proficient**, representing reliable professional assistance within a defined and evaluated scope.

The underlying engineering methodology is EPL's primary asset. AI skills are its delivery mechanism.

See the [Project Charter](specification/charter.md) for the authoritative project purpose, objectives, scope, and boundaries.

Browse the [Skill Catalog](CATALOG.md) for all 99 active draft skills, grouped into twelve categories with descriptions and links to their instructions. Draft availability does not imply evaluation or qualification.

## Core Direction

- Standalone engineering skills.
- Platform-independent methodologies.
- Security and correctness by design.
- Evidence-driven verification.
- Progressive competency development.
- Human authority over engineering decisions.
- Explicit authorization and responsibility boundaries.
- Professional methodologies rather than persona prompting.
- Evaluation-based competency qualification.
- Independent skill distribution.
- Progressive reference loading.
- Incremental, evidence-driven improvement.

## Foundational Specifications

The following specifications establish the authoritative EPL foundation.

| Specification | Responsibility |
|---|---|
| [Project Charter](specification/charter.md) | Project identity, objectives, scope, and boundaries. |
| [Design Principles and Non-Goals](specification/design-principles.md) | Skill design philosophy, evidence handling, and interpretation of project non-goals. |
| [Common Skill Contract](specification/skill-contract.md) | Mandatory skill structure, execution contracts, evidence, deliverables, verification, and completion semantics. |
| [Global Invariants](specification/invariants.md) | Non-negotiable structural, execution, authorization, evidence, security, verification, competency, and governance properties. |
| [Classification and Permission Model](specification/permission-model.md) | Functional classifications, operational capabilities, authorization boundaries, and host enforcement requirements. |
| [Skill Metadata Specification](specification/metadata-schema.md) | Declarative metadata, identity, lifecycle, competency, capabilities, references, compatibility, and validation. |
| [Reference Pack Specification](specification/reference-pack.md) | Shared technical knowledge, provenance, applicability, licensing, dependencies, packaging, and reference verification. |
| [Professional Competency Model](specification/competency-model.md) | Competency levels, professional profiles, evaluated scope, multidimensional assessment, and qualification boundaries. |
| [Professional Methodology Standard](specification/methodology-standard.md) | Common professional methodology obligations, investigation, technical decisions, verification, and methodological assurance. |
| [Competency Qualification Standard](specification/qualification-standard.md) | Qualification gates, competency evidence, evaluation coverage, qualification decisions, reassessment, suspension, and reinstatement. |
| [Evaluation Methodology Standard](specification/evaluation-standard.md) | Evaluation scenarios, fixtures, expected outcomes, evidence collection, scoring, repeatability, and evaluation validity. |
| [Versioning and Distribution Policy](specification/versioning-distribution.md) | Artifact versioning, compatibility, release maturity, canonical packages, host adapters, release integrity, installation, and retirement. |

Architectural decisions are maintained in the [decisions](decisions/) directory.

### Specification Status

The twelve specifications listed above have been established through their respective architectural decision checkpoints.

They remain subject to cross-specification reconciliation during checkpoint 000.13. [ADR-0014](decisions/ADR-0014-maturity-based-source-packaging.md) establishes maturity-based source packaging; full contract conformance and foundation acceptance are not claimed.

Establishing a specification does not independently establish that it has been implemented or validated against reference skills.

## Professional Competency

EPL uses an evidence-based competency model.

| Level | Classification |
|---|---|
| L1 | Foundational |
| L2 | Proficient |
| L3 | Advanced |
| L4 | Specialist |
| L5 | Expert |

The initial stable qualification target is **L2 — Proficient**.

Competency qualification requires supporting evaluation evidence and remains bounded by the evaluated skill version, execution environment, technologies, responsibilities, and applicable tools.

Competency levels do not represent professional accreditation or human-equivalent experience.

## Skill Architecture

Each skill is intended to be independently invocable. Current drafts have not been evaluated for full EPL contract conformance.

The current experimental package contains one entry point:

```text
skill-name/SKILL.md
```

Add required operational references when needed. Draft and experimental source packages may use the reduced profile; candidate and stable source packages require metadata.yaml and evaluations/scenarios.yaml. Structural profile conformance is distinct from full contract conformance and qualification. See the [1.0 Release Plan](specification/release-1.0-plan.md) for remaining work.

Skills must not require other EPL skills, agents, or orchestration to perform their declared responsibilities.

## Evaluation and Qualification

EPL separates:

- Structural conformance.
- Methodology conformance.
- Evaluation correctness.
- Evaluation validity.
- Invariant conformance.
- Demonstrated competency.
- Invocation completion.

These properties are independently assessed.

Qualification is based on evaluation evidence, mandatory gates, and explicit competency scope.

A skill's qualification does not guarantee universal correctness, security, or compliance.

## Non-Goals

EPL is not:

- An autonomous agent framework.
- A multi-agent system.
- A workflow orchestrator.
- An automatic skill-chaining system.
- An autonomous software factory.
- A custom AI execution runtime.
- A professional accreditation authority.
- A replacement for human engineering judgment.
- A universal guarantee of software correctness or security.

## Initial Stable Candidates

All five candidates are currently experimental drafts:

1. **Secure Coding** - Secure implementation practices.
2. **Defensive Programming** - Invariants, ownership, and failure handling.
3. **Static Analysis** - Analyzer execution and evidence interpretation.
4. **Static Analysis Remediation** - Correct validated findings while preserving contracts.
5. **Authentication Review** - Identity verification and session lifecycle.

The 1.0 target is a qualified subset with the remaining catalog explicitly experimental. Candidate selection does not imply readiness.

## Development

EPL follows an **Iterative Cascade** development approach:

1. Establish requirements and architectural boundaries.
2. Formalize the applicable specifications.
3. Implement bounded capabilities.
4. Verify conformance.
5. Evaluate actual behaviour.
6. Reconcile identified deficiencies.
7. Progressively expand the library.

Development prioritizes working skills, proportionate governance, and evidence from usage. Formal foundation acceptance remains incomplete.

The original 102 drafts now comprise 99 active skills and three consolidated historical names. Structural inventory checks have been performed; behavioral evaluation, host compatibility, and competency qualification have not been established. See the [1.0 Release Plan](specification/release-1.0-plan.md) for active milestones and release gates. Milestone labels do not represent published versions.

See [ROADMAP.md](ROADMAP.md) for development progress and [CHANGELOG.md](CHANGELOG.md) for changes.

## License

Licensed under the Apache License, Version 2.0.

See [LICENSE](LICENSE) for details.

Third-party references and standards remain subject to their respective licensing and attribution requirements.
