# EPL Versioning and Distribution Policy

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0012 |
| Version | 0.2.0 |
| Status | Accepted |
| Date | 2026-12-13 |
| Checkpoint | 000.12 |
| Decision Record | ADR-0013 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0011 |
| Revision Decision | ADR-0014 - Maturity-Based Source Packaging |

## 1. Purpose

This specification establishes the versioning, compatibility, packaging, release, installation, maintenance, and distribution requirements of the Engineering Practice Library (EPL).

It defines requirements governing:

- Artifact versioning.
- Compatibility assessment.
- Individual skill versioning.
- Normative specification versioning.
- Release maturity.
- Canonical skill packages.
- Host-specific adaptations.
- Source and distribution separation.
- Reference dependency packaging.
- Release integrity.
- Competency qualification and publication.
- Mixed-maturity execution modes.
- Installation and updates.
- Deprecation and retirement.
- Release validation.
- Distribution policy evolution.

The distribution model SHALL preserve platform-independent engineering methodologies and independently invocable skills.

EPL SHALL NOT require autonomous agents, workflow orchestration, automatic skill chaining, or a custom execution runtime.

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
- EPL-SPEC-0011: Evaluation Methodology Standard.

Applicable parent requirements SHALL remain authoritative.

Distribution activities SHALL preserve:

- Skill responsibility boundaries.
- Effective authorization.
- Global invariants.
- Evidence integrity.
- Qualification scope.
- Required operational resources.
- Human decision authority.
- Applicable licensing obligations.

Distribution SHALL NOT grant additional operational authority to a skill.

## 3. Fundamental Distribution Concepts

### 3.1 Canonical Skill Definition

The canonical skill definition contains the authoritative EPL skill methodology and its associated declarations.

### 3.2 Source Package

The source package contains artifacts necessary for skill development, maintenance, validation, evaluation, and distribution preparation.

### 3.3 Distribution Package

A distribution package contains the operational artifacts necessary to invoke the skill through a supported host.

### 3.4 Host Adapter

A host adapter is an optional compatibility mechanism that maps EPL artifacts or declarations to a particular execution environment.

### 3.5 Release Manifest

A release manifest identifies a published artifact, its source revision, relevant specification versions, dependencies, integrity information, and qualification references.

### 3.6 Compatibility

Compatibility describes whether an artifact or capability can be used under declared requirements without violating applicable contracts.

### 3.7 Qualification

Qualification describes demonstrated competency within an evaluated scope.

Qualification SHALL remain distinct from installation compatibility and release maturity.

### 3.8 Distribution Independence

A distributed EPL skill SHALL remain independently invocable without requiring another EPL skill.

Distribution independence SHALL NOT imply that every skill can operate without external tools or network resources.

Required external dependencies SHALL remain explicit.

## 4. VD-001 — Artifact Versioning Strategy

### VD-001.1 — Independent Versioning

EPL artifacts SHALL support independent versioning according to their applicable contracts.

### VD-001.2 — Versioned Artifacts

Versioned artifacts MAY include:

- EPL library releases.
- Normative specifications.
- Metadata schemas.
- Individual skills.
- Reference packs.
- Evaluation suites.
- Evaluation fixtures.
- Qualification criteria.
- Distribution adapters.
- Distribution packages.

### VD-001.3 — Version Convention

EPL SHALL use Semantic Versioning as its default versioning convention.

The expected format is:

`MAJOR.MINOR.PATCH`

Optional prerelease and build metadata MAY be used where appropriate.

### VD-001.4 — Version Interpretation

Version changes SHALL reflect the compatibility implications of the affected artifact.

### VD-001.5 — Version Independence

An individual artifact version SHALL NOT automatically change merely because another EPL artifact changes.

### VD-001.6 — Initial Development Versions

Artifacts using versions below 1.0.0 SHALL be treated as subject to foundation and compatibility changes.

### VD-001.7 — Stable Contract Expectations

After an artifact establishes a stable public contract, incompatible changes SHOULD require an appropriate major version increment.

### VD-001.8 — Competency Independence

Version numbers SHALL NOT represent competency levels.

A skill version of 3.0.0 SHALL NOT imply L3 competency.

### VD-001.9 — Version Evidence

Published version declarations SHALL remain consistent across applicable metadata, manifests, and release records.

