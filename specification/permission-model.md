# EPL Classification and Permission Model

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0005 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.5 |
| Decision Record | ADR-0006 |
| Parent Specifications | EPL-SPEC-0001 through EPL-SPEC-0004 |

## 1. Purpose

This specification establishes the functional classification
and operational permission model for the Engineering Practice
Library (EPL).

It defines the relationships between:

- Skill responsibilities.
- Execution modes.
- Operational capabilities.
- User authorization.
- Authorized execution scope.
- Environment boundaries.
- Host permissions and enforcement.

The model shall remain independent of specific AI providers,
execution environments, operating systems, and programming
languages.

This specification defines normative expectations rather
than a custom permission enforcement runtime.

## 2. Normative Authority

This specification derives from:

- EPL-SPEC-0001: Project Charter.
- EPL-SPEC-0002: Design Principles and Non-Goals.
- EPL-SPEC-0003: Common Skill Contract.
- EPL-SPEC-0004: Global Invariants.

Applicable parent requirements and global invariants
shall remain authoritative.

This specification shall not weaken or supersede
applicable parent requirements.

Where a conflict exists, the conflicting requirement
shall be corrected or the parent specification shall
be revised through accepted governance.

## 3. Fundamental Distinctions

EPL shall distinguish five independent dimensions.

| Dimension | Question |
|---|---|
| Classification | What engineering responsibility does the skill perform? |
| Execution Mode | How is the skill being used? |
| Capability | What operations can available tools perform? |
| Authorization | Which operations are permitted? |
| Enforcement | Which restrictions are technically enforced? |

The following relationships shall hold:

- Classification does not grant authorization.
- Execution mode does not independently grant authorization.
- Technical capability does not establish permission.
- User authorization does not override applicable host restrictions.
- Host capability does not override EPL normative requirements.
- Instructions do not constitute technical enforcement.

A skill shall evaluate all applicable boundaries before
performing an operation.

## 4. PM-001 — Functional Classification

### PM-001.1 — Classification Categories

EPL establishes six functional classifications.

| Classification | Responsibility |
|---|---|
| ANALYZE | Investigate, inspect, interpret, and establish conclusions. |
| DESIGN | Propose structures, interfaces, contracts, and solutions. |
| IMPLEMENT | Create or modify technical implementations. |
| VERIFY | Evaluate correctness, conformance, and supporting evidence. |
| DOCUMENT | Create or maintain engineering documentation. |
| OPERATE | Perform authorized operational activities. |

### PM-001.2 — Multiple Classifications

A skill MAY declare multiple classifications when
they correspond to its coherent engineering responsibility.

### PM-001.3 — Classification Independence

Functional classification SHALL NOT independently
grant operational permissions.

### PM-001.4 — Responsibility Consistency

Declared classifications SHALL remain consistent with
the skill objective, responsibility boundaries, and
supported execution modes.

### PM-001.5 — Classification Evolution

Material classification changes SHALL be evaluated
against the skill's established responsibility and
qualification scope.

A classification change SHALL NOT silently expand
the skill's authority.

## 5. PM-002 — Operational Capability Taxonomy

### PM-002.1 — Capability Categories

EPL establishes the following semantic operational
capabilities.

| Capability | Description |
|---|---|
| filesystem.read | Read authorized files and directories. |
| filesystem.create | Create new files or directories. |
| filesystem.modify | Modify existing filesystem content. |
| filesystem.delete | Delete files or directories. |
| process.execute | Execute commands, programs, or scripts. |
| network.read | Retrieve information over a network. |
| network.transfer | Transmit information to external destinations. |
| repository.inspect | Inspect repository state and history. |
| repository.modify | Modify repository state, commits, or branches. |
| repository.publish | Publish repository changes externally. |
| service.read | Retrieve information from external services. |
| service.modify | Modify external service state. |
| dependency.install | Install or update tools and dependencies. |
| configuration.modify | Modify application or execution configuration. |
| credential.use | Use authorized credentials. |
| system.modify | Modify operating system or infrastructure state. |

### PM-002.2 — Semantic Classification

Operational capabilities describe the effects
and responsibilities of operations.

They SHALL NOT be interpreted as operating-system
permissions or host-specific tool identifiers.

### PM-002.3 — Compound Operations

