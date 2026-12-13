---
name: input-validation-review
description: Review input parsing, validation, normalization, and use across trust boundaries. Use to investigate injection, malformed data, resource abuse, ambiguous encodings, or checks that fail to enforce domain and security constraints at the responsible boundary.
---

# Input Validation Review

## Objective and Boundaries

Assess whether externally influenced data is interpreted and used safely. Distinguish validation from parameterization, output encoding, authorization, and safe APIs; validation alone cannot substitute for those controls.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish input sources, parsers, schemas, trust boundaries, domain constraints, sensitive operations, and runtime or framework versions. Include files, messages, persisted data, environment values, and indirect external influence where relevant.

## Method

1. Trace raw input through decoding, parsing, normalization, validation, transformation, storage, and sensitive use. Identify alternate entry points and validation bypasses.
2. Define expected structure, types, lengths, ranges, units, permitted values, and cross-field rules from supported contracts. Do not invent business restrictions to eliminate uncertainty.
3. Examine absent, null, empty, duplicate, malformed, oversized, nested, and unexpected fields as applicable. Check numeric overflow, Unicode or encoding ambiguity, and parser discrepancies where they affect enforcement.
4. Verify ordering of canonicalization and checks against actual sink semantics. Check later transformations and races that could invalidate an earlier result; normalization is not automatically safe or lossless.
5. Evaluate controls at sensitive sinks: parameterized queries, safe process invocation, contextual output encoding, constrained paths, or explicit deserialization contracts. Explain why an allowlist or regex does or does not address the actual mechanism.
6. Check rejection behavior, bounded resource use, and absence of unauthorized partial side effects. Verify server or authoritative enforcement rather than relying on client checks.
7. Validate important findings with bounded synthetic cases or focused inspection. Identify acceptance uncertainty and effective downstream defenses.

## Deliverable

Provide input paths, enforced and missing constraints, findings with location and causal mechanism, relevant sink controls, supported consequences, and recommended verification. Separate confirmed bypasses from untested possibilities.

## Verification and Completion

Check normal inputs as well as material invalid classes and final sink behavior. Complete when scoped paths and limits are reported. Do not claim all input attacks are prevented from a validation checklist alone.

## Operating Rules

Default to review. Do not flood services, upload harmful files, modify production data, or edit code without authorization. Use isolated synthetic fixtures, protect sensitive inputs, and distinguish observed results from proposed tests.

## Initial Evaluation Cases

Exercise client-only validation, parameterized queries with valid unusual text, normalization mismatch, and rejection after a side effect. Verify mechanism-specific conclusions rather than blanket sanitization advice.
