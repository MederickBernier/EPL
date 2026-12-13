# ADR-0006 — Classification and Permission Model

## Status

Accepted

## Date

2026-12-12

## Checkpoint

000.5 — Classification and Permission Model

## Context

The Engineering Practice Library requires a consistent
method for distinguishing engineering responsibilities
from operational capabilities and authorization.

EPL skills must support meaningful implementation,
analysis, verification, and operational activities
without acquiring unrestricted authority.

The model must preserve human decision ownership,
host restrictions, platform portability, and
independent skill execution.

A custom permission engine or execution runtime
is outside the project scope.

## Decisions

### D-001 — Functional Classification

Skills SHALL use platform-independent functional
classifications.

Multiple classifications MAY be declared when
consistent with a coherent responsibility.

Classification SHALL NOT grant operational permissions.

Accepted option: C.

### D-002 — Operational Capability Taxonomy

EPL SHALL define platform-independent semantic
capability categories.

Capabilities SHALL describe operational effects
rather than specific tools or operating-system
permissions.

Accepted option: C.

### D-003 — Effective Authorization

Effective authorization SHALL be determined by
the intersection of all applicable authorization
boundaries.

A permissive boundary SHALL NOT override a
restrictive applicable boundary.

Accepted option: C.

### D-004 — Default Authorization Posture

Low-risk operations reasonably necessary for an
authorized task MAY proceed without redundant
confirmation.

Consequential operations SHALL require appropriate
authorization.

Accepted option: C.

### D-005 — Authorization Categories

EPL SHALL distinguish:

- IMPLIED.
- EXPLICIT.
- CONFIRMATION_REQUIRED.
- PROHIBITED.

Authorization categories SHALL remain distinct
from capabilities and functional classifications.

Accepted option: C.

### D-006 — Authorization Duration

Authorization SHALL remain bounded by the active
task and established scope.

Authorization SHALL NOT automatically transfer
to unrelated tasks or future invocations.

Accepted option: C.

### D-007 — Filesystem Operations

Filesystem reads, creation, modification, and
deletion SHALL be treated as distinct activities.

Authorization SHALL account for actual resource
boundaries and applicable confidentiality
requirements.

Accepted option: C.

### D-008 — Command Execution

Command authorization SHALL consider purpose,
scope, side effects, and applicable restrictions.

Commands SHALL NOT be considered harmless
solely because of their names.

Accepted option: C.

### D-009 — Network Access

EPL SHALL distinguish network retrieval from
information transfer.

Authorization SHALL account for destination,
information sensitivity, and foreseeable
disclosure consequences.

Accepted option: C.

### D-010 — Repository Operations

EPL SHALL distinguish repository inspection,
local state modification, external publication,
and destructive history operations.

Preparation of an operation SHALL remain
distinct from its execution.

Accepted option: C.

### D-011 — Dependency Installation

Skills SHOULD discover existing tooling
before proposing installation.

Installation and material dependency changes
SHALL require applicable authorization.

Accepted option: C.

### D-012 — Credentials

Sensitive information access SHALL be minimized.

Skills SHOULD use authorized credential mechanisms
and SHALL avoid unnecessary disclosure.

Accepted option: C.

### D-013 — High-Impact Operations

Destructive and high-impact operations SHALL
require consequence assessment and specific
authorization.

Confirmation SHALL be obtained where required
by consequences or applicable policies.

Accepted option: C.

### D-014 — Environment Boundaries

EPL SHALL distinguish local, isolated,
development, test, staging, production,
and unknown environments.

Environment classification SHALL NOT
independently establish authorization.

Accepted option: C.

### D-015 — Authorization Uncertainty

Operations without established authorization
SHALL remain suspended.

Independent authorized activities MAY continue
when appropriate.

Alternative tools SHALL NOT be used to
circumvent authorization restrictions.

Accepted option: C.

### D-016 — Host Enforcement

EPL SHALL define common semantic requirements
while relying on available host enforcement
mechanisms.

Host-specific capabilities and limitations
SHALL remain explicit.

EPL SHALL NOT introduce a custom permission
enforcement runtime.