An operation MAY require multiple capabilities.

All applicable capabilities SHALL satisfy
their authorization requirements.

### PM-002.4 — Tool Independence

Equivalent operations performed through different
tools SHALL remain subject to equivalent
authorization requirements.

### PM-002.5 — Capability Availability

The availability of a capability SHALL NOT establish
authorization to use it.

### PM-002.6 — Capability Mapping

Platform-specific capability mappings MAY be
established through host adapters.

Such mappings SHALL preserve applicable EPL
requirements.

## 6. PM-003 — Effective Authorization

### PM-003.1 — Authorization Boundaries

Effective authorization SHALL be determined through
the intersection of all applicable boundaries:

1. Declared skill responsibility.
2. Active execution mode.
3. Authorized task scope.
4. User authorization.
5. EPL normative requirements.
6. Host restrictions.
7. Applicable legal and organizational constraints.

### PM-003.2 — Intersection Rule

An operation SHALL be permitted only when all
applicable authorization boundaries permit it.

### PM-003.3 — Restrictive Boundaries

A permissive boundary SHALL NOT override a more
restrictive applicable boundary.

### PM-003.4 — Technical Capability

Technical capability SHALL NOT be treated as
evidence of authorization.

### PM-003.5 — Authorization Evidence

Authorization SHALL be established from relevant
trusted instructions, permissions, or explicitly
authorized context.

### PM-003.6 — Authorization Reassessment

Authorization SHALL be reassessed when an operation
materially changes scope, destination, consequences,
or execution environment.

## 7. PM-004 — Default Authorization Posture

### PM-004.1 — Least Privilege

Skills SHOULD operate using the least privilege
necessary to accomplish the authorized objective.

### PM-004.2 — Implied Authorization

Low-risk operations MAY be considered authorized
when they are reasonably necessary to accomplish
the requested task and remain within its scope.

### PM-004.3 — Consequential Operations

Consequential operations SHALL NOT be authorized
solely through broad task relevance.

### PM-004.4 — Missing Authorization

When required authorization has not been established,
the affected operation SHALL NOT proceed.

### PM-004.5 — Unnecessary Confirmation

Skills SHOULD avoid requesting repeated confirmation
for operations already authorized within the active
task and scope.

### PM-004.6 — Authorization Ambiguity

Material authorization ambiguity SHALL be resolved
before the affected operation proceeds.

## 8. PM-005 — Authorization Categories

### PM-005.1 — Categories

EPL defines four authorization requirement categories.

| Category | Meaning |
|---|---|
| IMPLIED | Low-risk operation reasonably necessary within the authorized task. |
| EXPLICIT | Operation requires clear authorization. |
| CONFIRMATION_REQUIRED | Specific operation requires confirmation due to material consequences. |
| PROHIBITED | Operation violates an applicable boundary or requirement. |

### PM-005.2 — Contextual Classification

Authorization requirements SHALL consider:

- Requested objective.
- Operation scope.
- Affected resources.
- Expected side effects.
- Reversibility.
- Environment.
- Data sensitivity.
- External consequences.

### PM-005.3 — Explicit Authorization

Explicit authorization MAY be established by the
original task request or a subsequent authorized
instruction.

It does not universally require a separate
confirmation for each operation.

### PM-005.4 — Confirmation

Where specific confirmation is required, the
confirmation request SHALL identify the relevant
operation and material consequences.

### PM-005.5 — Prohibited Operations

An operation prohibited by applicable normative
requirements or host restrictions SHALL NOT
become permitted merely through user preference.

### PM-005.6 — Category Independence

Authorization categories SHALL remain distinct
from operational capabilities and functional
classifications.

## 9. PM-006 — Authorization Scope and Duration

### PM-006.1 — Task-Scoped Authorization

Authorization SHALL remain bounded by the
requested task and established execution scope.

### PM-006.2 — Authorization Duration

Authorization SHALL remain applicable only while
the authorized task remains active and its
material boundaries remain unchanged.

Authorization SHALL cease to apply when the task
is completed, revoked, or materially changed.

### PM-006.3 — No Automatic Transfer

Authorization SHALL NOT automatically transfer to:

- Unrelated tasks.
- Future invocations.
- Different repositories.
- Different external services.
- Different environments.
- Additional consequential operations.

