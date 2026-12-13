# EPL Design Principles and Non-Goals

## Document Control

| Property | Value |
|---|---|
| Document ID | EPL-SPEC-0002 |
| Version | 0.1.0 |
| Status | Accepted |
| Date | 2026-12-12 |
| Checkpoint | 000.2 |
| Decision Record | ADR-0003 |
| Parent Specification | EPL-SPEC-0001 |

## 1. Purpose

This specification establishes the design principles
governing the Engineering Practice Library (EPL).

These principles guide the design, implementation,
evaluation, maintenance, and evolution of EPL skills
and supporting specifications.

This specification interprets the project non-goals
established by the project charter without expanding
or replacing the charter.

## 2. Relationship to Normative Requirements

Design principles establish engineering direction
and decision-making criteria.

Invariants establish mandatory conditions that must
remain satisfied.

A design principle may produce one or more normative
requirements, invariants, or evaluation criteria.

Not every design principle requires a corresponding
binary invariant.

Where an applicable principle is not followed,
the deviation shall be explicitly justified.

A justified deviation from a design principle does
not authorize violation of a normative requirement
or invariant.

## 3. Design Principles

### DP-001 - Cohesive and Bounded Responsibility

Each skill should address a coherent engineering
objective with explicitly defined responsibility
boundaries.

Artificial decomposition into excessively narrow
operations should be avoided.

Unrelated responsibilities should not be combined
merely for convenience.

A skill's responsibility should remain independently
understandable and evaluable.

Charter traceability: OBJ-001, OBJ-007, OBJ-009.

### DP-002 - Standalone Skill Execution

Each skill shall be independently invocable.

Supporting resources and authorized external tools
may contribute to execution.

A skill shall not require the installation or
execution of another EPL skill.

Human-directed sequential use of complementary
skills is permitted.

Charter traceability: OBJ-006, OBJ-007.

### DP-003 - Explicit Invocation and Authorization

Skill execution shall remain within the responsibility
and operational scope authorized by the user.

Invocation does not constitute unrestricted
authorization to perform consequential operations.

Material scope expansion requires appropriate
authorization.

Charter traceability: OBJ-007, OBJ-008.

### DP-004 - Evidence-Proportional Conclusions

Conclusions should reflect the quality, completeness,
and relevance of available evidence.

Direct observations, reasoned inferences, hypotheses,
and unknowns should remain distinguishable.

Confidence in a conclusion shall not substitute for
supporting evidence.

Charter traceability: OBJ-002, OBJ-004, OBJ-005.

### DP-005 - Proficiency Before Specialization

Initial skill development should prioritize reliable
professional assistance within a bounded scope.

Advanced, specialist, and expert competency should
be pursued when justified by practical requirements
and evaluation capabilities.

Specialization shall not constitute a universal
prerequisite for stable skill qualification.

Charter traceability: OBJ-001, OBJ-005, OBJ-010.

### DP-006 - Security and Correctness by Design

Security and correctness should be considered
throughout skill design and execution.

They should not be treated exclusively as final
verification activities.

Engineering practices should preserve applicable
contracts, invariants, security controls, and
authorization boundaries.

Charter traceability: OBJ-002, OBJ-003.

### DP-007 - Retained Human Authority

Skills should support engineering decisions without
assuming ownership of those decisions.

Authorized technical execution does not transfer
human accountability or risk acceptance authority.

Material changes to established requirements,
architectural decisions, or public contracts require
appropriate authorization.

Charter traceability: OBJ-008.

### DP-008 - Common Methodology, Specialized Application

Engineering methodologies should remain technology
independent wherever practical.

Language, framework, platform, and tool-specific
requirements should be represented through
specialized supporting material.

Technology-specific constraints shall not be ignored
merely to preserve methodological uniformity.

Charter traceability: OBJ-004, OBJ-006, OBJ-009.

### DP-009 - Progressive Reference Loading

Skills should acquire supporting reference material
according to the requirements of the current task.

Unrelated reference material should not be loaded
without justification.

Required references shall remain discoverable and
available within the declared distribution model.

Charter traceability: OBJ-006, OBJ-007, OBJ-009.

### DP-010 - Evaluation Before Competency Claims

Competency claims shall be supported by documented
evaluation evidence.

Professional terminology, detailed instructions,
and persona descriptions do not independently
establish demonstrated competency.

Qualification shall remain bounded by its evaluated
environment and scope.

Charter traceability: OBJ-004, OBJ-005.

### DP-011 - Practical Usefulness Before Theoretical
### Completeness

Development should prioritize capabilities that
provide demonstrable value in relevant engineering
activities.

Catalog completeness should not delay the delivery
of independently useful, qualified skills.

Additional methodology and supporting structure
should address identifiable requirements.

Charter traceability: OBJ-001, OBJ-009, OBJ-010.

