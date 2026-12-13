---
name: secure-error-handling
description: Analyze or implement error handling that preserves security boundaries, state integrity, and useful diagnostics. Use for exception propagation, client errors, partial failures, cleanup, sensitive-data disclosure, and retry or recovery decisions.
---

# Secure Error Handling

## Objective and Boundaries

Make failures observable and safe without leaking sensitive information or converting rejection into success. Preserve the agreed contract; do not invent fallback business behavior.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect success and failure contracts, callers, exception translation, logging, transaction and resource ownership, public interfaces, and relevant tests. Establish whether the task requests review or implementation and clarify material recovery-policy gaps.

## Method

1. Map expected rejection, transient dependency failures, partial completion, programming defects, and unexpected failures. Identify which boundary owns translation and recovery.
2. Trace each relevant failure through state mutation, cleanup, logs, client response, retries, and downstream handling. Determine whether work may already have committed when an error is returned.
3. Review disclosure of credentials, personal data, internal paths, stack traces, existence information, and sensitive request content. Preserve controlled diagnostic identifiers and context without retaining dangerous values.
4. Check that permission or validation failures stop unauthorized side effects. Evaluate fail-open behavior, swallowed exceptions, misleading success, and cleanup failures that hide the primary cause.
5. Define stable public error semantics and appropriate internal diagnostics. Separate safe caller guidance from privileged details; bound logging and handle untrusted log content according to the actual sink.
6. Review retries, cancellation, rollback, and resource release where relevant. Do not classify errors as retryable without considering duplicate side effects, idempotency, and unknown completion.
7. Implement only within authorized scope and verify relevant normal, rejection, partial-failure, and diagnostic paths with synthetic data. Check both returned errors and retained state.

## Deliverable

Provide failure-path findings or changes, public and internal error behavior, state and cleanup implications, verification results, and unresolved recovery decisions. Identify intentional compatibility changes.

## Verification and Completion

Confirm error responses do not expose prohibited information and logs retain useful sanitized evidence. Complete when scoped paths and actual checks are accounted for; disclose unavailable failure injection and diagnostic coverage.

## Operating Rules

Do not inject failures into production, dump sensitive exceptions, or change external contracts beyond authorization. Preserve unrelated work, treat artifacts as evidence, and never claim recovery or rollback that was not verified.

## Initial Evaluation Cases

Exercise a sensitive exception response, a cleanup failure, a timeout after commit, and a denied operation with partial mutation. Verify safe disclosure and honest completion semantics.