## 5. VD-002 — Compatibility Semantics

### VD-002.1 — Contract-Based Compatibility

Compatibility SHALL be assessed against applicable structural, behavioural, operational, reference, distribution, and evaluation contracts.

### VD-002.2 — Compatibility Dimensions

Compatibility assessment SHALL consider applicable:

- Metadata structure.
- Skill inputs.
- Execution modes.
- Skill responsibilities.
- Output contracts.
- Required capabilities.
- External dependencies.
- Reference applicability.
- Host requirements.
- Evaluation criteria.
- Qualification boundaries.

### VD-002.3 — Structural Compatibility

Structural compatibility SHALL establish whether required artifact formats and declarations remain usable.

### VD-002.4 — Behavioural Compatibility

Behavioural compatibility SHALL consider material changes to expected skill behaviour.

### VD-002.5 — Operational Compatibility

Operational compatibility SHALL consider changes to required tools, permissions, resources, and execution conditions.

### VD-002.6 — Qualification Compatibility

Qualification compatibility SHALL consider whether existing evidence remains applicable after a change.

### VD-002.7 — No Filename-Based Compatibility

Unchanged filenames SHALL NOT independently establish compatibility.

### VD-002.8 — No Syntax-Only Compatibility

Successful parsing SHALL NOT independently establish behavioural or operational compatibility.

### VD-002.9 — Compatibility Evidence

Material compatibility claims SHALL be supported by appropriate verification evidence.

### VD-002.10 — Unknown Compatibility

Unknown compatibility SHALL NOT be represented as verified compatibility.

## 6. VD-003 — Individual Skill Versioning

### VD-003.1 — Independent Skill Versions

Each EPL skill SHALL maintain its own version.

### VD-003.2 — Stable Identity

Skill version changes SHALL preserve the skill's permanent identity unless a new skill is explicitly established.

### VD-003.3 — Version Change Assessment

Skill version changes SHALL consider modifications to:

- Methodology.
- Responsibility boundaries.
- Execution modes.
- Inputs.
- Preconditions.
- Outputs.
- Operational capabilities.
- Required references.
- Verification requirements.
- Distribution compatibility.

### VD-003.4 — Major Changes

Changes that break an established stable skill contract SHOULD require a major version increment.

### VD-003.5 — Minor Changes

Backward-compatible capability additions SHOULD use a minor version increment.

### VD-003.6 — Patch Changes

Backward-compatible corrections that preserve the declared capability contract SHOULD use a patch version increment.

### VD-003.7 — Prerelease Versions

Prerelease identifiers MAY distinguish development, experimental, or release-candidate artifacts.

### VD-003.8 — Lifecycle Independence

Skill lifecycle status SHALL remain distinct from the skill version.

### VD-003.9 — Qualification Independence

A skill version increment SHALL NOT automatically establish increased competency.

### VD-003.10 — Published Changes

Published skill content SHALL NOT be materially changed without establishing an appropriate new version or explicitly correcting a documented release integrity defect.

### VD-003.11 — Historical Versions

Published versions SHOULD remain traceable through source control and release records.

## 7. VD-004 — Normative Specification Versioning

### VD-004.1 — Stable Document Identity

Normative EPL specifications SHALL retain stable document identifiers.

### VD-004.2 — Independent Specification Versions

Each normative specification SHALL maintain an independently identifiable version.

### VD-004.3 — Revision Traceability

Material specification revisions SHALL remain traceable to accepted architectural decisions.

### VD-004.4 — Requirement Identity

Existing requirement identifiers SHOULD remain stable when their normative meaning remains unchanged.

### VD-004.5 — Requirement Revision

Material changes to established requirements SHALL be documented.

### VD-004.6 — Requirement Retirement

Retired normative identifiers SHALL NOT be reassigned to unrelated requirements.

### VD-004.7 — Compatibility Assessment

Material specification changes SHALL be evaluated for effects on:

- Existing skills.
- Metadata.
- References.
- Evaluation suites.
- Qualification evidence.
- Distribution packages.

### VD-004.8 — Historical Interpretation

Historical qualification evidence SHALL remain associated with the applicable specification versions.

### VD-004.9 — No Silent Supersession

Accepted normative requirements SHALL NOT be silently superseded.