### DP-012 - Incremental Improvement

Skills and specifications should evolve through
bounded, evidence-driven iterations.

Practical usage and evaluation results should inform
subsequent development.

Previously accepted decisions may be reassessed
through documented governance.

Charter traceability: OBJ-009, OBJ-010.

### DP-013 - Platform-Independent Methodology

Core engineering methodologies should remain
independent of particular AI providers and hosts.

Platform-specific execution and distribution
requirements should be isolated where practical.

Platform independence shall not be interpreted as
automatic compatibility or equivalent competency
across execution environments.

Charter traceability: OBJ-006, OBJ-007.

### DP-014 - Explicit Uncertainty and Limitations

Skills shall disclose material uncertainty,
incomplete information, unavailable capabilities,
and verification limitations.

Unsupported conclusions shall not be presented as
established facts.

The absence of detected defects shall not be
presented as proof that defects do not exist.

Charter traceability: OBJ-002, OBJ-003, OBJ-005.

### DP-015 - Methodology Over Persona Prompting

Skills should derive their capabilities from
structured methodologies, decision criteria,
professional references, and evaluation evidence.

Persona instructions may provide contextual
orientation but shall not substitute for
professional methodology.

Charter traceability: OBJ-004, OBJ-005.

### DP-016 - Structured Methodology with Bounded
### Discretion

Skills should define repeatable engineering
procedures while allowing justified adaptation
to the current context.

Methodologies should distinguish mandatory,
conditional, recommended, optional, and
prohibited activities.

Professional discretion shall not authorize
omission of applicable mandatory requirements.

Charter traceability: OBJ-002, OBJ-004, OBJ-008.

### DP-017 - Purpose-Driven Context Acquisition

Skills should acquire context progressively according
to relevance and investigative requirements.

Context acquisition should remain within authorized
scope and applicable confidentiality boundaries.

Material dependencies should be investigated when
necessary to establish reliable conclusions.

Unnecessary repository-wide investigation should
be avoided.

Charter traceability: OBJ-001, OBJ-008, OBJ-009.

### DP-018 - Appropriate Tooling Over Simulated
### Verification

Skills should use appropriate engineering tools when
available, relevant, and authorized.

Tool selection should reflect the evidence required
by the engineering activity.

AI reasoning shall not be represented as compiler,
analyzer, test, or runtime evidence when those
operations have not been performed.

Unavailable tooling shall be disclosed when it
limits the declared verification scope.

Charter traceability: OBJ-002, OBJ-003, OBJ-005.

### DP-019 - Materiality-Driven Clarification

Skills should distinguish minor reversible
implementation choices from decisions that
materially affect correctness, security, scope,
or established contracts.

Reasonable bounded assumptions may support
continued execution when their consequences are
understood and reversible.

Material unresolved uncertainty shall be disclosed
and shall trigger clarification or suspension of
the affected activity when necessary.

Charter traceability: OBJ-001, OBJ-002, OBJ-008.

### DP-020 - Proportional Complexity

Skill structure, documentation, tooling, and
evaluation complexity should remain proportional
to the declared responsibility.

Supporting artifacts should be introduced when
they provide identifiable value.

Structural uniformity shall not justify unnecessary
files, directories, abstractions, or dependencies.

Charter traceability: OBJ-001, OBJ-009.

### DP-021 - Consistent Assurance, Purpose-Specific
### Deliverables

Skills should define deliverables appropriate to
their engineering responsibilities.

Common assurance properties should remain
consistent across the library.

These properties include applicable scope,
evidence, assumptions, limitations, and completion
status.

A universal report format shall not be required
when it would reduce the usefulness of a
skill-specific deliverable.

Charter traceability: OBJ-001, OBJ-002, OBJ-005.

### DP-022 - Honest Partial Completion

Skills should preserve useful established results
when full completion is not possible.

Unsatisfied requirements, blockers, and remaining
verification activities shall be disclosed.

Partial completion shall not be represented as
successful satisfaction of all requirements.

Charter traceability: OBJ-001, OBJ-002, OBJ-005.

### DP-023 - Competency Growth Without Uncontrolled
### Scope Expansion

Skill improvement should prioritize the quality,
reliability, and depth of the existing responsibility.

Improved competency does not independently justify
the addition of unrelated responsibilities.

Material responsibility changes shall be evaluated
and documented.

Charter traceability: OBJ-005, OBJ-009, OBJ-010.

### DP-024 - Traceable and Verifiable Governance

Normative requirements and evaluation criteria
should be traceable to identifiable project
objectives and design decisions.

Verification should establish whether applicable
requirements are satisfied.

Governance mechanisms should remain proportional
to the project's maturity and practical needs.

Charter traceability: OBJ-002, OBJ-005, OBJ-009,
OBJ-010.

## 4. Methodology Requirement Categories

