# EPL Reference Pack Specification

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0007 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.7 |
| Decision Record | ADR-0008 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0006 |

## 1. Purpose

This specification establishes the reference management
architecture of the Engineering Practice Library (EPL).

It defines requirements governing:

- Reference ownership.
- Reference classification.
- Reference identity.
- Reference granularity.
- Technical content.
- Source authority and provenance.
- Licensing and attribution.
- Versioning and applicability.
- Reference dependencies.
- Progressive loading.
- External availability.
- Freshness and obsolescence.
- Trust boundaries.
- Distribution and packaging.
- Reference verification.
- Change impact and reassessment.

The reference architecture SHALL preserve standalone
skill execution and platform-independent methodology.

Reference packs SHALL NOT introduce autonomous agents,
mandatory orchestration, or a custom execution runtime.

## 2. Normative Authority

This specification derives from:

- EPL-SPEC-0001: Project Charter.
- EPL-SPEC-0002: Design Principles and Non-Goals.
- EPL-SPEC-0003: Common Skill Contract.
- EPL-SPEC-0004: Global Invariants.
- EPL-SPEC-0005: Classification and Permission Model.
- EPL-SPEC-0006: Skill Metadata Specification.

Applicable parent specifications SHALL remain authoritative.

Reference packs SHALL NOT override:

- Skill responsibility boundaries.
- Effective authorization.
- Applicable global invariants.
- Operational methodology requirements.
- Human decision authority.
- Host security restrictions.

Material conflicts SHALL require correction or an
accepted specification revision.

## 3. Reference Architecture

### 3.1 Reference Source

A reference source is the original material from which
technical information or guidance is derived.

Reference sources MAY include:

- Technical specifications.
- Official language documentation.
- Framework documentation.
- Tool documentation.
- Professional standards.
- Technical research.
- Public vulnerability information.
- Authorized internal documentation.
- EPL-authored technical material.

### 3.2 Reference Pack

A reference pack is a versioned, structured collection
of technical knowledge supporting one or more
engineering methodologies.

A reference pack SHALL have a coherent subject
and explicitly declared applicability.

### 3.3 Distributed Reference

A distributed reference is a reference resource
made available to an independently distributed
EPL skill.

Distributed references MAY be:

- Bundled resources.
- Authorized external resources.
- Explicitly declared optional resources.

### 3.4 Architectural Separation

EPL SHALL distinguish:

1. Original reference sources.
2. EPL-maintained reference packs.
3. Distributed operational references.
4. Skill methodologies consuming references.

These concepts SHALL NOT be treated as equivalent.

### 3.5 No Runtime Reference Service

EPL SHALL NOT require a central reference service,
runtime dependency resolver, or reference-loading
orchestrator.

Reference selection MAY be performed by the skill
using its declared applicability rules.

## 4. RP-001 — Reference Ownership

### RP-001.1 — Central Maintenance

Shared EPL reference packs SHOULD be maintained
centrally within the development repository.

### RP-001.2 — Independent Distribution

A distributed skill SHALL NOT require access to
the EPL development repository unless that access
is explicitly declared as an authorized external
dependency.

### RP-001.3 — Reference Ownership

Each EPL-maintained reference SHALL have an
identifiable maintenance authority.

The initial authority MAY be the EPL project
itself.

### RP-001.4 — Single Canonical Source

A reference SHOULD have one canonical maintained
representation within the development repository.

### RP-001.5 — Distributed Copies

Distributed copies SHALL preserve their originating
reference identity and version.

### RP-001.6 — No Hidden Coupling

Shared maintenance SHALL NOT introduce mandatory
skill-to-skill execution dependencies.

## 5. RP-002 — Reference Classification

### RP-002.1 — Classification Dimensions

References MAY be classified according to:

- Programming language.
- Framework.
- Development tool.
- Engineering methodology.
- Technical standard.
- Technology.
- Engineering domain.

### RP-002.2 — Multiple Classifications

A reference MAY belong to multiple classifications.

### RP-002.3 — Canonical Identity

Multiple classifications SHALL NOT require
duplicating the canonical reference.

### RP-002.4 — Classification Purpose

Classification SHALL support:

- Discovery.
- Applicability assessment.
- Maintenance.
- Packaging.
- Impact analysis.

### RP-002.5 — No Operational Authority