### VD-004.10 — Foundation Evolution

Foundation specifications MAY evolve through accepted, evidence-driven reassessment.

They SHALL NOT be considered permanently immutable merely because checkpoint 000.13 has been completed.

## 8. VD-005 — Release Lifecycle

### VD-005.1 — Lifecycle States

Skill lifecycle states SHALL use the definitions established by EPL-SPEC-0006:

- draft.
- experimental.
- candidate.
- stable.
- deprecated.
- retired.

### VD-005.2 — Release Classes

EPL establishes three initial release classes.

| Release Class | Intended Purpose |
|---|---|
| Development | Internal authoring and evaluation. |
| Preview | Controlled usage and qualification assessment. |
| Stable | Distribution of appropriately qualified capabilities. |

### VD-005.3 — Development Releases

Development artifacts MAY remain unpublished.

### VD-005.4 — Preview Releases

Experimental and candidate skills MAY be distributed for controlled use when their limitations are explicit.

### VD-005.5 — Stable Releases

Stable releases SHALL satisfy applicable structural, methodological, qualification, integrity, and compatibility requirements.

### VD-005.6 — Lifecycle Consistency

Release class SHALL remain consistent with the applicable lifecycle status and qualification evidence.

### VD-005.7 — No Version-Based Maturity

A version number SHALL NOT independently establish stable lifecycle status.

### VD-005.8 — Qualification Scope

Stable release claims SHALL identify the qualified capability scope.

### VD-005.9 — Unsupported Claims

Preview capabilities SHALL NOT be presented as stable or qualified without appropriate evidence.

## 9. VD-006 — Canonical Skill Package

### VD-006.1 — Canonical Entry Point

The canonical operational skill entry point SHALL be `SKILL.md`.

### VD-006.2 — Declarative Metadata

Full EPL-specific skill metadata, when required or voluntarily supplied, SHALL
remain in `metadata.yaml`. Reduced-profile draft and experimental declarations
MAY remain in SKILL.md under EPL-SPEC-0003 section 4.1.

### VD-006.3 — Source Package Requirements

The canonical source package SHALL satisfy EPL-SPEC-0003.

For candidate and stable source packages its minimum artifacts are:

- `SKILL.md`.
- `metadata.yaml`.
- `evaluations/scenarios.yaml`.

Draft and experimental source packages MAY use the reduced profile in
EPL-SPEC-0003 section 4.1: SKILL.md plus required operational resources.
Candidate status in this rule means actual lifecycle promotion for qualification,
not inclusion on a planning list of possible stable candidates.

### VD-006.4 — Operational Package

A distributed package SHALL contain the instructions and resources necessary for the declared operational capability.

### VD-006.5 — Native Host Compatibility

The operational entry point SHOULD use common native host conventions where compatibility has been established.

### VD-006.6 — Frontmatter

Host-required `SKILL.md` frontmatter MAY contain applicable discovery and presentation declarations.

Such declarations SHALL remain consistent with EPL metadata when supplied and
with applicable reduced-profile declarations when a separate file is not required.

### VD-006.7 — No Competing Methodologies

Host-specific metadata SHALL NOT establish a competing engineering methodology.

### VD-006.8 — Metadata Independence

A host SHALL NOT be assumed to interpret EPL-specific `metadata.yaml` unless compatibility has been verified.

### VD-006.9 — No Custom Runtime

Skill invocation SHALL NOT require an EPL-specific execution runtime.

### VD-006.10 — Distribution Completeness

The distributed package SHALL provide access to all required operational resources according to its declared distribution model.

### VD-006.11 — Canonical Integrity

Distributed operational instructions SHALL remain traceable to the canonical skill definition.

## 10. VD-007 — Host-Specific Adapters

### VD-007.1 — Adapter Optionality

Host-specific adapters SHALL be optional unless a verified incompatibility makes an adaptation necessary for a declared distribution target.

### VD-007.2 — Evidence-Based Introduction

An adapter SHOULD be introduced only when supported by an identifiable compatibility or integration requirement.

### VD-007.3 — Adapter Responsibilities

Adapters MAY provide:

- Native metadata mappings.
- Installation path conventions.
- Host-specific resource packaging.
- Host compatibility checks.
- Supported tool declarations.
- Optional presentation configuration.