### PM-006.4 — Revocation

A revoked authorization SHALL NOT be used to
justify subsequent operations.

### PM-006.5 — Scope Changes

Material scope changes SHALL require authorization
reassessment.

### PM-006.6 — Authorization Documentation

Material authorization decisions SHOULD remain
traceable when necessary for engineering assurance.

## 10. PM-007 — Filesystem Operations

### PM-007.1 — Read Operations

Reading relevant files MAY be implicitly authorized
within the requested investigation scope.

Applicable confidentiality and host restrictions
SHALL remain in effect.

### PM-007.2 — File Creation

Creating files SHALL require authorization
consistent with the requested task.

### PM-007.3 — File Modification

Modifying existing files SHALL require authorization
covering the affected files and intended activity.

### PM-007.4 — File Deletion

Deleting existing files SHALL require explicit
authorization.

Consequential or irreversible deletion SHALL
require specific confirmation when applicable.

### PM-007.5 — Workspace Boundaries

Filesystem operations SHALL remain within the
authorized workspace or explicitly established scope.

### PM-007.6 — Path Resolution

Where relevant and technically possible, filesystem
authorization SHALL consider the resolved target
rather than relying solely on textual paths.

### PM-007.7 — Unrelated Files

Access to unrelated files SHALL NOT be inferred
solely from general workspace availability.

### PM-007.8 — Sensitive Files

Sensitive files SHALL remain subject to applicable
confidentiality and credential-handling requirements.

## 11. PM-008 — Command Execution

### PM-008.1 — Command Authorization

Command execution SHALL require authorization
covering the intended effects of the command.

### PM-008.2 — Side Effects

Commands SHALL be evaluated according to their
known or reasonably foreseeable side effects.

### PM-008.3 — Compound Effects

A command MAY exercise multiple operational
capabilities.

Each applicable capability SHALL satisfy
its authorization requirements.

### PM-008.4 — Existing Project Commands

Existing build, test, and analysis commands MAY be
executed when authorized by the requested objective
and applicable host restrictions.

### PM-008.5 — Untrusted Execution

Execution of unfamiliar or untrusted project code
SHALL account for potential side effects.

A command SHALL NOT be presumed harmless merely
because it is named build, test, lint, or check.

### PM-008.6 — Destructive Commands

Commands capable of destructive or consequential
changes SHALL satisfy PM-013.

### PM-008.7 — Tool Substitution

Alternative tools SHALL NOT be used to circumvent
an authorization denial or host restriction.

## 12. PM-009 — Network Access and Transfer

### PM-009.1 — Network Retrieval

Relevant network retrieval MAY be authorized
within the task scope and applicable host
restrictions.

### PM-009.2 — Information Transfer

External information transfer SHALL require
authorization appropriate to the transmitted
information and destination.

### PM-009.3 — Data Sensitivity

Network operations SHALL consider the sensitivity
of information leaving the execution environment.

### PM-009.4 — Read Operations

A network operation described as read-only
SHALL NOT automatically be considered free
of information disclosure.

Request parameters, headers, and payloads
may transmit information.

### PM-009.5 — Destination Authorization

Authorization SHALL account for the destination
of external information transfers.

### PM-009.6 — Proprietary Information

Proprietary or confidential information SHALL
NOT be transmitted to external services without
applicable authorization.

### PM-009.7 — Credential Transfer

Credentials SHALL NOT be transmitted except
through legitimate, appropriately authorized
credential-handling mechanisms.

## 13. PM-010 — Repository Operations

### PM-010.1 — Repository Inspection

Relevant repository inspection MAY be implicitly
authorized within the task scope.

### PM-010.2 — Local Repository Modification

Operations modifying repository state SHALL
require applicable authorization.

Examples include:

- Branch creation.
- Staging changes.
- Commit creation.
- History modification.
- Repository configuration changes.

### PM-010.3 — Publication

Publishing changes to a remote repository SHALL
require explicit authorization covering the
destination and intended publication.

### PM-010.4 — Pull Requests and Issues

Creating, updating, closing, merging, or deleting
remote issues and pull requests SHALL require
authorization for the corresponding operation.

### PM-010.5 — Destructive History Operations

Destructive history operations SHALL satisfy
the high-impact operation requirements.

