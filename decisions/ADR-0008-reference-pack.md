# ADR-0008 — Reference Pack Architecture

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.7 — Reference Pack Specification

## Context

The Engineering Practice Library requires a reusable
technical knowledge architecture supporting multiple
independently invocable skills.

Skills may share professional methodologies,
language-specific guidance, framework knowledge,
tooling documentation, and technical standards.

Duplicating this knowledge across skills would
increase maintenance costs and inconsistency.

However, requiring distributed skills to access
a central runtime reference service would violate
EPL's standalone execution requirements.

A reference architecture is therefore required
that separates central maintenance from
independent operational distribution.

## Decisions

### D-001 — Reference Ownership

Shared references SHALL be centrally maintained
where practical.

Distributed skills SHALL remain independently
usable without requiring the development repository.

Accepted option: C.

### D-002 — Reference Classification

References SHALL support multiple descriptive
classification dimensions.

Each reference SHALL maintain one canonical identity.

Accepted option: C.

### D-003 — Reference Identity

EPL-maintained references SHALL possess stable,
readable identifiers independent of filesystem
location.

External source identity SHALL remain distinct
from EPL reference identity.

Accepted option: C.

### D-004 — Reference Granularity

References SHOULD cover coherent, bounded
technical subjects.

Excessive aggregation and unnecessary
fragmentation SHOULD be avoided.

Accepted option: C.

### D-005 — Reference Content

References SHALL provide structured technical
knowledge with provenance, applicability,
and material limitations.

Accepted option: C.

### D-006 — Source Authority

Supporting sources SHALL be evaluated according
to authority, relevance, currency, and verifiability.

Source selection SHALL remain contextual to
the technical proposition being supported.

Accepted option: C.

### D-007 — Licensing

Third-party licensing and attribution obligations
SHALL be respected.

Public accessibility SHALL NOT independently
establish redistribution rights.

EPL SHOULD prefer original summaries and
authorized links where redistribution rights
are uncertain.

Accepted option: C.

### D-008 — Reference Versioning

EPL references SHALL be independently versioned.

External source versions and applicable technology
versions SHALL remain distinguishable from
EPL reference versions.

Accepted option: C.

### D-009 — Reference Dependencies

Reference dependencies SHALL be explicit
and acyclic.

Required dependencies SHALL be resolved
during development or packaging, or declared
as authorized external dependencies.

Accepted option: C.

### D-010 — Progressive Loading

Skills SHOULD select relevant references
according to the task context and declared
applicability conditions.

Reference loading SHALL NOT require autonomous
agents or orchestration.

Accepted option: C.

### D-011 — External Availability

Unavailable references SHALL be handled
according to their declared requirement
classification.

Material limitations SHALL be disclosed.

Accepted option: C.

### D-012 — Freshness

Reference freshness requirements SHALL reflect
the volatility of their technical subject.

A universal review interval SHALL NOT be required.

Accepted option: C.

### D-013 — Trust Boundaries

References SHALL be treated as technical
information rather than independent sources
of operational authority.

Reference content SHALL NOT override skill
contracts, user authorization, host restrictions,
or global invariants.

Accepted option: C.

### D-014 — Packaging

Required references SHALL be bundled or
otherwise made explicitly available according
to the declared distribution contract.

Distributed skills SHALL remain independently
invocable.

Accepted option: C.

### D-015 — Verification

Reference verification SHALL consider applicable:

- Structural integrity.
- Technical correctness.
- Provenance.
- Applicability.
- Consistency.
- Availability.
- Licensing.
- Freshness.

Accepted option: C.

### D-016 — Change Impact

Material reference changes SHALL trigger
impact assessment of dependent skills
and qualification evidence.

Reassessment SHALL remain proportional
to the consequences of the change.

Accepted option: C.

## Resulting Architecture

The accepted architecture separates:

1. External authoritative sources.
2. EPL-maintained reference packs.
3. Distributed operational references.
4. Skill methodologies consuming references.

Central maintenance SHALL NOT introduce
mandatory runtime coupling.

## Resulting Reference Classifications

The initial classification dimensions are:

- Language.
- Framework.
- Tool.
- Methodology.
- Standard.
- Technology.
- Engineering domain.

A reference MAY belong to multiple dimensions.

## Resulting Identity Convention

EPL reference identifiers SHALL use a stable
readable convention.

Initial format:

    ref.<classification>.<subject>.<topic>

Example:

    ref.language.java.resource-management

Assigned identifiers SHALL remain stable.

## Resulting Dependency Policy

Reference dependencies SHALL be:

- Explicit.
- Traceable.
- Acyclic.
- Resolved or declared before distribution.

Reference dependencies SHALL NOT require
other EPL skills or runtime orchestration.

## Resulting Distribution Policy

Required distributable references MAY be
incorporated into individual skill packages.

External references SHALL remain subject
to availability, authorization, and licensing
requirements.

A distributed skill SHALL NOT silently depend
on the EPL development repository.

## Alternatives Considered

The following alternatives were considered
and rejected:

- Duplicating all reference material per skill.
- Requiring a central runtime reference service.
- Classifying references by language only.
- Using filesystem paths as permanent identities.
- Maintaining one enormous reference per technology.
- Splitting every technical rule into its own file.
- Using unstructured technical notes exclusively.
- Copying external documentation without licensing review.
- Assuming public standards are freely redistributable.
- Tying all reference versions to EPL releases.
- Allowing unrestricted dependency graphs.
- Loading every reference during invocation.
- Automatically substituting unavailable sources.
- Requiring internet verification for every reference.
- Treating external references as operational instructions.
- Requiring installation of the entire reference library.
- Trusting references without verification.
- Updating dependent skills without impact assessment.

These alternatives were rejected because they
would reduce maintainability, portability,
reliability, authorization integrity, or
independent skill usability.

## Consequences

### Positive

- Reduced duplicated technical knowledge.
- More consistent engineering guidance.
- Stable reference identity.
- Independent skill distribution.
- Controlled context consumption.
- Stronger source provenance.
- Explicit licensing boundaries.
- Improved version applicability.
- Traceable reference dependencies.
- Evidence-driven technical updates.
- Reduced runtime complexity.

### Trade-Offs

- Reference metadata requires maintenance.
- Distributed copies must remain traceable.
- Packaging must resolve required dependencies.
- External references may become unavailable.
- Some references require periodic technical review.
- Licensing may prevent bundling certain material.
- Material updates may require skill reassessment.

## Formalization Clarifications

### Source Versus Reference

An external authoritative source is not necessarily
an EPL reference pack.

An EPL-authored interpretation SHALL remain
distinguishable from the original source.

### Reference Dependencies

Dependencies may exist between reference packs.

They SHALL NOT create mandatory dependencies
between EPL skills.

### Reference Freshness

A recent review date does not independently
establish technical correctness.

Freshness requirements depend on the subject
and its expected rate of change.

### Reference Authority

External technical material may inform engineering
decisions but SHALL NOT grant operational permission.

### Packaging Independence

Self-contained distribution does not universally
require offline operation.

However, external dependencies and their
limitations SHALL remain explicit.

### Qualification Impact

Material reference changes SHALL trigger
assessment of affected qualification evidence.

Not every editorial change requires complete
skill requalification.

## Constraints

This decision does not authorize:

- Autonomous reference-selection agents.
- Mandatory skill orchestration.
- Runtime dependency injection between skills.
- A central execution-time reference service.
- Unauthorized external retrieval.
- Redistribution without applicable rights.
- Hidden reference dependencies.
- Unsupported technical authority claims.
- Silent qualification changes.

## Resulting Artifacts

- specification/reference-pack.md

## Deferred Formalization

The following responsibilities remain deferred:

- Exact reference metadata schema.
- Automated dependency validation.
- Reference packaging implementation.
- Host-specific loading behavior.
- Reference verification automation.
- Reference compatibility tooling.
- Qualification reassessment procedures.

## Reassessment

This decision may be superseded through an
explicitly accepted architectural decision
supported by relevant evidence.

Material revisions SHALL preserve reference
identity, dependency traceability, and
affected qualification evidence.