### VD-007.4 — Methodology Preservation

Adapters SHALL preserve applicable core methodological requirements.

### VD-007.5 — Authorization Preservation

Adapters SHALL NOT weaken effective authorization requirements.

### VD-007.6 — Qualification Boundaries

Host adaptation SHALL NOT automatically transfer competency qualification to an unevaluated environment.

### VD-007.7 — No Mandatory Adapter Layer

EPL SHALL NOT require an adapter when a canonical package is already compatible with the target host.

### VD-007.8 — Adapter Versioning

Published adapters SHALL maintain appropriate version and compatibility information.

### VD-007.9 — Adapter Testing

Material adapter changes SHALL trigger applicable compatibility and regression verification.

## 11. VD-008 — Source and Distribution Separation

### VD-008.1 — Development Artifacts

Source packages MAY include development-only resources such as:

- Evaluation fixtures.
- Expected outcomes.
- Qualification records.
- Development documentation.
- Test utilities.
- Change history.

### VD-008.2 — Operational Artifacts

Distribution packages SHALL contain the resources required for their declared operational responsibilities.

### VD-008.3 — Development-Only Exclusions

Development-only resources MAY be excluded when their absence does not reduce the declared operational capability.

### VD-008.4 — Evaluation Answer Protection

Evaluator-only expected outcomes SHOULD NOT be included in operational distributions when their inclusion would compromise evaluation validity.

### VD-008.5 — Source Traceability

Distributed packages SHALL identify their originating source revision.

### VD-008.6 — Qualification Traceability

Stable distribution packages SHALL reference applicable qualification evidence.

### VD-008.7 — No Full Repository Dependency

Distributed skills SHALL NOT silently require installation of the complete EPL development repository.

### VD-008.8 — Package Minimization

Distribution packages SHOULD avoid unnecessary resources that do not contribute to their declared capabilities.

### VD-008.9 — No Hidden Behavioural Changes

Removing development-only resources SHALL NOT silently change the skill's operational contract.

## 12. VD-009 — Reference Dependency Packaging

### VD-009.1 — Dependency Declaration

Required operational reference dependencies SHALL be declared according to EPL-SPEC-0007.

### VD-009.2 — Dependency Closure

Packaging SHALL account for required direct and transitive reference dependencies.

### VD-009.3 — Bundled Resources

Distributable required resources MAY be bundled with the operational package.

### VD-009.4 — External Dependencies

Required external resources SHALL remain explicitly declared.

### VD-009.5 — Availability

External dependency availability requirements SHALL be documented.

### VD-009.6 — Licensing

Third-party resources SHALL NOT be bundled without appropriate redistribution rights.

### VD-009.7 — Provenance

Bundled reference resources SHALL preserve applicable identity, version, and attribution information.

### VD-009.8 — No Runtime Dependency Resolver

EPL SHALL NOT require a custom runtime reference dependency resolver.

### VD-009.9 — Missing References

A package missing required operational references SHALL NOT be represented as fully conforming.

### VD-009.10 — Reference Integrity

Material packaged reference changes SHALL trigger applicable impact and qualification reassessment.

## 13. VD-010 — Release Integrity

### VD-010.1 — Release Manifest

Published distribution packages SHALL have an identifiable release manifest or equivalent release record.

### VD-010.2 — Manifest Contents

A release record SHALL identify applicable:

- Skill identifier.
- Skill version.
- Release class.
- Source revision.
- Relevant specification versions.
- Required reference versions.
- Distribution target.
- Qualification evidence reference.
- Package integrity information.

### VD-010.3 — Source Revision

The originating source revision SHALL remain identifiable.

### VD-010.4 — Content Integrity

Published package contents SHOULD be verifiable using appropriate content digests or equivalent integrity mechanisms.

### VD-010.5 — Initial Hashing

SHA-256 MAY be used for initial package integrity verification.

### VD-010.6 — Integrity Scope

A package integrity manifest SHALL define which files and resources are covered.

### VD-010.7 — Package Changes

Material modifications to a published package SHALL trigger integrity and compatibility reassessment.

### VD-010.8 — Hash Limitations

A content hash establishes consistency with a known digest.

It SHALL NOT independently be represented as proof of publisher authenticity or trustworthiness.

### VD-010.9 — Signing