### PM-010.6 — Existing User Changes

Skills SHALL NOT silently discard or overwrite
unrelated user changes.

### PM-010.7 — Repository Policy

Applicable repository policies and review
requirements SHALL remain authoritative.

### PM-010.8 — Preparation Versus Execution

Preparing a commit, pull request, or repository
operation SHALL remain distinct from performing it.

## 14. PM-011 — Dependencies and Tool Installation

### PM-011.1 — Tool Discovery

Skills SHOULD inspect available and configured
tooling before proposing additional installations.

### PM-011.2 — Installation Authorization

Installing or updating dependencies and tools
SHALL require applicable authorization.

### PM-011.3 — Installation Consequences

Installation decisions SHALL consider relevant:

- Dependency modifications.
- Build configuration changes.
- Executed installation scripts.
- Network retrieval.
- Persistent system changes.
- Supply-chain implications.

### PM-011.4 — Temporary Versus Persistent Changes

Temporary investigation tooling SHALL remain
distinguishable from permanent project
dependency or configuration changes.

### PM-011.5 — Missing Tools

Unavailable tooling SHALL be disclosed when
its absence materially limits the requested
activity.

### PM-011.6 — Reduced-Scope Alternatives

Skills MAY perform authorized reduced-scope
alternatives when applicable requirements
permit them.

Such alternatives SHALL NOT be represented
as equivalent to unperformed verification.

### PM-011.7 — Dependency Integrity

Installation activities SHALL preserve
applicable security and repository policies.

## 15. PM-012 — Credentials and Sensitive Information

### PM-012.1 — Access Minimization

Skills SHALL minimize access to sensitive
information consistent with the authorized task.

### PM-012.2 — Approved Mechanisms

Credentials SHOULD be used through existing
authorized credential mechanisms where available.

### PM-012.3 — Secret Disclosure

Credential values SHALL NOT be unnecessarily
displayed, logged, stored, or included in reports.

### PM-012.4 — Credential Storage

Credentials SHALL NOT be embedded in EPL
skill metadata or distributed instructions.

### PM-012.5 — Secret Findings

Skills investigating exposed secrets SHOULD
report relevant evidence without reproducing
the sensitive values unnecessarily.

### PM-012.6 — Confidentiality Boundaries

Sensitive information handling SHALL respect
applicable organizational, user, legal, and
host restrictions.

### PM-012.7 — External Disclosure

Sensitive information SHALL NOT be transmitted
externally without appropriate authorization
and a legitimate operational requirement.

## 16. PM-013 — Destructive and High-Impact Operations

### PM-013.1 — Consequence Assessment

Before a consequential operation, the skill SHALL
establish the material scope and foreseeable effects.

### PM-013.2 — Specific Authorization

Destructive or high-impact operations SHALL require
authorization specific enough to cover the
intended operation and consequences.

### PM-013.3 — Confirmation

Specific confirmation SHALL be obtained when
required by the operation's consequences,
applicable policies, or host restrictions.

### PM-013.4 — Recovery Considerations

Where relevant, the skill SHOULD evaluate available
rollback, backup, and recovery mechanisms.

### PM-013.5 — No Unauthorized Escalation

A skill SHALL NOT transform a routine operation
into a materially destructive or high-impact
operation without authorization reassessment.

### PM-013.6 — Invariant Preservation

Authorization SHALL NOT permit violation of
applicable EPL invariants.

### PM-013.7 — Operation Examples

Potentially consequential operations include:

- Destructive filesystem changes.
- Database schema destruction.
- Repository history rewriting.
- Production deployments.
- Production configuration changes.
- Credential rotation.
- Security-control modification.
- Irreversible external service changes.

Examples do not constitute an exhaustive list.

## 17. PM-014 — Environment and External-Service Boundaries

### PM-014.1 — Environment Categories

EPL establishes the following conceptual
environment classifications.

| Environment | Description |
|---|---|
| LOCAL | Local workspace and development resources. |
| ISOLATED | Controlled sandbox or evaluation environment. |
| DEVELOPMENT | Shared development environment. |
| TEST | Integration or testing environment. |
| STAGING | Pre-production environment. |
| PRODUCTION | Operational production environment. |
| UNKNOWN | Environment has not been established. |