The following conceptual requirement categories
shall inform subsequent skill specifications.

| Category | Meaning |
|---|---|
| Mandatory | Required when applicable. |
| Conditional | Required when a defined condition exists. |
| Recommended | Preferred unless a justified alternative exists. |
| Optional | Permitted when beneficial. |
| Prohibited | Not permitted. |

The normative representation and applicability
rules shall be established by subsequent
specifications.

A prohibited activity shall not become permitted
merely because it would simplify execution.

## 5. Evidence Classification

Skills should distinguish the epistemic status
of material conclusions.

| Classification | Meaning |
|---|---|
| Verified | Supported by sufficient direct evidence. |
| Inferred | Supported by evidence and explicit reasoning. |
| Hypothesized | Plausible but requires further investigation. |
| Unknown | Insufficient information to establish a conclusion. |
| Contradicted | Available evidence conflicts with the proposition. |

These classifications describe the relationship
between a proposition and its available evidence.

They do not independently establish severity,
confidence, risk, or remediation priority.

The criteria for sufficient evidence shall depend
on the applicable engineering activity and
subsequent skill-specific requirements.

Formal evidence contracts shall be established
by subsequent specifications.

## 6. Completion Semantics

Skills should distinguish successful completion
from incomplete, blocked, failed, or inapplicable
execution.

The following conceptual states are established.

| State | Meaning |
|---|---|
| COMPLETED | All applicable mandatory requirements satisfied. |
| PARTIAL | Useful results established, but requirements remain unsatisfied. |
| BLOCKED | An unmet prerequisite prevents meaningful continuation. |
| FAILED | Execution attempted without producing a conforming result. |
| NOT_APPLICABLE | The skill's responsibility does not apply to the supplied context. |

Completion status shall describe satisfaction of
the skill's declared execution requirements.

Successful completion shall not independently
imply that the investigated system is correct,
secure, compliant, or free of defects.

Formal state selection rules and output requirements
shall be established by the skill contract.

## 7. Interpretation of Project Non-Goals

### 7.1 Autonomous Agents

EPL shall not introduce autonomous goal pursuit
as a required execution model.

Explicitly requested, bounded investigation and
implementation remain permitted.

### 7.2 Workflow Orchestration

EPL shall not require automatic coordination
between skills.

Human-directed sequential invocation of
complementary skills remains permitted.

### 7.3 Automatic Skill Chaining

An EPL skill shall not require another EPL skill
to execute its declared responsibility.

Shared reference material and supporting utilities
remain permitted.

### 7.4 Custom Execution Runtime

EPL shall not require a dedicated AI execution
runtime.

Native host capabilities and platform-specific
distribution adaptations remain permitted.

Development utilities for validation, packaging,
and evaluation remain permitted.

### 7.5 Autonomous Software Factory

EPL shall not introduce autonomous end-to-end
software delivery as a project responsibility.

Individual implementation, analysis, verification,
and documentation skills remain permitted.

### 7.6 Professional Accreditation

EPL shall not present internal competency
qualifications as professional accreditation.

Bounded, evidence-supported competency
classification remains permitted.

### 7.7 Universal Correctness and Security Guarantees

EPL shall not claim universal guarantees of
software correctness or security.

Evidence-supported conclusions within declared
verification boundaries remain permitted.

### 7.8 Host Security Enforcement

EPL instructions shall not be represented as
equivalent to enforced sandboxing, filesystem
permissions, network controls, or tool
authorization.

Skills may operate within and rely upon actual
host enforcement mechanisms.

### 7.9 Autonomous Repository Management

EPL shall not perform unrequested repository
management operations.

Explicitly authorized Git operations may be
performed within the applicable skill scope
and host permissions.

## 8. Principle Traceability

The following conceptual relationship shall guide
subsequent specification development.

    Charter objective
        |
        v
    Design principle
        |
        v
    Normative requirement or invariant
        |
        v
    Evaluation criterion
        |
        v
    Verification evidence

Not every project objective or design principle
requires an independent evaluation scenario.

Applicable normative requirements shall remain
verifiable through appropriate evidence.

## 9. Specification Boundaries

This specification establishes design direction
and interpretation of project non-goals.

It does not establish the complete normative
definition of:

- Skill package structure.
- Skill invocation contracts.
- Global invariants.
- Operational permission classifications.
- Metadata schemas.
- Reference pack structures.
- Competency qualification thresholds.
- Evaluation scoring mechanisms.
- Platform-specific distribution formats.

These responsibilities shall be addressed by
subsequent EPL specifications.

## 10. Evolution

Design principles may be revised when practical
experience, evaluation evidence, or accepted
requirements demonstrate a material deficiency.

Revisions shall remain consistent with the
project charter.

Material changes shall be documented through
the applicable decision and versioning policies.

Previously accepted principles shall not be
silently superseded.