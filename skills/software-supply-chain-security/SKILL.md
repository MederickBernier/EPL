---
name: software-supply-chain-security
description: Assess integrity and trust across source, dependencies, build systems, CI identities, artifacts, provenance, and distribution. Use to investigate substitution or tampering opportunities and verify controls binding reviewed source to delivered software.
---

# Software Supply Chain Security

## Objective and Boundaries

Assess who can influence delivered software and how integrity is established across the delivery chain. Distinguish inventory, vulnerability scanning, signatures, provenance, and reproducibility; none alone proves a trustworthy release.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish product and release scope, source baseline, repositories, dependency resolution, CI workflows, build identities, artifact stores, signing and provenance systems, and distribution channels. Use current authoritative specifications when assessing a named standard or assurance level.

## Method

1. Map source-to-release stages and trust boundaries. Identify actors and identities able to change source, workflows, dependencies, build inputs, artifacts, metadata, or release references.
2. Review source and workflow protections, review bypasses, untrusted contribution execution, token permissions, reusable workflow references, and runner isolation. Distinguish configured controls from effective enforcement.
3. Examine dependency and tool acquisition, pinning or immutable resolution, registry trust, build scripts, caches, and generated inputs. Identify substitution and dependency-confusion opportunities supported by actual resolution behavior.
4. Trace artifact identity through build, storage, promotion, signing, publication, and installation. Check whether the verified digest or identity is the one ultimately deployed rather than a mutable name.
5. Evaluate provenance and signatures against explicit trust roots, issuer or signer authorization, subject digest, expected source and workflow, and verification policy. A present signature does not establish a trusted signer or safe source.
6. Assess secret exposure, signing-key lifecycle, compromise containment, revocation, recovery, and release rollback where relevant. Compare SBOM content with actual artifacts and record evidence gaps.
7. Recommend proportionate controls and validation, such as bounded provenance checks, artifact comparison, or isolated reproducibility experiments. Do not claim a standard level or reproducible build without applicable evidence.

## Deliverable

Provide a trust-chain map, evidence-backed tampering or substitution paths, existing controls, prioritized recommendations, verification results, and unresolved trust assumptions. Distinguish component vulnerability findings from delivery-integrity findings.

## Verification and Completion

Check representative source-to-artifact bindings and actual enforcement points. Complete when the bounded chain and its limitations are assessed. Report inaccessible CI settings, unknown build inputs, and unverified release artifacts explicitly.

## Operating Rules

Default to inspection and authorized verification. Do not publish releases, rotate signing keys, alter CI trust, run untrusted build scripts, or upload private artifacts without authorization. Protect credentials and integrity evidence; never invent attestations or successful verification.

## Initial Evaluation Cases

Exercise a mutable artifact tag, an untrusted workflow with privileged credentials, a valid signature from an unauthorized signer, and an SBOM unrelated to the shipped artifact. Verify identity binding and trust-policy reasoning.
