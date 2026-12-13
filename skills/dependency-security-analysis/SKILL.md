---
name: dependency-security-analysis
description: Assess security risks from direct and transitive dependencies using actual resolved versions, authoritative advisories, configuration, and usage. Use to evaluate component exposure and remediation options without treating a scanner match as demonstrated exploitation.
---

# Dependency Security Analysis

## Objective and Boundaries

Identify vulnerable or security-relevant third-party components and assess actual applicability. Focus on component risk; a complete build provenance or supplier integrity assessment requires a separately bounded scope.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect manifests, lockfiles, resolved trees, deployed artifacts, SBOMs, runtime versions, scanner reports, and configuration. Establish baseline and environment. Verify current advisory and fix information through authoritative sources when needed.

## Method

1. Establish component identity and actual version, including transitive paths, shaded or bundled copies, native dependencies, development tools, and runtime-provided components where in scope.
2. Compare resolved inventory with deployed evidence. Record missing lockfiles, stale SBOMs, uncertain package identity, and inaccessible artifacts rather than assuming manifest declarations describe production.
3. Match authoritative advisories by ecosystem, affected range, platform, feature, and prerequisites. Preserve advisory identifiers, source dates, and disagreements.
4. Trace relevant usage and exposure. Distinguish an affected component, reachable vulnerable feature, effective compensating control, and unverified exploitability. Development-only components may still affect build integrity.
5. Prioritize by supported consequence, exposure, privileges, deployed context, and uncertainty. Retain vendor severity separately from contextual assessment.
6. Compare supported fixes, targeted upgrades, configuration mitigation, replacement, or temporary containment. Check fixed-version evidence, transitive resolution, compatibility, and remaining copies; avoid assuming newest means safe.
7. Recommend focused verification and inventory refresh after changes. Report actual scans and tests separately from planned remediation and unresolved risk acceptance.

## Deliverable

Provide inventory provenance, affected components and dependency paths, advisory sources, applicability and exposure, contextual priority, remediation options, and verification limits. Include unsupported or abandoned components only with evidence and a concrete security consequence or uncertainty.

## Verification and Completion

Check component identity and important advisory conditions against actual artifacts. Complete when scoped dependencies have supported dispositions or explicit unknowns. No scanner findings does not establish an uncompromised or vulnerability-free dependency set.

## Operating Rules

Default to inspection and authorized scans. Do not install upgrades, execute dependency scripts, upload proprietary inventories, or change remote settings without authorization. Protect credentials and report evidence faithfully.

## Initial Evaluation Cases

Exercise a vulnerable transitive library, an advisory for a different package, a stale deployed inventory, and an exploitable build-only tool. Verify identity, applicability, and context-sensitive prioritization.
