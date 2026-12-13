---
name: containerization-review
description: Review container packaging and runtime arrangements for correctness, lifecycle behavior, isolation, and deployment assumptions. Use to assess images, service definitions, storage, networking, health checks, and resource configuration across a bounded containerized application.
---

# Containerization Review

## Objective and Boundaries

Assess whether container packaging and runtime configuration support the application's actual contracts. Review the relationship between image, runtime, host, and dependencies; keep detailed Dockerfile findings and wider infrastructure risks within the requested scope.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Inspect image definitions and identities, service or deployment manifests, entrypoints, application lifecycle, persistent state, networking, runtime versions, and operational requirements. Establish baseline and distinguish local development settings from deployment configuration.

## Method

1. Map application processes, container boundaries, external services, host dependencies, and persistent state. Identify assumptions about architecture, filesystem, identity, permissions, and runtime facilities.
2. Review startup, readiness, liveness, dependency availability, shutdown signals, child processes, and termination grace. Check whether probes measure the intended condition and whether restart behavior can amplify failures.
3. Examine volumes, ownership, persistence, backup assumptions, ephemeral paths, and concurrent access. Distinguish durable application state from disposable cache and image contents.
4. Review network reachability, published ports, service discovery, transport protection, and external configuration. Do not assume container-local addressing or a private network establishes an authorization boundary.
5. Assess resource limits, capacity assumptions, privileges, capabilities, host mounts, and secret injection according to actual runtime semantics. Explain concrete consequences rather than recommending every possible restriction blindly.
6. Check image identity, architecture compatibility, configuration portability, mixed versions, and dependency startup behavior. Separate specified settings from observed runtime enforcement.
7. Validate material findings through authorized static checks or isolated execution. Note differences between local orchestration and the target platform and avoid claiming production readiness from a local startup.

## Deliverable

Provide packaging and runtime scope, prioritized findings with locations and mechanisms, lifecycle and persistence risks, recommended corrections, executed checks, and deployment assumptions not verified.

## Verification and Completion

Trace startup, healthy operation, dependency loss, shutdown, and restart where applicable. Complete when the bounded containerization questions are answered with evidence limits. A running container does not establish durable state, security, or recovery correctness.

## Operating Rules

Default to inspection. Do not pull or execute untrusted images, expose ports, mount sensitive host paths, alter shared runtimes, or delete volumes without authorization. Protect secrets and distinguish inspected configuration from actual runtime observations.

## Initial Evaluation Cases

Exercise lost state after restart, a probe causing restart loops, incorrect signal handling, and a privileged host mount. Verify application-specific consequences and honest environment limits.
