---
name: coding-standards-review
description: Review source against applicable project and language coding conventions. Use to assess naming, formatting, API usage, documentation, and maintainability rules while distinguishing enforceable standards, actual defects, and stylistic preferences.
---

# Coding Standards Review

## Objective and Boundaries

Assess consistent application of supported coding rules in the requested source scope. Avoid large cosmetic rewrites and do not use style compliance as a substitute for correctness review.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect repository instructions, style guides, editor and formatter configuration, linter rules, language and tool versions, source baseline, and relevant local conventions. Resolve conflicts by applicable authority rather than majority usage alone.

## Method

1. Establish scope and applicable rules, distinguishing mandatory project policy, configured tool behavior, documented recommendations, and inferred conventions.
2. Inspect source in context for naming, structure, imports, visibility, documentation, error conventions, and language idioms relevant to those rules. Do not invent universal style requirements.
3. Use configured formatter or linter check modes when authorized and useful. Inspect whether commands rewrite files or invoke additional scripts before execution.
4. Validate findings against actual rule conditions and language semantics. Separate style deviations from functional or security defects requiring different acceptance evidence.
5. Identify generated, vendored, compatibility-sensitive, or intentionally exceptional code. Check exemption authority rather than assuming all inconsistent code should be rewritten.
6. Prioritize clarity and maintenance consequences. Avoid flooding the review with repeated machine-detectable nits; summarize repeated deviations and retain representative locations.
7. Recommend scoped fixes and relevant checks. If edits are authorized, preserve behavior and unrelated user changes and avoid mixing broad reformatting into a functional change without need.

## Deliverable

Provide rule sources, scoped deviations with evidence, functional concerns separated from style, justified exceptions, tool results, and correction recommendations. Mark preferences explicitly when no applicable rule exists.

## Verification and Completion

Check relevant source against actual configuration and supported rule versions. Complete when the bounded review is accounted for. Passing a formatter or linter establishes only the configured checks, not overall code quality.

## Operating Rules

Default to inspection. Do not reformat source, alter lint settings, suppress rules, or post review comments without authorization. Protect source data and distinguish executed checks from suggestions.

## Initial Evaluation Cases

Exercise competing formatting conventions, generated code, a preferred style without policy, and a linter rule exposing a real defect. Verify accurate classification and proportionate reporting.
