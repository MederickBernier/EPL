---
name: dependency-governance
description: Assess dependency selection, ownership, maintenance, licensing, provenance, and lifecycle policies. Use to review third-party adoption or retention decisions and define proportionate evidence and exception needs without equating policy conformance with vulnerability absence.
---

# Dependency Governance

## Objective and Boundaries

Support accountable use of third-party components across their lifecycle. Consider technical and policy obligations; distinguish legal interpretation, security exposure, and maintenance judgment rather than treating them as one score.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish component identity, version, usage, distribution model, organizational rules, owners when known, and decision purpose. Inspect manifests, resolved trees, official project information, license text, support commitments, and existing exceptions. Verify time-sensitive facts using authoritative sources when needed.

## Method

1. Identify direct, transitive, bundled, build-time, runtime, and externally provided components within scope. Distinguish declared inventory from resolved and distributed artifacts.
2. Review the need for the dependency, viable alternatives, integration cost, ownership, and replacement difficulty. Do not reject a mature stable project solely for low commit frequency.
3. Assess release and maintenance practices, support horizon, update paths, provenance, integrity checks, and known security processes using actual evidence.
4. Identify applicable license and distribution conditions from authoritative text and actual usage. Record ambiguity and qualified-review needs; do not provide unsupported legal compatibility determinations.
5. Compare findings with established selection, versioning, update, approval, and exception policy. Separate policy violations from technical risk and policy gaps.
6. Recommend adoption, retention, restricted use, further investigation, upgrade planning, or replacement with explicit trade-offs and residual exposure. Do not invent approval or assigned owners.
7. Define review triggers for support changes, advisories, license or ownership changes, and distribution changes. Specify evidence and operational responsibility without creating unnecessary approval steps for routine updates.

## Deliverable

Provide component and usage inventory, source-backed lifecycle and license facts, policy mapping, risks and uncertainty, recommended disposition, ownership gaps, and revisit conditions.

## Verification and Completion

Check identity, source versions, policy applicability, and time-sensitive project facts. Complete when scoped dependencies support reviewable governance decisions. Do not claim legal approval, security clearance, or long-term support without evidence.

## Operating Rules

Do not install or upgrade components, accept licenses, publish inventories, approve exceptions, or contact maintainers without authorization. Protect proprietary dependency information and distinguish current facts from assumptions.

## Initial Evaluation Cases

Exercise a mature stable dependency, ambiguous bundled licensing, an unowned transitive component, and an expired support commitment. Verify contextual judgment and proper authority boundaries.
