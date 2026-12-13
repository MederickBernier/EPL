---
name: api-documentation
description: Document API operations, schemas, errors, authorization, side effects, examples, and compatibility. Use to create or update reference and usage guidance from actual contracts and implementation without inventing guarantees or silently redesigning the interface.
---

# API Documentation

## Objective and Boundaries

Enable callers and maintainers to use the scoped API correctly. Document semantic behavior as well as structure and keep intended contract, current implementation, and unresolved discrepancies distinct.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish audience, API and protocol versions, operations, authoritative contract sources, implementation baseline, client needs, and repository format. Inspect schemas, signatures, providers, consumers, tests, and existing examples. Clarify behavior that lacks an authoritative answer.

## Method

1. Identify documented operations and their purpose, caller prerequisites, identity and authorization context, resource scope, and observable outcomes.
2. Describe request and response types, requiredness, absent and null semantics, identifiers, units, ranges, encoding, collection ordering, and defaults according to evidence.
3. Explain errors and caller actions, including validation, denial, conflicts, timeout, cancellation, and unknown completion where relevant. Do not expose internal diagnostics or imply an error guarantees no side effect.
4. Document transaction or side-effect semantics, retries, idempotency, concurrency, pagination, filtering, and limits only when established. Identify undocumented behavior rather than manufacturing a guarantee.
5. Provide consistent sanitized examples covering normal use and material failure conditions. Use placeholders that cannot be mistaken for real credentials and distinguish illustrative payloads from executed examples.
6. Document supported versions, compatibility, deprecation, and migration needs using actual policy. Separate proposed changes from available behavior.
7. Validate schemas, links, code snippets, and examples where tooling and authorization permit. Check examples against the specified API version and compare semantic descriptions with implementation and tests.
8. Record discrepancies requiring a contract decision instead of silently editing documentation to legitimize incompatible behavior. Keep generated and manually maintained sources consistent with repository conventions.

## Deliverable

Provide requested reference or usage documentation, relevant version and baseline, examples, compatibility guidance, verification evidence, and unresolved contract questions.

## Verification and Completion

Walk a legitimate caller through setup, normal response, and relevant error handling. Complete when scoped operations are accurately documented with limitations. Schema validity alone does not establish example execution or provider conformance.

## Operating Rules

Do not call production endpoints, publish specifications, change API behavior, or distribute generated clients without authorization. Protect payloads and credentials and never invent limits, guarantees, or test results.

## Initial Evaluation Cases

Exercise ambiguous null behavior, timeout after mutation, obsolete examples, and conflicting schema and implementation. Verify semantic accuracy and explicit discrepancies.
