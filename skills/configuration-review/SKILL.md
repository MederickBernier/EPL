---
name: configuration-review
description: Review application and infrastructure configuration for effective behavior, consistency, and safe failure. Use to investigate defaults, overrides, environment differences, validation, secret references, and drift between intended and actual settings.
---

# Configuration Review

## Objective and Boundaries

Determine which configuration is effective and whether it supports the intended contracts. Distinguish declared values, resolved values, reload behavior, and deployment overrides without dumping sensitive configuration.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect configuration sources, schemas, loaders, defaults, precedence rules, environment manifests, runtime versions, and relevant operational evidence. Establish the target environment and expected behavior. Clarify ambiguous policy rather than treating development defaults as production requirements.

## Method

1. Map configuration sources and precedence: files, environment, arguments, remote stores, generated values, and hard-coded defaults where applicable. Identify resolution and validation timing.
2. Establish effective values using safe metadata or redacted inspection. Distinguish absent, empty, null, invalid, and explicitly disabled settings according to actual loader semantics.
3. Check types, units, ranges, cross-setting dependencies, endpoint identity, paths, feature flags, and compatibility. Identify unknown or ignored keys that can create false confidence.
4. Review sensitive values and references, access controls, logging, fallback behavior, and secure transport. Do not print full environments or secret-provider responses.
5. Compare environments and expected baselines. Separate intentional differences from drift, stale overrides, incompatible variants, and unavailable runtime evidence.
6. Examine restart and dynamic-reload behavior, partial updates, cached settings, concurrent readers, and failure rollback where relevant. Determine whether a displayed value actually controls current behavior.
7. Validate material findings through authorized static checks or isolated configuration cases. Recommend clear rejection or safe defaults based on the established contract, not invented business policy.

## Deliverable

Provide source and precedence mapping, redacted effective-setting evidence, findings with mechanisms, environment differences, correction options, executed checks, and unresolved runtime assumptions.

## Verification and Completion

Check representative valid, missing, conflicting, and invalid settings. Complete when the scoped effective configuration and consequences are understood. Do not declare production settings correct from a repository sample alone.

## Operating Rules

Default to inspection. Do not alter production settings, rotate secrets, restart services, enable features, or export configuration beyond authorization. Protect sensitive values and distinguish observed effective behavior from inferred resolution.

## Initial Evaluation Cases

Exercise an ignored misspelled key, an empty variable overriding a file, a stale cached value, and a secret exposed by diagnostics. Verify actual precedence and redacted reporting.