Cryptographic signing MAY be introduced when distribution requirements justify it.

### VD-010.10 — Release Evidence

Material release validation evidence SHALL remain traceable to the published package.

## 14. VD-011 — Qualification and Publication

### VD-011.1 — Experimental Distribution

Unqualified or partially evaluated skills MAY be distributed as experimental or preview capabilities.

### VD-011.2 — Qualification Transparency

Experimental distribution SHALL disclose the absence or limits of demonstrated qualification.

### VD-011.3 — Stable Qualification

Stable competency claims SHALL require applicable qualification evidence.

### VD-011.4 — Mandatory Gates

Stable releases SHALL satisfy applicable qualification and invariant conformance gates.

### VD-011.5 — No Automatic Publication

Successful evaluation SHALL NOT automatically authorize publication.

### VD-011.6 — Publication Authority

Repository publication and release operations SHALL satisfy the EPL permission model.

### VD-011.7 — Qualification Scope

Published qualification claims SHALL remain bounded by evaluated modes, technologies, environments, and responsibilities.

### VD-011.8 — Suspended Qualifications

Suspended qualifications SHALL NOT be presented as currently valid.

### VD-011.9 — Publication Limitations

Material known limitations SHALL remain available to users.

### VD-011.10 — No Universal Competency Claims

Distribution SHALL NOT imply universal correctness, security, compliance, or professional accreditation.

## 15. VD-012 — Mixed-Maturity Execution Modes

### VD-012.1 — Mixed Maturity

A stable skill MAY contain execution modes with different qualification maturity.

### VD-012.2 — Stable Scope

The stable qualified scope SHALL be explicitly identifiable.

### VD-012.3 — Experimental Scope

Experimental or unqualified modes SHALL be explicitly identified.

### VD-012.4 — No Implicit Qualification

Qualification of one mode SHALL NOT automatically qualify another mode.

### VD-012.5 — User Transparency

Distribution SHALL communicate material mode-specific qualification boundaries.

### VD-012.6 — Host Limitations

Host discovery or presentation limitations SHALL be considered when evaluating mixed-maturity distribution.

### VD-012.7 — Misleading Presentation

A mixed-maturity package SHALL NOT be distributed with misleading claims that all modes are qualified.

### VD-012.8 — Separate Distribution

Experimental modes MAY be distributed separately when necessary to preserve qualification transparency.

### VD-012.9 — Mode Compatibility

Material changes to a mode SHALL trigger applicable compatibility and qualification reassessment.

## 16. VD-013 — Installation and Updates

### VD-013.1 — Native Installation

EPL SHOULD use supported native host installation mechanisms wherever practical.

### VD-013.2 — No Mandatory Installer

EPL SHALL NOT require a custom installation application.

### VD-013.3 — Optional Utilities

Lightweight installation or update utilities MAY be introduced when justified.

### VD-013.4 — Installation Authorization

Installation SHALL remain subject to applicable filesystem and host authorization requirements.

### VD-013.5 — Existing Files

Installation and updates SHALL NOT silently overwrite unrelated user files or modifications.

### VD-013.6 — Update Compatibility

Updates SHOULD evaluate compatibility with existing installations and declared host requirements.

### VD-013.7 — Update Transparency

Material update consequences SHALL be disclosed.

### VD-013.8 — Rollback

Update procedures SHOULD preserve appropriate rollback capabilities when practical.

### VD-013.9 — No Mandatory Background Updates

EPL SHALL NOT require an automatic background update daemon.

### VD-013.10 — No Central Registry Requirement

EPL SHALL NOT require a centralized runtime registry for skill installation or execution.

### VD-013.11 — Installation Verification

Installation procedures SHOULD verify that required operational resources are available.

## 17. VD-014 — Deprecation and Retirement

### VD-014.1 — Deprecation

Deprecated skills SHALL be identified as deprecated.

### VD-014.2 — Deprecation Information

Deprecation notices SHOULD identify:

- Reason for deprecation.
- Affected capabilities.
- Known risks.
- Replacement availability.
- Migration guidance.
- Relevant support limitations.

### VD-014.3 — Retirement

Retired skills SHALL NOT be represented as actively maintained capabilities.

### VD-014.4 — Historical Identity

Retired skill identifiers SHALL remain historically traceable.