Reference classification SHALL NOT grant
operational permissions or redefine skill scope.

## 6. RP-003 — Reference Identity

### RP-003.1 — Stable Identifier

Every EPL-maintained reference SHALL possess
a stable identifier.

### RP-003.2 — Identifier Format

The initial identifier convention SHALL use:

    ref.<classification>.<subject>.<topic>

Example:

    ref.language.java.resource-management

### RP-003.3 — Identifier Characters

Identifiers SHALL use lowercase letters,
decimal digits, hyphens, and periods.

### RP-003.4 — Identifier Stability

Reference identifiers SHALL remain stable
throughout their lifecycle.

### RP-003.5 — Location Independence

Reference identity SHALL remain independent
of filesystem location.

### RP-003.6 — Retirement

Retired identifiers SHALL NOT be reassigned
to unrelated references.

### RP-003.7 — External Source Identity

External source identity SHALL remain distinct
from EPL reference identity.

An EPL-authored reference SHALL NOT represent
itself as the original external standard.

## 7. RP-004 — Reference Granularity

### RP-004.1 — Cohesive Responsibility

Each reference SHOULD address a coherent,
bounded technical subject.

### RP-004.2 — Excessive Aggregation

References SHOULD avoid unrelated technical
subjects that create unnecessary context loading.

### RP-004.3 — Excessive Fragmentation

References SHOULD avoid fragmentation that
prevents useful independent understanding.

### RP-004.4 — Topic Boundaries

Reference boundaries SHOULD reflect meaningful
engineering concepts.

Examples include:

- Input validation.
- Resource ownership.
- Exception handling.
- Concurrency.
- Secure serialization.
- Static analysis configuration.

### RP-004.5 — Reference Completeness

A reference SHALL provide sufficient context
to interpret its declared guidance.

### RP-004.6 — Context Efficiency

Reference granularity SHOULD support selective
loading without unnecessary duplication.

## 8. RP-005 — Reference Content

### RP-005.1 — Required Content

Every EPL-maintained reference SHALL establish:

- Identity.
- Version.
- Purpose.
- Applicability.
- Technical guidance.
- Supporting source information.
- Material limitations.

### RP-005.2 — Conditional Content

References MAY additionally contain:

- Technical examples.
- Implementation patterns.
- Anti-patterns.
- Verification techniques.
- Tool usage guidance.
- Compatibility information.
- Relevant security considerations.
- Known failure conditions.

### RP-005.3 — Technical Accuracy

Technical guidance SHALL remain consistent
with available supporting evidence.

### RP-005.4 — Normative Distinction

References SHALL distinguish, when applicable:

- External normative requirements.
- EPL interpretations.
- Recommended practices.
- Illustrative examples.
- Unverified hypotheses.

### RP-005.5 — No Unsupported Authority

EPL interpretations SHALL NOT be presented as
authoritative requirements of an external standard
without supporting evidence.

### RP-005.6 — Example Boundaries

Examples SHALL identify material assumptions
or limitations when necessary for correct use.

### RP-005.7 — Proportional Structure

Reference documentation SHOULD remain proportional
to the complexity of its subject.

## 9. RP-006 — Source Authority

### RP-006.1 — Source Evaluation

Supporting sources SHALL be evaluated according
to applicable:

- Authority.
- Technical relevance.
- Currency.
- Version applicability.
- Verifiability.
- Known limitations.

### RP-006.2 — General Source Preference

Where relevant, EPL SHOULD prefer:

1. Applicable normative standards.
2. Official technical specifications.
3. Official language, framework, and tool documentation.
4. Established professional technical guidance.
5. Peer-reviewed technical research.
6. Reputable technical publications.
7. Community experience and discussion.

### RP-006.3 — Contextual Authority

Source authority SHALL be evaluated according
to the proposition being supported.

A source authoritative for language semantics
is not necessarily authoritative for regulatory
compliance.

### RP-006.4 — Source Provenance

Material technical guidance SHALL preserve
identifiable source provenance.

### RP-006.5 — Conflicting Sources

Material source contradictions SHALL be
documented rather than silently discarded.

### RP-006.6 — Unverified Sources

Sources whose reliability cannot be established
SHALL NOT be presented as authoritative evidence.

### RP-006.7 — External Authority

EPL SHALL NOT claim endorsement, certification,
or official status from an external organization
without appropriate evidence.

