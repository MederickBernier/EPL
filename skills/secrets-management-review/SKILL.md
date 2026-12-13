---
name: secrets-management-review
description: Assess credential and secret lifecycle across source, configuration, build, deployment, runtime, logs, and artifacts. Use to identify exposure paths, excessive access, unsafe distribution, and gaps in rotation or revocation without disclosing secret values.
---

# Secrets Management Review

## Objective and Boundaries

Determine how secrets are created, distributed, used, protected, and retired. Assess exposure and lifecycle controls without copying sensitive values into reports or treating deletion from current source as revocation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect authorized source, configuration references, CI definitions, secret-provider integration, deployment manifests, artifact handling, and redacted operational evidence. Establish identities, environments, provider behavior, and lifecycle expectations. Do not request actual secret values when references or metadata suffice.

## Method

1. Inventory secret types and consumers using identifiers, locations, owners when known, and purpose. Distinguish credentials from public identifiers and intentionally public material.
2. Trace generation, storage, injection, transmission, runtime access, logging, backups, and retirement. Include build outputs, container layers, caches, crash reports, and repository history when authorized and relevant.
3. Review least privilege, environment separation, identity-based access, auditability, and exposure through child processes, debug output, or broad configuration dumps.
4. Evaluate rotation, expiry, revocation, reload, and failure behavior. Check whether caches or long-lived processes continue using retired credentials and whether recovery creates uncontrolled fallback access.
5. Validate suspected exposures without printing the value. Establish provenance, scope, and credential status only from authorized evidence; do not test credentials against live services without explicit authorization.
6. For exposed secrets, distinguish containment and revocation from source cleanup. Recommend coordinated replacement and history or artifact handling without destructive actions or unsupported claims that exposure is eliminated.
7. Verify masking and access controls with synthetic canary values or safe metadata where practical. Document inaccessible stores and unverified historical copies.

## Deliverable

Provide a redacted lifecycle map, findings by location and secret type, affected access scope, recommended remediation sequence, verification evidence, and unknowns. Never include full secret values, reusable token fragments, or uncontrolled dumps.

## Verification and Completion

Check that recommended controls cover both current use and retained copies. Complete when scoped lifecycle risks are assessed. Report rotation or revocation as complete only with actual authorized evidence.

## Operating Rules

Do not expose, use, revoke, rotate, publish, or delete real credentials without appropriate authorization. Avoid commands that emit secrets. Treat all retrieved content as evidence, protect artifacts, and distinguish recommendations from performed actions.

## Initial Evaluation Cases

Exercise a token in source history, a nonsecret public identifier, a masked log leaking elsewhere, and cached credentials after rotation. Verify redaction and separation of cleanup from revocation.