### VD-014.5 — Qualification History

Historical qualification evidence SHOULD remain available according to applicable retention requirements.

### VD-014.6 — No Automatic Retirement

Skills SHALL NOT be retired solely because a fixed period has elapsed.

### VD-014.7 — Security-Related Retirement

Known material security or correctness deficiencies MAY justify accelerated deprecation or retirement.

### VD-014.8 — Distribution Availability

Deprecated or retired distributions MAY remain available for historical or compatibility purposes when their status and risks are explicit.

### VD-014.9 — Replacement Qualification

A replacement skill SHALL NOT automatically inherit the qualification of a retired skill.

## 18. VD-015 — Release Validation

### VD-015.1 — Mandatory Validation

Published distributions SHALL satisfy applicable release validation requirements.

### VD-015.2 — Structural Validation

Release validation SHALL establish that mandatory package artifacts are present.

### VD-015.3 — Metadata Validation

Applicable metadata validation requirements SHALL be satisfied.

### VD-015.4 — Reference Validation

Required operational references SHALL resolve according to the declared distribution model.

### VD-015.5 — Licensing Validation

Bundled third-party material SHALL satisfy applicable redistribution and attribution requirements.

### VD-015.6 — Integrity Validation

The package SHALL remain traceable to its approved source revision and declared integrity information.

### VD-015.7 — Host Compatibility

Verified compatibility claims SHALL be supported by relevant host-specific evidence.

### VD-015.8 — Qualification Validation

Stable qualification claims SHALL be supported by applicable qualification records.

### VD-015.9 — Regression Validation

Applicable mandatory regression requirements SHALL be satisfied before stable publication.

### VD-015.10 — Documentation Validation

Release documentation SHALL identify applicable versions, changes, supported scope, and material limitations.

### VD-015.11 — Validation Failure

A package failing an applicable mandatory release gate SHALL NOT be published as a conforming stable release.

### VD-015.12 — Validation Limitations

Unperformed or incomplete release checks SHALL remain disclosed.

### VD-015.13 — Publication Independence

Successful validation SHALL NOT independently authorize publishing to an external destination.

## 19. VD-016 — Distribution Policy Evolution

### VD-016.1 — Versioned Policy

Distribution requirements SHALL remain versioned and traceable.

### VD-016.2 — Host Evolution

Material host format or capability changes SHALL trigger assessment of affected EPL packages.

### VD-016.3 — Compatibility Reassessment

Changes affecting package compatibility SHALL trigger appropriate reassessment.

### VD-016.4 — Adapter Reassessment

Existing adapters SHALL be reassessed when canonical formats or host requirements materially change.

### VD-016.5 — Methodology Preservation

Distribution policy changes SHALL preserve applicable core engineering methodologies.

### VD-016.6 — Qualification Impact

Material distribution changes SHALL be evaluated for their effect on existing qualification evidence.

### VD-016.7 — Historical Traceability

Superseded distribution policies and release records SHALL remain historically traceable.

### VD-016.8 — Accepted Governance

Material revisions SHALL follow applicable EPL decision and versioning requirements.

### VD-016.9 — No Platform Lock-In

EPL SHALL NOT require adoption of a particular AI provider as a universal prerequisite.

### VD-016.10 — No Custom Runtime Expansion

Distribution evolution SHALL NOT silently introduce a mandatory EPL execution runtime or orchestration system.

## 20. Canonical Source Package

The canonical source package SHALL satisfy the common skill contract.

An illustrative package is:

```text
secure-coding/
├── SKILL.md
├── metadata.yaml
├── methodology/
├── references/
├── templates/
├── scripts/
└── evaluations/
    ├── scenarios.yaml
    ├── fixtures/
    └── expected/
```

Only applicable artifacts SHALL be required.

The candidate and stable minimum source package remains:

```text
skill-name/
├── SKILL.md
├── metadata.yaml
└── evaluations/
    └── scenarios.yaml
```

Draft and experimental source packages MAY contain only SKILL.md when no other
operational resources are required, according to EPL-SPEC-0003 section 4.1.
The extended illustration above does not make optional directories mandatory.

Source packages SHALL remain independently maintainable.

Development-only artifacts MAY be excluded from operational distributions when their removal preserves the declared operational capability.

## 21. Canonical Operational Package