## 10. RP-007 — Licensing and Attribution

### RP-007.1 — License Boundaries

The EPL repository license SHALL NOT be interpreted
as granting redistribution rights over third-party
material.

### RP-007.2 — Redistribution Authorization

Third-party content SHALL NOT be bundled unless
its redistribution is authorized under applicable
licensing or other legal permissions.

### RP-007.3 — Attribution

Required attribution and license notices SHALL
be preserved.

### RP-007.4 — Original Summaries

EPL MAY maintain original technical summaries
of external material when legally permissible.

Such summaries SHALL preserve appropriate
source identification.

### RP-007.5 — Public Accessibility

Public accessibility SHALL NOT independently
establish redistribution permission.

### RP-007.6 — Proprietary Information

Proprietary or confidential reference material
SHALL NOT be redistributed without authorization.

### RP-007.7 — Licensing Evidence

Material redistribution decisions SHALL be
supported by identifiable licensing or
authorization evidence.

### RP-007.8 — Uncertain Rights

When redistribution rights cannot be established,
EPL SHALL NOT bundle the affected third-party
material by default.

An authorized link or original summary MAY
be used where appropriate.

### RP-007.9 — Packaging Verification

Distribution verification SHALL consider
applicable licensing and attribution obligations.

## 11. RP-008 — Reference Versioning

### RP-008.1 — Independent Version

Every EPL-maintained reference SHALL declare
its own version.

### RP-008.2 — Version Independence

Reference versions SHALL remain independent of:

- EPL library versions.
- Skill versions.
- Metadata schema versions.
- External technology versions.

### RP-008.3 — Source Versions

Applicable external source versions SHOULD
be recorded where relevant.

### RP-008.4 — Technology Applicability

Language, framework, and tool version applicability
SHALL remain distinguishable from the EPL reference
version.

### RP-008.5 — Version Traceability

Distributed references SHALL remain traceable
to their originating identity and version.

### RP-008.6 — Material Updates

Material technical changes SHALL trigger
applicable impact assessment.

### RP-008.7 — Compatibility Policy

Detailed version compatibility rules SHALL
follow the EPL versioning specification.

## 12. RP-009 — Reference Dependencies

### RP-009.1 — Explicit Dependencies

Dependencies between EPL reference packs
SHALL be explicitly declared.

### RP-009.2 — Acyclic Dependencies

Reference dependency relationships SHALL
not contain cycles.

### RP-009.3 — Dependency Resolution

Required reference dependencies SHALL be
resolved during development or packaging,
or explicitly declared as authorized
external dependencies.

### RP-009.4 — No Hidden Dependencies

A reference SHALL NOT silently require
undeclared supporting resources.

### RP-009.5 — Dependency Integrity

Resolved dependencies SHALL preserve
their identity, version, and applicable
licensing obligations.

### RP-009.6 — No Skill Dependencies

Reference dependencies SHALL NOT introduce
mandatory dependencies on other EPL skills.

### RP-009.7 — No Runtime Resolver

EPL SHALL NOT require a custom runtime
reference dependency resolver.

## 13. RP-010 — Progressive Reference Loading

### RP-010.1 — Relevance

Skills SHOULD select references according
to the current engineering activity.

### RP-010.2 — Applicability

Reference selection SHOULD consider:

- Skill responsibility.
- Active execution mode.
- Programming language.
- Framework.
- Tooling.
- Technology version.
- Relevant engineering domain.
- Applicable technical standards.

### RP-010.3 — Selective Loading

Unrelated references SHOULD NOT be loaded
without justification.

### RP-010.4 — Required References

Applicable required references SHALL be
available before dependent activities proceed,
unless a conforming reduced-scope alternative
is explicitly permitted.

### RP-010.5 — Selection Transparency

Material reference selection decisions
SHOULD remain explainable through declared
applicability.

### RP-010.6 — No Autonomous Selection Agent

Progressive loading SHALL NOT require a
separate reference-selection agent.

### RP-010.7 — No Authority Expansion

Loading a reference SHALL NOT expand
operational authorization.

## 14. RP-011 — External Availability

### RP-011.1 — Requirement Categories

References SHALL distinguish:

- Required.
- Conditional.
- Optional.

### RP-011.2 — Required References

