---
name: security-evidence-preparation
description: Prepare traceable technical security evidence for internal review, audits, or compliance assessment. Use to organize existing artifacts, establish provenance and scope, redact sensitive material, and identify missing or inconsistent support without manufacturing assurance.
---

# Security Evidence Preparation

## Objective and Boundaries

Make existing security evidence reviewable, reproducible where practical, and linked to specific claims. Preserve what artifacts actually establish; evidence packaging does not implement controls, perform missing tests, or confer approval.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish intended reviewer and audience, claims or requirements, product baseline, assessment scope, artifact access, confidentiality restrictions, and requested format. Inspect relevant source references, configuration snapshots, reports, test records, decisions, and supplier evidence.

Clarify intended disclosure when it affects redaction or sharing. Continue private preparation within existing authorization; do not infer permission to send the package.

## Method

1. Inventory artifacts and identify origin, owner when known, capture date, tool and version, product revision, environment, and applicable scope. Distinguish original evidence, derived summaries, and unverified statements.
2. Map each claim to supporting artifacts and explain the inference. Identify claims unsupported by evidence, artifacts unrelated to the assessed build, and conflicts between sources.
3. Assess freshness, completeness, authenticity indicators, and reproducibility. Preserve limitations from original reports, including exclusions, skipped checks, failures, and unavailable environments.
4. Retain stable references to originals and record transformations. Use hashes or immutable identifiers where useful, while explaining that a hash establishes content identity rather than trusted origin or correctness.
5. Create appropriately redacted review copies without overwriting originals. Remove credentials and unnecessary personal or sensitive data; verify actual removal, including metadata or embedded content where relevant. Keep redaction and access records appropriate to the task.
6. Organize a concise evidence index linking claims, artifact locations, provenance, status, limitations, and reproduction instructions where supported. Avoid duplicating large artifacts when reliable authorized references suffice.
7. Record missing evidence as gaps with proposed collection steps and dependencies. Do not convert a planned test, screenshot of a setting, or supplier assertion into independent proof of effectiveness.
8. Review the package against audience, disclosure scope, claim accuracy, and consistency. Separate technical preparation from specialist review, acceptance, submission, and publication.

## Deliverable

Provide an evidence index and requested review package, claim-to-artifact traceability, provenance and baseline information, redaction notes, conflicts, missing evidence, and review status. Include only artifacts authorized for the intended audience.

## Verification and Completion

Check references, accessible files, source correspondence, and redaction effectiveness. Complete when requested artifacts are organized with honest scope and gaps. Report inaccessible originals, uncertain provenance, or packaging failures rather than implying the package is complete.

## Operating Rules

Do not fabricate reports, backdate records, remove adverse results, alter originals to improve appearance, or claim approval without evidence. Do not send or submit the package without authorization. Protect sensitive originals and respect third-party licensing and disclosure restrictions.

## Initial Evaluation Cases

Exercise a stale test report, conflicting evidence, a redacted artifact containing embedded secrets, and an unsupported compliance claim. Verify provenance, actual redaction, and accurate evidence limits.