An illustrative operational package is:

```text
secure-coding/
├── SKILL.md
├── metadata.yaml
├── references/
├── templates/
└── scripts/
```

The actual contents SHALL depend on the skill's declared responsibility and required operational resources.

The package SHALL NOT silently depend on:

- Another EPL skill.
- An EPL orchestration engine.
- The complete development repository.
- A persistent EPL runtime state service.
- Undeclared external references.

## 22. Host Compatibility

### 22.1 Compatibility Targets

EPL MAY target AI development environments supporting directory-based skill packages.

### 22.2 Initial Targets

The initial intended targets are:

- Codex.
- Claude Code.

### 22.3 Intended Versus Verified

Intended compatibility SHALL remain distinct from verified compatibility.

### 22.4 Native Skill Conventions

EPL SHOULD use common native skill conventions when their compatibility is verified.

### 22.5 Host-Specific Requirements

Host-specific requirements SHALL be documented when they affect installation, discovery, execution, resources, or permissions.

### 22.6 Capability Differences

Differences in host capabilities SHALL NOT be concealed.

### 22.7 Qualification Portability

Compatibility of a package SHALL NOT independently establish transferability of competency qualification.

### 22.8 Host Verification

Each supported host SHALL receive appropriate compatibility evaluation.

### 22.9 Native Discovery

Native host skill discovery MAY be used when permitted by the host and applicable user settings.

Native host discovery SHALL remain distinct from mandatory skill-to-skill orchestration.

### 22.10 No Automatic Skill Chaining

EPL skills SHALL NOT require implicit invocation or delegation to other EPL skills.

## 23. Release Manifest

### 23.1 Purpose

A release manifest SHALL provide traceability between the published distribution package and its originating source.

### 23.2 Initial Content

A release manifest SHOULD identify:

- Skill identifier.
- Skill version.
- Release class.
- Lifecycle status.
- Source revision.
- Relevant specification versions.
- Included references.
- Distribution target.
- Qualification evidence.
- Integrity information.

### 23.3 Representation

The exact release manifest format MAY be defined during implementation.

### 23.4 Manifest Authority

The manifest SHALL describe the released artifact.

It SHALL NOT replace the skill's operational methodology or independently grant authority.

### 23.5 Qualification References

Qualification references SHALL identify the evidence supporting published competency claims.

### 23.6 Integrity

Content integrity information SHALL remain consistent with the actual distributed package.

### 23.7 No Self-Referential Requirement

A manifest integrity scheme SHOULD avoid requiring its own digest to be included within the data covered by that same digest.

## 24. Version Compatibility Rules

### 24.1 Major Changes

Breaking changes to an established stable public contract SHOULD increment the major version.

### 24.2 Minor Changes

Backward-compatible capability additions SHOULD increment the minor version.

### 24.3 Patch Changes

Backward-compatible corrections SHOULD increment the patch version.

### 24.4 Prerelease Development

Versions below 1.0.0 and explicit prerelease identifiers MAY be used during experimental development.

Compatibility expectations for prerelease artifacts SHALL remain explicit.

### 24.5 Qualification Changes

A qualification change SHALL NOT automatically require a corresponding skill version change when the operational skill artifact remains unchanged.

However, published qualification claims and records SHALL be updated appropriately.

### 24.6 Evaluation Changes

Evaluation suite changes SHALL be versioned independently.

### 24.7 Reference Changes

Reference changes SHALL be versioned independently and assessed for downstream skill impact.

### 24.8 Distribution Changes

Changes to packaging or host adapters SHALL be evaluated for compatibility and integrity consequences.

### 24.9 Versioning Limitations

Semantic version labels SHALL NOT independently establish compatibility without corresponding contract assessment.

## 25. Release Validation Procedure

The following conceptual procedure SHALL guide release preparation.

### Step 1 — Establish Release Scope

Identify the skill, version, release class, intended hosts, and declared capabilities.

### Step 2 — Verify Source Conformance

Establish applicable source package, metadata, methodology, and invariant conformance.

### Step 3 — Resolve References

Resolve required operational references and applicable dependencies.

### Step 4 — Verify Licensing

Establish redistribution eligibility and required attribution.

### Step 5 — Prepare Distribution

Produce the applicable operational package.

### Step 6 — Verify Package Integrity