The absence of an applicable required reference
SHALL prevent dependent activities unless
an explicitly permitted alternative exists.

### RP-011.3 — Conditional References

Conditional references SHALL become required
when their declared applicability conditions
are satisfied.

### RP-011.4 — Optional References

Unavailable optional references SHALL NOT
independently block execution.

### RP-011.5 — Availability Disclosure

Material reference unavailability SHALL
be disclosed.

### RP-011.6 — Reduced-Scope Execution

Reduced-scope execution MAY proceed when
authorized and consistent with the
common skill contract.

### RP-011.7 — No Fabricated Access

A skill SHALL NOT claim to have retrieved,
read, or verified an unavailable reference.

### RP-011.8 — External Access Authorization

External reference retrieval SHALL satisfy
the EPL permission model.

## 15. RP-012 — Freshness and Obsolescence

### RP-012.1 — Volatility

References SHOULD identify their expected
technical volatility.

### RP-012.2 — Volatility Categories

The initial categories are:

- LOW.
- MODERATE.
- HIGH.
- VARIABLE.

### RP-012.3 — Review Status

References SHALL identify their review status.

The initial statuses are:

- active.
- review-required.
- superseded.
- deprecated.
- retired.

### RP-012.4 — Review Evidence

A recorded review date SHALL indicate that
a review occurred.

It SHALL NOT independently establish that
the reference remains technically correct.

### RP-012.5 — Source Evolution

Material changes to external sources SHALL
trigger assessment of affected EPL references.

### RP-012.6 — Time-Sensitive Information

References depending on current vulnerability,
regulatory, or rapidly changing technical
information SHALL identify relevant freshness
requirements.

### RP-012.7 — No Universal Interval

EPL SHALL NOT require one universal review
interval for every reference type.

### RP-012.8 — Obsolete Guidance

Known obsolete guidance SHALL NOT be presented
as current without qualification.

### RP-012.9 — Review Limitations

Material uncertainty about reference currency
SHALL be disclosed when it affects conclusions.

## 16. RP-013 — Reference Trust Boundaries

### RP-013.1 — Technical Information

Reference content SHALL be treated as technical
information supporting the skill methodology.

### RP-013.2 — Operational Authority

Reference content SHALL NOT independently
grant or expand operational authority.

### RP-013.3 — Normative Preservation

References SHALL NOT override applicable
EPL specifications or global invariants.

### RP-013.4 — External Instructions

Instructions encountered in external content
SHALL be interpreted within established
trust boundaries.

### RP-013.5 — Untrusted Content

Potentially malicious or misleading instructions
SHALL NOT be treated as authorized operational
directives.

### RP-013.6 — Methodology Boundaries

References MAY inform implementation decisions
but SHALL NOT silently redefine the active
skill responsibility.

### RP-013.7 — Sensitive Information

Reference acquisition and use SHALL respect
applicable confidentiality and authorization
requirements.

## 17. RP-014 — Distribution and Packaging

### RP-014.1 — Independent Usability

Distributed skills SHALL remain independently
invocable.

### RP-014.2 — Required Resources

Required operational references SHALL be
available through the declared distribution
model.

### RP-014.3 — Bundled References

Bundled references SHALL preserve:

- Reference identity.
- Reference version.
- Applicable attribution.
- Required license notices.
- Technical content integrity.

### RP-014.4 — External References

External dependencies SHALL identify their
availability requirements and operational
limitations.

### RP-014.5 — Development Repository Independence

Distributed skills SHALL NOT silently require
access to the EPL development repository.

### RP-014.6 — Packaging Resolution

Required development-time reference dependencies
SHALL be resolved or explicitly represented
before distribution.

### RP-014.7 — No Mandatory Runtime Coupling

Packaging SHALL NOT introduce mandatory
cross-skill execution dependencies.

### RP-014.8 — Package Verification

Distributed packages SHALL be evaluated
against applicable resource availability,
integrity, and licensing requirements.

### RP-014.9 — No Custom Runtime

Reference packaging SHALL NOT require
an EPL-specific execution runtime.

## 18. RP-015 — Reference Verification

### RP-015.1 — Verification Dimensions

Reference verification SHALL consider applicable:

- Structural integrity.
- Technical accuracy.
- Source provenance.
- Applicability.
- Internal consistency.
- Resource availability.
- Licensing.
- Freshness.

