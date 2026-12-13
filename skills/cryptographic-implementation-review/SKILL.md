---
name: cryptographic-implementation-review
description: Review use of cryptographic libraries and protocols, including key lifecycle, randomness, authenticated encryption, signatures, password verification, and transport validation. Use to identify implementation misuse without claiming formal cryptographic proof or inventing new primitives.
---

# Cryptographic Implementation Review

## Objective and Boundaries

Assess whether established cryptographic facilities are used correctly for a specified security objective. Do not design novel algorithms, certify cryptographic strength, or infer compliance from an algorithm name alone.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish the asset, threat assumptions, required property, protocol, libraries and versions, key sources, runtime configuration, and compatibility requirements. Use current authoritative documentation for version-sensitive or specialized cryptographic claims.

## Method

1. Map each cryptographic operation to its purpose: confidentiality, integrity, authenticity, password verification, or transport protection. Distinguish hashing, encoding, encryption, and signing.
2. Verify primitive, mode, parameter, and API suitability against authoritative library or protocol guidance. Prefer supported high-level facilities; flag uncertainty requiring specialist assessment.
3. Review key generation, entropy sources, storage, separation of purposes, access, rotation, versioning, backup, and retirement. Do not print keys to establish their presence.
4. Examine nonce and IV requirements, uniqueness or unpredictability as applicable, concurrency, restart behavior, and per-key usage limits. Do not apply one primitive's nonce rules indiscriminately to another.
5. Review integrity verification, authenticated metadata, signature validation, certificate and hostname checks, algorithm negotiation, and rejection behavior according to the selected protocol.
6. Examine plaintext and secret exposure in memory, logs, errors, and persistence where relevant. Assess migration and historical-data compatibility before recommending parameter or format changes.
7. Verify tampering rejection and relevant lifecycle cases with synthetic data and established test vectors where appropriate. Passing round-trip tests alone does not establish secure usage.

## Deliverable

Provide operation-to-purpose mapping, authoritative sources, findings with affected code and prerequisites, key lifecycle concerns, proposed corrections, executed checks, and specialist or evidence limitations.

## Verification and Completion

Check conclusions against actual library behavior and configured versions. Complete when scoped usage has been reviewed with limitations explicit. Do not claim side-channel resistance, formal security, or certification from source inspection alone.

## Operating Rules

Do not extract real keys, disable certificate checks, rotate production secrets, decrypt user data, or run disruptive experiments without authorization. Protect sensitive material and report proposed and executed validation separately.

## Initial Evaluation Cases

Exercise nonce reuse across restarts, missing authenticity checks, correct high-level library usage, and a compatibility-sensitive key rotation. Verify primitive-specific reasoning and no unsupported assurance claims.