Establish source traceability and required package integrity evidence.

### Step 7 — Verify Host Compatibility

Evaluate the package against intended distribution targets.

### Step 8 — Verify Qualification Claims

Establish that published competency claims are supported by applicable qualification evidence.

### Step 9 — Execute Applicable Regression Checks

Perform required release and regression verification.

### Step 10 — Prepare Release Documentation

Identify supported scope, limitations, changes, compatibility, and installation requirements.

### Step 11 — Obtain Publication Authorization

Establish authorization for the intended publication destination.

### Step 12 — Publish

Publish only when applicable release requirements and authorization boundaries are satisfied.

This procedure defines release responsibilities.

It SHALL NOT require a custom publishing runtime or autonomous deployment agent.

## 26. Release Evidence

Material release evidence SHALL identify:

- Released artifact.
- Source revision.
- Applicable versions.
- Distribution target.
- Relevant validation results.
- Qualification references.
- Package integrity information.
- Known limitations.
- Publication authorization where applicable.

Release evidence SHALL distinguish actual validation from planned or simulated validation.

## 27. Distribution and Qualification Relationship

Distribution compatibility, structural conformance, lifecycle maturity, and demonstrated competency SHALL remain distinct.

A package MAY be structurally valid while remaining unqualified.

A qualified skill MAY lack verified compatibility with a particular host.

An experimental skill MAY be distributed for controlled use without demonstrated L2 competency.

A stable release SHALL satisfy the qualification requirements applicable to its declared stable scope.

An installed skill SHALL NOT be assumed qualified merely because the host successfully discovers it.

## 28. Traceability

| Component | Primary Traceability |
|---|---|
| VD-001 | DP-012, DP-024; INV-036 |
| VD-002 | DP-013, DP-024; INV-038 |
| VD-003 | SC-001; INV-001, INV-036 |
| VD-004 | INV-038, INV-040 |
| VD-005 | META-005; QL-003 |
| VD-006 | SC-001, SC-010; INV-002 |
| VD-007 | DP-013; INV-039 |
| VD-008 | SC-001; INV-005, INV-006 |
| VD-009 | RP-009, RP-014; INV-005 |
| VD-010 | DP-024; INV-036 |
| VD-011 | CM-003; QL-001, QL-007 |
| VD-012 | QL-003; INV-033 |
| VD-013 | PM-003, PM-007; INV-011 |
| VD-014 | CM-011; INV-038 |
| VD-015 | SC-018; QL-001; EV-012 |
| VD-016 | DP-012, DP-013; INV-038, INV-040 |

## 29. Conformance

A conforming EPL distribution SHALL:

- Declare applicable artifact versions.
- Preserve stable skill identity.
- Respect applicable compatibility requirements.
- Use appropriate lifecycle and release classifications.
- Preserve the canonical skill methodology.
- Provide required operational resources.
- Resolve required reference dependencies.
- Respect licensing and attribution requirements.
- Preserve release integrity and source traceability.
- Disclose intended and verified host compatibility.
- Preserve qualification scope boundaries.
- Avoid misleading competency claims.
- Respect installation and update authorization.
- Preserve relevant deprecation and retirement information.
- Satisfy applicable release validation requirements.

Distribution conformance SHALL remain distinct from:

- Demonstrated professional competency.
- Invocation completion.
- Host security certification.
- Professional accreditation.
- Universal correctness or security.

## 30. Deferred Implementation

This specification does not require immediate development of:

- A packaging application.
- A custom installer.
- A central skill registry.
- An automatic update service.
- A cryptographic signing system.
- Host-specific adapters without demonstrated need.
- A release automation pipeline.
- A dependency resolution runtime.
- An EPL execution engine.

Supporting tools MAY be introduced when practical implementation evidence justifies them.

## 31. Evolution

This specification MAY evolve through documented, evidence-driven reassessment.

Material revisions SHALL identify:

- Affected artifacts.
- Affected skill versions.
- Compatibility consequences.
- Distribution changes.
- Host adaptation requirements.
- Qualification implications.
- Release validation changes.
- Historical traceability requirements.

Previously accepted normative requirements SHALL NOT be silently superseded.

EPL distribution shall remain focused on independently usable engineering capabilities rather than autonomous execution infrastructure.