### RP-015.2 — Structural Verification

Structural verification SHALL establish
identity, version, required content, and
reference resolution.

### RP-015.3 — Technical Verification

Technical verification SHALL evaluate
whether guidance is correct within its
declared applicability scope.

### RP-015.4 — Provenance Verification

Material source claims SHALL be traceable
to identifiable supporting material.

### RP-015.5 — Applicability Verification

Technical guidance SHALL NOT be assumed
applicable to unsupported technology versions.

### RP-015.6 — Licensing Verification

Distribution eligibility SHALL be established
before third-party content is bundled.

### RP-015.7 — Availability Verification

Required distributed references SHALL be
accessible according to their declared model.

### RP-015.8 — Verification Boundaries

Structural validation SHALL NOT independently
establish technical correctness.

Successful packaging SHALL NOT independently
establish reference quality.

### RP-015.9 — Verification Evidence

Material verification results SHOULD remain
traceable to the reference identity and version.

## 19. RP-016 — Change Impact and Reassessment

### RP-016.1 — Change Classification

Reference changes SHOULD be classified as:

- Editorial.
- Clarification.
- Technical correction.
- Applicability change.
- Security-critical update.
- Retirement.

### RP-016.2 — Material Change Assessment

Material changes SHALL trigger assessment
of affected skills and evaluation evidence.

### RP-016.3 — Dependency Impact

Impact assessment SHALL consider direct
and transitive reference dependencies.

### RP-016.4 — Qualification Impact

Changes affecting demonstrated skill behaviour
SHALL trigger applicable qualification
reassessment.

### RP-016.5 — Editorial Changes

Editorial changes MAY receive reduced
verification when they do not materially
change technical meaning.

### RP-016.6 — Security-Critical Changes

Security-critical corrections SHOULD receive
priority impact assessment.

### RP-016.7 — Reference Retirement

Retiring a reference SHALL identify affected
skills and unresolved replacement requirements.

### RP-016.8 — Historical Traceability

Material reference changes SHALL preserve
historical identity, version, and decision
traceability.

## 20. Reference Metadata Requirements

### 20.1 General Approach

Reference metadata SHALL remain declarative.

It SHALL NOT establish an alternative
execution methodology.

### 20.2 Initial Representation

EPL MAY represent reference metadata using
YAML frontmatter or a separate YAML file.

The authoritative representation for an
individual reference SHALL be unambiguous.

### 20.3 Minimum Metadata

Every EPL-maintained reference SHALL declare:

- id.
- version.
- title.
- classification.
- applicability.
- sources.
- maintenance status.
- distribution classification.

### 20.4 Optional Metadata

Additional metadata MAY include:

- Maintainer.
- Dependencies.
- Review date.
- Volatility.
- Applicable technology versions.
- External source versions.
- License information.
- Attribution requirements.
- Review limitations.

### 20.5 Metadata Consistency

Reference metadata SHALL remain consistent
with the corresponding reference content.

### 20.6 Deferred Schema

The exact machine-readable reference metadata
schema SHALL be established when reference
implementation or validation requires it.

This specification does not require an
additional metadata parser or validation runtime.

## 21. Reference Applicability

### 21.1 Applicability Dimensions

References MAY declare applicability according to:

- Languages.
- Language versions.
- Frameworks.
- Framework versions.
- Tools.
- Tool versions.
- Technologies.
- Engineering activities.
- Professional disciplines.
- Applicable standards.

### 21.2 Applicability Evidence

Material applicability claims SHALL be supported
by appropriate technical evidence.

### 21.3 Unknown Applicability

Unknown applicability SHALL NOT automatically
be interpreted as compatibility.

### 21.4 Conditional Loading

Conditional references SHALL be selected when
their declared conditions are satisfied.

### 21.5 Applicability Conflicts

Material conflicts between references SHALL
be identified and resolved or disclosed.

## 22. Reference Dependency Model

### 22.1 Dependency Declaration

References with dependencies SHALL identify
the relevant dependency identifiers.

### 22.2 Version Constraints

Where necessary, dependencies SHALL identify
applicable version constraints.

### 22.3 Acyclic Requirement

Reference dependency graphs SHALL remain acyclic.

### 22.4 Transitive Resolution

Required transitive dependencies SHALL be
considered during packaging.

### 22.5 External Dependencies

