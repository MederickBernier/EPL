# ADR-0001 - Repository Foundation

## Status

Accepted

## Date

2026-12-12

## Context

The Engineering Practice Library (EPL) requires a
repository foundation that supports incremental
development, professional engineering methodologies,
platform portability, and independent skill distribution.

The project must avoid unnecessary infrastructure,
runtime dependencies, and premature complexity.

## Decisions

### D-001 - Repository Language

The repository shall use English as its primary and
exclusive documentation language.

### D-002 - Licensing

The project shall use the Apache License, Version 2.0.

Third-party reference materials remain subject to
their respective licensing and attribution requirements.

### D-003 - Repository Structure

The repository shall adopt a progressive structure.

Directories and supporting artifacts shall be introduced
when justified by accepted requirements.

### D-004 - Platform Independence

Core engineering methodologies shall remain independent
of any particular AI-assisted development environment.

Platform-specific adaptations shall be isolated from
the core methodology.

### D-005 - Progressive Governance

Governance mechanisms shall be introduced proportionally
to project maturity and demonstrated requirements.

The project shall avoid unnecessary administrative
and technical complexity.

### D-006 - Development Tooling

Markdown and YAML shall constitute the initial
development foundation.

Additional tooling shall be introduced only when
supported by demonstrated requirements.

## Consequences

### Positive

- Reduced initial complexity.
- Improved portability.
- Incremental development and maintenance.
- Clear separation between methodology and platform.
- Reduced dependency on unnecessary tooling.

### Trade-Offs

- Some repository conventions will remain provisional
  until their corresponding specifications are accepted.
- Automated validation will initially be limited.
- Platform compatibility must be explicitly evaluated.
- Third-party reference licensing requires independent
  assessment.

## Constraints

These decisions do not authorize the introduction of:

- Autonomous agents.
- Skill orchestration.
- Automatic skill chaining.
- A custom execution runtime.

## Reassessment

These decisions may be reassessed when implementation
evidence demonstrates a material limitation.

Any superseding decision shall be explicitly documented.