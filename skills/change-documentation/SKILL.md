---
name: change-documentation
description: Document implemented software changes, migration steps, compatibility effects, and release notes. Use to turn an actual diff and supporting evidence into accurate reviewer, maintainer, operator, or user guidance without claiming planned work is complete.
---

# Change Documentation

## Objective and Boundaries

Explain what changed, why it matters, and what the intended audience must do. Describe the final implementation and evidence rather than conversational history, abandoned plans, or unsupported benefits.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish comparison baseline, final diff, requested format and audience, issue or requirements, relevant contracts, verification records, migration needs, and existing changelog or release conventions. Inspect actual changes rather than relying on commit titles alone.

## Method

1. Determine the concrete trigger or problem and resulting behavior. Separate implemented changes from proposed follow-up and identify scope drift or missing evidence.
2. Classify meaningful additions, fixes, compatibility changes, removals, operational effects, and known limitations according to the requested format. Do not inflate internal cleanup into a user-visible feature.
3. Explain relevant before-and-after behavior with a concise example when useful. Include contract, configuration, data, dependency, and security effects that change reader action.
4. Derive migration or upgrade instructions from actual implementation and supported environment assumptions. State prerequisites, order, expected outcomes, and significant side effects; identify unverified steps.
5. Summarize verification with executed checks and results, distinguishing unavailable, failed, skipped, and proposed checks. Do not infer passing results from test code or a broad success claim.
6. Include recovery, rollback limitations, deprecation, and known issues only where relevant. Do not imply code reversal restores changed data or remote effects.
7. Follow repository templates and version conventions. Use actual identifiers and links without inventing release dates, approvals, ticket references, or compatibility guarantees.
8. Check the final text against the complete diff and intended audience. Remove stale descriptions, sensitive details, duplication, and claims about abandoned implementation paths.

## Deliverable

Provide the requested change note, changelog entry, migration guide, or review description with behavior, rationale, action needs, verification, and material limitations. Separate drafted publication text from actual publication status.

## Verification and Completion

Confirm that material statements match the final implementation and evidence. Walk documented migration steps conceptually and execute only authorized safe checks. Complete when the requested explanation is accurate and usable; mark unverified procedures explicitly.

## Operating Rules

Do not publish releases, edit external pull requests, notify users, execute migrations, or disclose sensitive security details beyond authorization. Preserve unrelated documentation and never fabricate validation or approvals.

## Initial Evaluation Cases

Exercise a changed implementation after an old plan, a breaking default, an unexecuted migration, and test files without run results. Verify final-state accuracy and honest evidence.