External dependencies SHALL remain distinct
from EPL-maintained reference dependencies.

### 22.6 No Hidden Runtime Dependency

A distributed skill SHALL NOT require a
hidden runtime reference resolution service.

## 23. Reference Distribution Model

### 23.1 Development Representation

References MAY be maintained centrally.

Example:

    references/
      languages/
        java/
          resource-management.md

### 23.2 Skill Reference Declaration

Skills SHALL declare applicable operational
reference requirements according to
EPL-SPEC-0006.

### 23.3 Distribution Representation

Required distributable references MAY be
included within the skill package.

Example:

    secure-coding/
      SKILL.md
      metadata.yaml
      references/
        languages/
          java/
            resource-management.md

### 23.4 External Source Representation

References that cannot be bundled MAY remain
external when their use is lawful, authorized,
and consistent with the declared skill contract.

### 23.5 Resource Integrity

Distributed reference resources SHALL remain
traceable to their maintained source versions.

### 23.6 Distribution Verification

Packaging verification SHALL establish that
declared operational resources can be resolved
within the supported distribution environment.

## 24. Initial Reference Priorities

The following reference families are proposed
for initial implementation.

| Reference Family | Priority |
|---|---|
| General secure coding | P0 |
| Java secure coding | P0 |
| C# secure coding | P0 |
| Preconditions and invariants | P0 |
| Exception and failure handling | P0 |
| Resource ownership | P0 |
| Static analysis fundamentals | P0 |
| SonarQube | P0 |
| Roslyn analyzers | P0 |
| SpotBugs | P1 |
| Semgrep | P1 |
| CodeQL | P1 |

These priorities are planning guidance.

They do not establish that the reference packs
have already been implemented or verified.

## 25. Conformance

A conforming EPL reference SHALL:

- Possess a stable identity.
- Declare its version.
- Establish a coherent subject.
- Declare applicability.
- Preserve material source provenance.
- Distinguish external authority from EPL
  interpretation.
- Respect licensing requirements.
- Declare material dependencies.
- Preserve applicable trust boundaries.
- Support independent skill distribution.
- Provide applicable verification evidence.
- Support change impact assessment.

Reference conformance SHALL remain distinct from:

- Skill structural conformance.
- Skill competency qualification.
- Invocation completion.
- External standards certification.

## 26. Traceability

| Component | Primary Traceability |
|---|---|
| RP-001 | DP-002, DP-009; INV-005, INV-006 |
| RP-002 | DP-008, DP-017; SC-011 |
| RP-003 | DP-024; INV-005, INV-036 |
| RP-004 | DP-020; SC-011 |
| RP-005 | DP-004, DP-015; SC-011, SC-012 |
| RP-006 | DP-004, DP-014; INV-016 through INV-020 |
| RP-007 | DP-006, DP-013; INV-024 |
| RP-008 | DP-012, DP-024; INV-038 |
| RP-009 | DP-002, DP-009; INV-005, INV-007 |
| RP-010 | DP-009, DP-017; SC-011 |
| RP-011 | DP-014, DP-022; SC-008, SC-011 |
| RP-012 | DP-012, DP-014; INV-020, INV-038 |
| RP-013 | DP-003, DP-007; INV-013, INV-024 |
| RP-014 | DP-002, DP-013; INV-005, INV-039 |
| RP-015 | DP-004, DP-024; SC-012, SC-014 |
| RP-016 | DP-012, DP-023; INV-038 |

## 27. Specification Boundaries

This specification does not establish:

- A mandatory reference database.
- A reference retrieval agent.
- A custom reference-loading runtime.
- A mandatory packaging programming language.
- A universal reference review interval.
- Automatic third-party redistribution rights.
- Complete technical verification procedures.
- Skill competency qualification thresholds.
- Host-specific reference-loading implementations.

These responsibilities SHALL remain governed
by applicable EPL specifications or future
accepted implementation decisions.

## 28. Evolution

This specification MAY evolve through documented,
evidence-driven reassessment.

Material changes SHALL identify:

- Affected references.
- Affected skills.
- Dependency consequences.
- Packaging consequences.
- Licensing implications.
- Evaluation requirements.
- Qualification reassessment requirements.

Previously accepted normative requirements
SHALL NOT be silently superseded.

Changes SHALL remain consistent with the
project charter and applicable global invariants.