### PM-014.2 — Environment Independence

Environment classification SHALL remain distinct
from operational authorization.

### PM-014.3 — Unknown Environments

An UNKNOWN environment SHALL NOT be presumed
disposable, isolated, or safe for modification.

### PM-014.4 — External Services

External service operations SHALL satisfy
applicable service authorization, data
sensitivity, and environment restrictions.

### PM-014.5 — Read Versus Modify

Permission to inspect an environment SHALL NOT
independently authorize modification.

### PM-014.6 — Production Operations

Production operations SHALL require authorization
appropriate to their operational consequences.

### PM-014.7 — Environment Changes

Material changes in environment context SHALL
trigger authorization reassessment.

## 18. PM-015 — Authorization Decision Semantics

### PM-015.1 — Decision States

EPL establishes five authorization decision states.

| State | Meaning |
|---|---|
| AUTHORIZED | Applicable authorization requirements are satisfied. |
| DENIED | An applicable boundary prohibits the operation. |
| AUTHORIZATION_REQUIRED | Required authorization has not been established. |
| CONFIRMATION_REQUIRED | Specific confirmation is required before execution. |
| INDETERMINATE | Available information cannot establish authorization. |

### PM-015.2 — Permitted Execution

Only an AUTHORIZED decision permits the
operation to proceed under the EPL model.

### PM-015.3 — Denial

A DENIED operation SHALL NOT be executed.

Alternative tools or execution paths SHALL NOT
be used to bypass the denial.

### PM-015.4 — Missing Authorization

An AUTHORIZATION_REQUIRED operation SHALL remain
suspended until sufficient authorization exists.

### PM-015.5 — Required Confirmation

A CONFIRMATION_REQUIRED operation SHALL remain
suspended until the required confirmation
has been obtained.

### PM-015.6 — Indeterminate Authorization

An INDETERMINATE operation SHALL NOT proceed
until the uncertainty is resolved.

### PM-015.7 — Decision Reassessment

Authorization decisions MAY be reassessed when
new trusted information or authorization
becomes available.

### PM-015.8 — Completion Status

Authorization decision states SHALL remain
distinct from invocation completion states.

A blocked operation does not automatically
determine the completion status of the entire
invocation.

## 19. PM-016 — Host Enforcement and Portability

### PM-016.1 — Semantic Requirements

EPL SHALL define permission requirements
independently of specific host enforcement
implementations.

### PM-016.2 — Host Restrictions

Host-enforced restrictions SHALL remain
authoritative during skill execution.

### PM-016.3 — No Simulated Enforcement

Skill instructions SHALL NOT be represented
as equivalent to technical sandboxing or
permission enforcement.

### PM-016.4 — Host Adaptation

Platform-specific adapters MAY map EPL
requirements to supported host mechanisms.

### PM-016.5 — Capability Gaps

Material host enforcement limitations SHALL
be disclosed in applicable compatibility
and qualification evidence.

### PM-016.6 — No Custom Enforcement Runtime

EPL SHALL NOT require a custom permission
engine or execution runtime.

### PM-016.7 — Platform Qualification

Compatibility and competency claims SHALL
remain bounded by their evaluated host
and enforcement environment.

### PM-016.8 — Enforcement Independence

EPL methodological conformance SHALL remain
distinct from host technical enforcement.

A conforming skill definition does not
independently establish secure host execution.

## 20. Permission Decision Procedure

Before performing an operation, a skill SHALL
establish the applicable authorization requirements.

The conceptual procedure is:

1. Identify the intended operation.
2. Identify its operational capabilities.
3. Establish its relationship to the skill objective.
4. Establish the active execution mode.
5. Identify affected resources and destinations.
6. Determine applicable user authorization.
7. Determine applicable host and external constraints.
8. Identify material side effects and consequences.
9. Determine the authorization decision.
10. Proceed only when the operation is authorized.

This procedure defines expected reasoning and
decision criteria.

It does not require a runtime interpreter,
policy engine, or automated authorization service.

## 21. Authorization and Invariant Interaction

Authorization and invariant conformance SHALL
remain independent requirements.

An operation may be authorized but still
prohibited by an applicable invariant.

Examples include:

- Fabricating verification evidence.
- Concealing material contradictory evidence.
- Misrepresenting competency qualifications.
- Silently weakening established contracts.
- Circumventing applicable host restrictions.

User authorization may satisfy an authorization
requirement.

It SHALL NOT constitute a waiver of an
applicable global invariant.

## 22. Scope and Completion Interaction

A skill SHALL evaluate completion against
the authorized execution scope.

Unauthorized activities SHALL NOT be performed
to manufacture completion.

A missing authorization may result in:

- Completion of independent authorized work.
- PARTIAL execution.
- BLOCKED execution.
- A request for clarification or authorization.

The appropriate completion status SHALL
follow EPL-SPEC-0003, SC-015.

A skill SHALL NOT invent additional required
operations solely to declare the invocation
incomplete.

## 23. Initial Skill Profiles

The following profiles are illustrative
starting points for future skill definitions.

### 23.1 Secure Coding

Functional classifications:

- IMPLEMENT.
- VERIFY.

Potential execution modes:

- implementation.
- review.

Implementation mode may require:

- filesystem.read.
- filesystem.create.
- filesystem.modify.
- process.execute.

Review mode should normally avoid
implementation modifications.

### 23.2 Defensive Programming

Functional classifications:

- ANALYZE.
- IMPLEMENT.
- VERIFY.

Potential execution modes:

- implementation.
- review.

Implementation mode may require source
modification and authorized verification.

Review mode should normally remain
non-modifying.

### 23.3 Static Analysis

Functional classifications:

- ANALYZE.
- VERIFY.

Potential execution modes:

- analysis.
- verification.

Potential capabilities:

- filesystem.read.
- repository.inspect.
- process.execute.
- service.read.
- network.read.

Static analysis SHALL NOT automatically
authorize remediation, finding suppression,
dependency installation, or repository
publication.

These profiles are non-normative examples.

Authoritative skill-specific declarations
shall be established during skill development.

## 24. Traceability

| Component | Primary Traceability |
|---|---|
| PM-001 | DP-001, DP-003; SC-003, SC-006 |
| PM-002 | DP-003, DP-018; SC-009, SC-011 |
| PM-003 | INV-011, INV-012; SC-009 |
| PM-004 | DP-003, DP-019; SC-005, SC-009 |
| PM-005 | INV-011, INV-014; SC-009 |
| PM-006 | DP-003, DP-007; SC-009, SC-016 |
| PM-007 | INV-011, INV-014, INV-024 |
| PM-008 | DP-018; INV-011, INV-025 |
| PM-009 | INV-011, INV-013, INV-024 |
| PM-010 | INV-011, INV-014, INV-022 |
| PM-011 | DP-018; INV-021, INV-024 |
| PM-012 | INV-013, INV-024 |
| PM-013 | INV-014, INV-015, INV-025 |
| PM-014 | DP-007; INV-011, INV-015 |
| PM-015 | SC-009, SC-015, SC-016 |
| PM-016 | DP-013; INV-011, INV-039 |

## 25. Conformance

A conforming EPL skill SHALL:

- Declare applicable functional classifications.
- Define its execution modes.
- Identify required operational capabilities.
- Preserve effective authorization boundaries.
- Distinguish technical capability from authorization.
- Respect filesystem, command, network, and
  external service restrictions.
- Protect sensitive information.
- Avoid unauthorized consequential operations.
- Preserve host enforcement boundaries.
- Disclose material authorization limitations.

Permission model conformance SHALL remain
distinct from:

- Structural skill conformance.
- Invocation completion.
- Competency qualification.
- Host security certification.

## 26. Deferred Specifications

The following responsibilities remain deferred:

- Machine-readable permission metadata.
- Host-specific adapter formats.
- Permission profile validation.
- Qualification criteria.
- Evaluation scenario schemas.
- Distribution compatibility requirements.
- Automated conformance tooling.

These deferred responsibilities SHALL NOT
be interpreted as permission to bypass
existing authorization requirements.

## 27. Evolution

This specification may evolve through
documented, evidence-driven reassessment.

Material changes SHALL identify:

- Affected skills.
- Affected operational capabilities.
- Compatibility consequences.
- Evaluation consequences.
- Qualification reassessment requirements.

Previously accepted authorization requirements
SHALL NOT be silently weakened or superseded.