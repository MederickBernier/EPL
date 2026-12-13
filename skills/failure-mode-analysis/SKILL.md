---
name: failure-mode-analysis
description: Systematically examine how a product, component, or process could fail and what those failures would cause. Use for prospective failure-mode and effects analysis, existing-control assessment, and prioritization of prevention, detection, and recovery work.
---

# Failure Mode Analysis

## Objective and Boundaries

Build a prospective, bounded account of failure modes, effects, and controls. Distinguish potential modes from observed incidents and specialist safety assurance; a completed table does not establish exhaustive coverage or certified risk reduction.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish functions, component boundaries, baseline, operating modes, dependencies, expected guarantees, and assessment purpose. Inspect architecture, contracts, known failures, operational evidence, and any organizational rating method.

Clarify relevant physical or safety effects and specialist needs without inventing domain conclusions. Continue technical analysis within available competence and evidence.

## Method

1. Decompose the scoped system by functions and operating modes at a consistent level. Include startup, normal work, degraded operation, maintenance, and shutdown where relevant.
2. Identify how each function could fail: absent, incorrect, delayed, duplicated, out of order, partially completed, or uncontrolled as applicable. Select modes relevant to actual behavior rather than copying every category everywhere.
3. Separate initiating causes, failure modes, local effects, downstream effects, and final consequences. Include common-cause and dependent failures where evidence supports them; do not assume component failures are independent.
4. Record existing prevention, detection, containment, and recovery controls. Distinguish verified effectiveness from documented intent and proposed actions.
5. Assess consequence, occurrence evidence, and detectability using an established method if available. Explain qualitative judgments and uncertainty. If reporting a risk-priority number, preserve its assumptions and do not let ordinal arithmetic hide severe consequences.
6. Prioritize actions by supported risk and practical benefit. Identify the responsible role when known, acceptance evidence, dependencies, and residual exposure; do not invent assigned owners or approved acceptance.
7. Test important rows against concrete scenarios and known incidents. Identify omitted interactions and disagreement requiring further investigation or domain review.
8. Define revision triggers for design, environment, control, or operational changes. Keep forecast benefits separate from verified post-action outcomes.

## Deliverable

Provide a failure-mode table with function, mode, cause or precondition, effects, existing controls and evidence, prioritization rationale, proposed action, verification, and unknowns. State scope, rating definitions, and review status.

## Verification and Completion

Check cause-mode-effect distinctions, control status, and consistency of ratings. Complete when the bounded analysis supports action decisions with gaps explicit. Do not claim predicted modes occurred or proposed controls reduced current risk.

## Operating Rules

Default to analysis. Do not inject faults, alter physical devices, change production, assign work externally, or approve safety or risk decisions without authorization and appropriate authority. Protect sensitive evidence and never fabricate measurements.

## Initial Evaluation Cases

Exercise partial completion, a common-cause dependency failure, a proposed control mistaken for existing protection, and ordinal scores masking a severe effect. Verify causal clarity and defensible prioritization.
