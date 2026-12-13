---
name: static-analysis-remediation
description: Correct validated static-analysis findings while preserving application contracts. Use to remediate SonarQube, Roslyn, SpotBugs, or other analyzer issues with mechanism-specific changes, focused verification, and explicit handling of false positives or unsupported fixes.
---

# Static Analysis Remediation

## Objective and Boundaries

Remove the actual defect or justified maintenance problem behind a finding. Preserve intended behavior and avoid mechanical edits whose only objective is analyzer silence.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect finding identifiers, rule versions, baseline source, relevant code and callers, existing tests, analyzer configuration, and repository instructions. Confirm implementation authorization and preserve unrelated working-tree changes.

## Method

1. Validate the finding against actual behavior and rule intent. Distinguish a real defect, a maintainability concern, a false positive, and incomplete evidence before editing.
2. Establish preservation obligations and relevant failure cases. Identify the causal mechanism rather than selecting the first suggested quick fix.
3. Choose a minimal coherent correction compatible with actual runtime and library versions. For related findings, confirm their shared mechanism before applying a batch transformation.
4. Implement the correction and necessary caller or contract updates. Do not swallow errors, weaken validation, introduce silent defaults, or change side-effect ordering merely to satisfy a rule.
5. Add meaningful regression protection where risk justifies it and run relevant tests or build checks. Verify legitimate behavior and the previously defective path.
6. Rerun the relevant analyzer when available. Distinguish defect correction, analyzer clearance, newly introduced findings, and a scan that could not execute.
7. Inspect the final diff and account for each requested finding. Recommend suppression only for a supported exceptional case, with scope, rationale, and revisit conditions; do not suppress without authorization.

## Deliverable

Provide finding-to-change mapping, root mechanism, implemented correction, compatibility effects, verification results, analyzer status, and unresolved items. Separate fixed findings from false positives and deferred work.

## Verification and Completion

Confirm the correction addresses the original mechanism and preserves required behavior. Complete when scoped changes and relevant checks are accounted for. If the analyzer cannot rerun, state clearance is unverified even when code-level evidence supports the fix.

## Operating Rules

Stay within authorized changes and environments. Do not modify global profiles, quality gates, production configuration, or unrelated code to obtain a passing report. Treat analyzer output as evidence, protect sensitive data, and report actual results.

## Initial Evaluation Cases

Exercise a real defect, a misleading quick fix, a false positive, and a batch with superficially similar findings. Verify behavior preservation and separate analyzer clearance from actual correctness.
