# ADR-0013 — Versioning and Distribution Policy

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.12 — Versioning and Distribution Policy

## Context

The Engineering Practice Library requires a consistent approach to versioning, packaging, publication, installation, compatibility, and retirement.

Previous EPL specifications establish:

- Independent skill execution.
- Stable skill identity.
- Declarative metadata.
- Shared reference maintenance.
- Professional methodology requirements.
- Competency qualification.
- Evaluation evidence.
- Host-independent engineering principles.

These requirements must remain valid when skills are distributed through different AI-assisted development environments.

The distribution architecture must avoid unnecessary duplication, incompatible methodologies, mandatory runtime services, and unsupported competency claims.

## Decisions

### D-001 — Artifact Versioning

EPL SHALL use independently versioned artifacts governed by a common semantic versioning policy.

Versioning SHALL reflect applicable compatibility contracts.

Accepted option: C.

### D-002 — Compatibility Semantics

Compatibility SHALL be assessed against structural, behavioural, operational, reference, distribution, and evaluation requirements.

Successful parsing or unchanged filenames SHALL NOT independently establish compatibility.

Accepted option: C.

### D-003 — Skill Versioning

Each skill SHALL maintain its own version.

Skill versions SHALL reflect material capability and contract changes.

Competency SHALL remain independent of version numbers.

Accepted option: C.

### D-004 — Specification Versioning

Normative specifications SHALL be versioned.

Material requirement changes SHALL preserve historical traceability and identify compatibility consequences.

Accepted option: C.

### D-005 — Release Maturity

Release maturity SHALL be represented through explicit lifecycle status and applicable qualification requirements.

Stable qualification SHALL NOT be inferred from a version number.

Accepted option: C.

### D-006 — Canonical Distribution Format

EPL SHALL use a common `SKILL.md` package with EPL-specific metadata and supporting resources.

The canonical engineering methodology SHALL remain platform-independent.

Accepted option: C.

### D-007 — Host Adapters

Host-specific adapters SHALL be introduced only when justified by verified compatibility requirements or useful optional integrations.

Adapters SHALL preserve applicable core methodologies and authorization requirements.

Accepted option: C.

### D-008 — Source and Distribution Separation

Development artifacts SHALL remain distinguishable from operational distribution artifacts.

Distributed packages SHALL contain the resources necessary for their declared capabilities.

Accepted option: C.

### D-009 — Reference Packaging

Required reference dependencies SHALL be resolved during packaging or explicitly declared as authorized external dependencies.

Distribution SHALL NOT require a custom runtime reference resolver.

Accepted option: C.

### D-010 — Release Integrity

Published distributions SHALL preserve source revision traceability and appropriate content integrity evidence.

Release manifests and content hashes MAY support initial integrity requirements.

Accepted option: C.

### D-011 — Qualification and Publication

Experimental skills MAY be distributed with explicit limitations.

Stable competency claims SHALL require applicable qualification evidence.

Successful evaluation SHALL NOT independently authorize publication.

Accepted option: C.

### D-012 — Mixed-Maturity Modes

Stable skills MAY expose experimental execution modes when their qualification boundaries remain explicit.

Experimental modes SHALL NOT be presented as qualified stable capabilities.

Accepted option: C.

### D-013 — Installation and Updates

EPL SHOULD use native host installation mechanisms.

Optional lightweight utilities MAY be introduced when justified.

A mandatory EPL installer or background update service SHALL NOT be required.

Accepted option: C.

### D-014 — Deprecation and Retirement

Deprecation and retirement SHALL follow explicit lifecycle policies.

Historical identity, qualification evidence, and migration considerations SHALL remain traceable where applicable.

Accepted option: C.

### D-015 — Release Validation

Distribution SHALL be validated against applicable structural, metadata, reference, licensing, integrity, compatibility, qualification, and regression requirements.

Accepted option: C.

### D-016 — Distribution Evolution

Distribution requirements SHALL be versioned.

Material changes SHALL trigger compatibility and qualification impact assessment.

EPL SHALL preserve methodology independence from individual AI providers.

Accepted option: C.

## Resulting Versioning Policy

EPL SHALL distinguish independent versions for:

- Library releases.
- Normative specifications.
- Individual skills.
- Metadata schemas.
- Reference packs.
- Evaluation suites.
- Qualification criteria.
- Distribution adapters.
- Distribution packages.

Semantic Versioning SHALL provide the initial versioning convention.

Compatibility SHALL be assessed according to applicable artifact contracts.

## Resulting Release Classes

EPL establishes three initial release classes.

| Class | Purpose |
|---|---|
| Development | Internal authoring and evaluation. |
| Preview | Controlled usage and qualification assessment. |
| Stable | Distribution of qualified stable capabilities. |

Release classes SHALL remain consistent with applicable lifecycle and qualification requirements.

## Resulting Canonical Package

The canonical operational package SHALL use:

- `SKILL.md` as the operational entry point.
- `metadata.yaml` for EPL-specific declarative metadata.
- Required operational references.
- Applicable templates.
- Authorized supporting utilities.

The development source package SHALL additionally include its evaluation specification and any required development artifacts.

## Resulting Host Policy

The initial intended host targets are:

- Codex.
- Claude Code.

Intended compatibility SHALL remain distinct from verified compatibility.

Native host skill conventions SHOULD be used where compatible.

Host-specific adapters SHALL NOT be introduced solely for architectural symmetry.

## Resulting Packaging Policy

Required reference dependencies SHALL be resolved before distribution or explicitly represented through authorized external dependencies.

Distributed skills SHALL remain independently invocable.

