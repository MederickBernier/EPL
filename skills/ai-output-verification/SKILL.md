---
name: ai-output-verification
description: Independently verify technical claims and reported engineering results produced by AI. Use to check whether files, APIs, builds, tests, measurements, references, and completion claims actually exist and support the asserted outcome.
---

# AI Output Verification

## Objective and Boundaries

Determine which generated claims are supported, contradicted, or unresolved by independent evidence. Verify the requested statements rather than repeating an entire engineering task or treating another generated explanation as independent confirmation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Collect the output under review, original task, relevant baseline, artifacts, accessible sources, and authorized execution environment. Preserve exact claim wording and identify the decision that depends on verification.

## Method

1. Extract material claims and separate implementation, execution, passing results, coverage, performance, source attribution, and completion. Decompose broad statements into independently assessable parts.
2. Establish artifact identity and freshness: actual file paths, revisions, dependencies, report dates, environment, and command context. Check whether cited sources and identifiers exist before relying on them.
3. Select evidence appropriate to each claim. Source inspection can establish code presence; actual execution supports runtime results; representative measurement supports a bounded performance statement.
4. Inspect original artifacts and authoritative sources. Check whether citations support the precise assertion and whether apparent corroboration repeats the same underlying generated claim.
5. Run focused safe checks when authorized and useful. Confirm test discovery, selected scope, exit status, relevant output, and whether execution reached the claimed path. Inspect scripts before running them.
6. Distinguish fresh independent execution from historical logs and static plausibility. Do not claim to have reproduced a result merely because an old report states it passed.
7. Classify each claim as supported within stated scope, contradicted, or unresolved. Provide a narrower accurate statement when the evidence supports less than originally claimed.
8. Identify remaining evidence needs and practical consequence. Preserve contradictions and failed checks instead of editing artifacts to make the claim true during verification.

## Deliverable

Provide a claim-to-evidence table with baseline, method, actual observation, disposition, and limits. Summarize material overclaims and the strongest supported outcome.

## Verification and Completion

Check decisive observations against original artifacts and ensure verification did not bypass relevant behavior. Complete when scoped claims have explicit dispositions or precise blockers. A verified subset does not validate the entire generated output.

## Operating Rules

Do not execute untrusted commands, install packages, modify production, or expose sensitive output beyond authorization. Default to verification rather than correction. Never fabricate citations, observations, measurements, or executed commands.

## Initial Evaluation Cases

Exercise nonexistent files, zero discovered tests reported as success, stale passing logs, and a citation supporting a narrower statement. Verify independent evidence and accurate scope.