Accepted option: C.

## Resulting Functional Classifications

- ANALYZE.
- DESIGN.
- IMPLEMENT.
- VERIFY.
- DOCUMENT.
- OPERATE.

## Resulting Operational Capabilities

- filesystem.read.
- filesystem.create.
- filesystem.modify.
- filesystem.delete.
- process.execute.
- network.read.
- network.transfer.
- repository.inspect.
- repository.modify.
- repository.publish.
- service.read.
- service.modify.
- dependency.install.
- configuration.modify.
- credential.use.
- system.modify.

## Resulting Authorization Categories

- IMPLIED.
- EXPLICIT.
- CONFIRMATION_REQUIRED.
- PROHIBITED.

## Resulting Authorization Decision States

- AUTHORIZED.
- DENIED.
- AUTHORIZATION_REQUIRED.
- CONFIRMATION_REQUIRED.
- INDETERMINATE.

## Resulting Environment Categories

- LOCAL.
- ISOLATED.
- DEVELOPMENT.
- TEST.
- STAGING.
- PRODUCTION.
- UNKNOWN.

## Alternatives Considered

The following alternatives were considered
and rejected:

- Single-classification skills.
- Tool-name-specific permission models.
- Authorization based solely on host capability.
- Unrestricted permissions for available tools.
- Mandatory approval for every trivial operation.
- Permanent authorization after initial approval.
- Unrestricted workspace filesystem access.
- Static command-name allowlists.
- Unrestricted network transfers.
- Automatic repository publication.
- Automatic dependency installation.
- Unrestricted credential access.
- Unrestricted destructive operations.
- Assuming unknown environments are disposable.
- Circumventing denied operations through
  alternative execution mechanisms.
- Building a custom EPL permission engine.

These alternatives were rejected because they
would reduce usability, portability, safety,
authorization integrity, or maintainability.

## Consequences

### Positive

- Clear separation of responsibility and authority.
- Portable semantic capability declarations.
- Reduced unnecessary confirmation friction.
- Explicit operation boundaries.
- Stronger protection of sensitive information.
- Better control of consequential operations.
- Preservation of human decision ownership.
- Compatibility with existing host permission systems.

### Trade-Offs

- Authorization may require contextual interpretation.
- Some operations may remain blocked without
  sufficient authorization.
- Host enforcement capabilities may differ.
- Permission metadata will require careful design.
- Some authorization requirements cannot be
  technically enforced through instructions alone.
- Compatibility evaluations must disclose
  host enforcement limitations.

## Formalization Clarifications

### Compound Operations

An operation may require multiple capabilities.

All applicable authorization requirements
must be satisfied.

### Authorization and Confirmation

Explicit authorization may already exist in
the original task request.

Specific confirmation is required only when
the operation, consequences, or applicable
policies require it.

### Network Retrieval

Network retrieval may transmit information
through request parameters, headers, or payloads.

Read-only terminology does not eliminate
information disclosure considerations.

### Repository Publication

Authorization to modify local source files
does not independently authorize external
repository publication.

### Unknown Environments

An unknown environment must not be assumed
to be isolated or disposable.

### Host Enforcement

Skill instructions establish methodological
requirements but do not constitute technical
permission enforcement.

## Constraints

This decision does not authorize:

- Autonomous agents.
- Mandatory skill orchestration.
- Automatic skill chaining.
- Unrestricted tool execution.
- Unauthorized network transfers.
- Autonomous repository publication.
- Unapproved destructive operations.
- Credential disclosure.
- A custom execution or permission runtime.

## Resulting Artifacts

- specification/permission-model.md

## Deferred Formalization

The following responsibilities remain deferred:

- Machine-readable metadata schema.
- Host-specific permission mappings.
- Automated permission validation.
- Skill qualification thresholds.
- Evaluation scoring.
- Distribution compatibility requirements.

## Reassessment

This decision may be superseded through an
explicitly accepted architectural decision
supported by relevant evidence.

Material changes shall preserve traceability
and trigger reassessment of affected
conformance and qualification evidence.