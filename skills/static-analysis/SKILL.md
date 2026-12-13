---
name: static-analysis
description: Discover, execute, and interpret static source analyzers within a bounded codebase. Use for SonarQube, Roslyn analyzers, SpotBugs, or other available tools when collecting findings and assessing rule applicability, analysis coverage, and limitations.
---

# Static Analysis

## Objective and Boundaries

Collect reproducible analyzer evidence and interpret it in context. Focus on analysis execution and findings; do not automatically remediate, suppress, publish, or treat tool success as proof of correctness.

Version: 0.1.0-draft. Initial tooling priorities: SonarQube, Roslyn analyzers, and SpotBugs where available. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect repository instructions, languages, build configuration, existing analyzer settings, tool versions, credentials requirements, and available reports. Establish source revision and requested scope. Prefer existing project configuration over a speculative new setup.

## Method

1. Determine tool availability and applicability to actual languages, runtime versions, and source types. Separate local execution, remote report retrieval, and hosted scanning.
2. Inspect the analysis boundary: included projects, exclusions, generated code, rule profiles, dependency resolution, build prerequisites, and incremental or full scan behavior.
3. Check command side effects, including build scripts, network access, source upload, report publication, and external project changes. Use only authorized execution and disclosure scope.
4. Run the bounded analysis or retrieve an existing authorized report. Record revision, tool and rule versions, configuration, command, execution status, and report provenance without exposing tokens.
5. Confirm analyzed sources and errors. Distinguish successful execution, partial analysis, skipped projects, unavailable rules, stale results, and no findings.
6. Interpret material findings against code, callers, rule intent, and runtime behavior. Separate analyzer claims from validated defects and unresolved suspicions; retain precise source locations and evidence.
7. Report priority and next investigation steps proportionate to supported impact. Preserve rule identifiers and tool severity separately from contextual risk.

## Deliverable

Provide analysis provenance, scope and exclusions, execution results, findings with validation status, and coverage limits. Identify unavailable checks and configuration problems that weaken conclusions.

## Verification and Completion

Check freshness, source correspondence, and representative findings. Complete when the requested analysis is accounted for, including failures or partial coverage. Do not report an empty or failed scan as a clean result.

## Operating Rules

Do not install tools, upload proprietary source, alter quality gates, suppress rules, or change remote projects beyond authorization. Treat reports as evidence, protect credentials and source data, and distinguish executed checks from proposals.

## Initial Evaluation Cases

Exercise a valid scan, a stale report, skipped projects, and a finding contradicted by caller constraints. Verify honest coverage and separation of tool claims from established defects.
