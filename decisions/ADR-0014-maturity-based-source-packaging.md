# ADR-0014 - Maturity-Based Source Packaging

Status: Accepted for the authorized draft/stable packaging reconciliation.
Date: 2026-12-13.
Scope: Source artifact applicability; no skill qualification or publication.

## Context

The user directed creation of 102 single-file skill drafts and subsequently
authorized the path to 1.0 and reconciliation of draft versus stable packaging.
The 0.1.0 foundation rules required metadata and evaluation files for every source
package. This made the deliberate prototype convention structurally incompatible
with the documented minimum without establishing any additional assurance.

## Decision

1. Draft and experimental source packages may use SKILL.md alone when no other
   operational resources are required. Keep explicit version, development status,
   responsibility, method, outputs, verification, and essential constraints.
2. Candidate and stable source packages retain metadata.yaml and
   evaluations/scenarios.yaml. Their detailed simplification is separate work,
   informed by evaluation pilots rather than speculative schema expansion.
3. A list of possible stable candidates does not promote lifecycle status.
4. Reduced profile changes artifact presence, not operational authorization,
   evidence integrity, confidentiality, independent invocation, or truthful claims.
5. Voluntarily supplied full metadata must conform to its declared schema.
   Formal evaluation and qualification evidence requirements still apply to
   claims made about draft or experimental skills.
6. Unique names may be provisional draft identities; assign permanent identifiers
   before candidate qualification. Catalog row numbers are not automatically EPL IDs.
7. Keep structural profile, full contract conformance, host compatibility,
   evaluation, and demonstrated competency as distinct claims.

## Revisions and Compatibility

EPL-SPEC-0003, EPL-SPEC-0006, EPL-SPEC-0011, and EPL-SPEC-0012 advance to document
version 0.2.0. Their permanent document and requirement identifiers remain intact.
ADR-0004, ADR-0007, ADR-0012, and ADR-0013 remain historical records; this decision
supersedes only their unconditional source-artifact applicability where affected.

The full metadata schema remains 0.1.0; this change does not add or remove fields.
Existing complete packages remain valid under unchanged applicable field rules.
Future validators must select maturity profile explicitly instead of assuming
that every package requires the full source structure. Old full-schema validators
must not report reduced packages as full-schema instances.

Operational skill contents, library version, individual skill versions, and
qualification thresholds do not change. No new qualification is established.
No existing qualification evidence has been identified for these 102 drafts.
Any historical evidence must remain tied to its original specification versions.

## Consequences and Remaining Work

No metadata or evaluation stubs need to be generated for all 102 drafts.
Stable preparation still requires real scenarios, results, and qualification.
Single-file presence does not establish full conformance, and other declaration
or methodology gaps remain review work. INV-002 continues to require applicable
package conformance; its statement does not need weakening.

Reference-pack integration, usable evaluation records, metadata proportionality,
permanent ID assignment, skill boundaries, and complete foundation acceptance
remain open. The 1.0 plan must track these separately.

## Verification

Review affected mandatory package clauses, metadata applicability, evaluation
suite requirements, and canonical source descriptions for consistent maturity
selection. Confirm 102 skill contents are unchanged and preserve the zero
qualification claim. Structural inspection does not establish behavioral success.