The complete EPL development repository SHALL NOT constitute a mandatory operational dependency.

## Resulting Release Integrity Policy

Published packages SHALL remain traceable to their source revisions.

Release manifests or equivalent records SHALL identify relevant versions, dependencies, distribution targets, qualification evidence, and integrity information.

Content hashes MAY establish package consistency.

Hashes SHALL NOT independently be represented as proof of publisher authenticity.

## Resulting Qualification Policy

Stable competency claims SHALL require applicable qualification evidence.

Experimental distribution MAY occur without demonstrated L2 competency when the absence of qualification remains explicit.

Qualification SHALL NOT automatically transfer across unevaluated hosts, models, modes, or technologies.

## Resulting Mixed-Maturity Policy

Stable skills MAY contain experimental execution modes.

The qualified stable scope SHALL remain identifiable.

Host presentation limitations SHALL be considered.

Separate distribution MAY be required when mixed maturity cannot be communicated reliably.

## Resulting Installation Policy

EPL SHOULD use native host installation capabilities.

Installation and updates SHALL preserve applicable authorization boundaries.

User modifications SHALL NOT be silently overwritten.

No mandatory installer, central runtime registry, or background update daemon shall be introduced.

## Resulting Deprecation Policy

Deprecated skills SHALL identify their status and relevant replacement or migration information.

Retired skills SHALL NOT be presented as actively maintained.

Historical identity and material qualification evidence SHALL remain traceable.

## Alternatives Considered

The following alternatives were considered and rejected:

- One version for every repository artifact.
- Unversioned normative specifications.
- Compatibility inferred from filenames.
- Compatibility inferred from valid YAML.
- Skill versions tied directly to EPL releases.
- Lifecycle maturity inferred from version numbers.
- Codex-only distribution.
- Claude-only distribution.
- A custom EPL package execution format.
- Mandatory host-specific adapters.
- Mandatory installation of the complete EPL repository.
- Runtime reference dependency resolution.
- Distribution without source traceability.
- Mandatory cryptographic signing infrastructure from the beginning.
- Stable competency claims without qualification.
- Automatic publication after evaluation.
- Mandatory separation of every execution mode.
- A custom installation application.
- Centralized automatic updates.
- Immediate deletion of deprecated skills.
- Publication based solely on successful packaging.
- Complete library-wide reevaluation after every change.
- Distribution policies tied permanently to one AI provider.

These alternatives were rejected because they would reduce portability, maintainability, qualification integrity, independent usability, or implementation simplicity.

## Consequences

### Positive

- Independent artifact evolution.
- Clear compatibility expectations.
- Stable skill identity.
- Platform-independent methodology.
- Reduced unnecessary adapter development.
- Independently distributable operational packages.
- Centralized reference maintenance.
- Traceable package provenance.
- Qualification-aware stable releases.
- Controlled experimental distribution.
- Explicit mixed-maturity boundaries.
- Native host installation.
- Controlled deprecation and retirement.
- Layered release validation.
- Evidence-driven distribution evolution.

### Trade-Offs

- Independent versions require careful compatibility tracking.
- Published packages require integrity and provenance records.
- Host compatibility must be evaluated.
- Reference packaging must account for transitive dependencies.
- Third-party licensing may restrict bundling.
- Mixed-maturity modes may complicate user-facing presentation.
- Qualification changes may affect published claims.
- Distribution validation requires maintenance.
- Host changes may require adaptation.

## Formalization Clarifications

### Artifact Version Versus Competency

A skill's version identifies its artifact revision.

Competency describes evaluated capability.

Neither property automatically determines the other.

### Source Versus Distribution

The development package may contain evaluation fixtures and other development-only resources.

Operational distributions shall contain the resources required for skill execution.

### Canonical Methodology

One canonical methodology shall remain authoritative.

Host-specific adaptations shall not independently redefine that methodology.

### Native Skill Discovery

Native host skill discovery may be used where supported and authorized.

Native discovery is not equivalent to mandatory skill-to-skill orchestration.

### Mixed-Maturity Modes

A stable skill may expose experimental modes when their status remains explicit.

If host presentation cannot preserve those boundaries, separate distributions may be necessary.

### Release Integrity

A package content hash establishes consistency with the recorded digest.

It does not independently establish publisher authenticity.

### Qualification

Passing evaluation scenarios does not independently authorize publication.

Stable qualification claims remain subject to the designated qualification authority.

### Version Compatibility

Semantic version numbers provide a convention.

Actual compatibility remains subject to applicable contract verification.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory orchestration.
- Automatic skill chaining.
- A custom EPL execution runtime.
- A mandatory installation service.
- Automatic repository publication.
- Unsupported competency claims.
- Unsupported host compatibility claims.
- Unauthorized third-party redistribution.
- Silent methodology changes during packaging.
- Unapproved destructive updates.
- Automatic qualification transfer.
- A mandatory central skill registry.

## Resulting Artifacts

- specification/versioning-distribution.md

## Deferred Implementation

The following remain implementation responsibilities:

- Release manifest serialization.
- Packaging scripts.
- Host-specific compatibility validation.
- Optional installation utilities.
- Package hashing.
- Reference dependency resolution utilities.
- Release validation automation.
- Native host adapter development when necessary.

These capabilities SHALL be introduced when justified by actual reference skill development.

## Reassessment

This decision MAY be superseded through an explicitly accepted architectural decision supported by relevant evidence.

Material changes SHALL preserve historical versioning, compatibility, distribution, and qualification traceability.

Previously accepted normative requirements SHALL NOT be silently superseded.