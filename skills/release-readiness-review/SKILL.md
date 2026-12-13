---
name: release-readiness-review
description: Assess a defined release against applicable functional, compatibility, security, verification, packaging, and operational acceptance criteria. Use to prepare a release recommendation with explicit blockers, conditions, evidence limits, and approval status.
---

# Release Readiness Review

## Objective and Boundaries

Determine whether the specific release candidate satisfies its agreed technical acceptance obligations. Include operational evidence where relevant, while keeping product-release assessment distinct from a general operational capability review and formal release authorization.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish candidate version, commit and artifact identity, intended scope, target environments, release criteria, verification records, known issues, exceptions, and release authority. Inspect actual artifacts and evidence where accessible.

## Method

1. Confirm what is being released and how it relates to reviewed source and tested artifacts. Identify changes after testing, mutable references, and ambiguous candidate identity.
2. Map acceptance criteria to evidence for functionality, regression protection, compatibility, security, data changes, packaging, and documentation as applicable. Keep unagreed criteria explicit.
3. Assess evidence freshness, scope, test discovery, skipped checks, failures, and inconclusive results. Do not treat a successful pipeline label as sufficient without knowing which checks ran.
4. Review known defects and security findings against release policy and supported exceptions. Separate remediation, mitigation, proposed acceptance, and actual authorized acceptance.
5. Check deployment prerequisites, consumer transitions, migration and recovery evidence, observability, and support readiness relevant to this candidate. Identify blockers outside the code repository.
6. Reconcile release contents, versioning, release notes, configuration, and retained artifacts. Verify material omissions rather than requiring unrelated documentation expansion.
7. Recommend ready, conditionally ready, or not ready according to established criteria. State decisive evidence, conditions, authority gaps, and what must change before reassessment.
8. Identify post-release observations and retirement needs without executing deployment or publication.

## Deliverable

Provide candidate identity, criterion-to-evidence mapping, verified outcomes, known issues, exceptions, blockers, conditions, and recommendation. Report formal approval independently and retain evidence limitations.

## Verification and Completion

Check that decisive records correspond to the actual release candidate and intended environment. Complete when the release decision is reviewable. Do not declare approval, successful deployment, or universal correctness from a favorable assessment.

## Operating Rules

Default to inspection and reporting. Do not tag, publish, merge, deploy, notify customers, or sign declarations without authorization. Protect release evidence and never invent approvals or passing checks.

## Initial Evaluation Cases

Exercise an artifact rebuilt after tests, a skipped required suite, an accepted scoped exception, and missing recovery evidence. Verify candidate binding and honest readiness status.
