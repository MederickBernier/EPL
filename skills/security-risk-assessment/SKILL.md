---
name: security-risk-assessment
description: Assess product security risks using threat scenarios, exposure, consequences, existing controls, and uncertainty. Use to prioritize treatment options and prepare explicit residual-risk decisions without inventing numerical precision or accepting risk without authority.
---

# Security Risk Assessment

## Objective and Boundaries

Support a defensible decision about a bounded security risk. Separate technical assessment, treatment recommendation, and authorized acceptance. Consider business and physical consequences where supported without claiming a specialist safety or legal determination.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish assets, threat scenarios, product baseline, deployment context, relevant incidents, control evidence, organizational risk criteria, and decision authority when known. Inspect underlying evidence rather than relying only on inherited severity labels.

Ask about missing consequence or acceptance criteria when they materially change the decision. Continue conditional assessments and keep absent ownership explicit.

## Method

1. Define each scenario with actor, prerequisites, vulnerable behavior, affected asset, and consequence. Separate root risks from duplicate manifestations and distinguish confirmed weaknesses from uncertain exposure.
2. Establish the assessment method and rating meanings before applying them. Use the organization's supported criteria when available; otherwise explain qualitative criteria without presenting a new scale as approved policy.
3. Assess exposure and plausibility using access, privileges, attack complexity, deployment prevalence, effective controls, and available incident evidence. Do not invent probability or multiply ordinal labels into apparently precise measurements.
4. Assess consequences for confidentiality, integrity, availability, business operations, privacy, and physical behavior as applicable. Keep supported outcomes distinct from speculative worst-case chains.
5. Evaluate controls using actual implementation and verification evidence. Where useful, distinguish risk before controls, current risk, and forecast residual risk after proposed treatment; unimplemented controls cannot reduce current assessed exposure.
6. Compare treatment options such as correction, containment, reduced exposure, transfer where meaningful, or proposed acceptance. State cost uncertainty, side effects, dependencies, and verification needed to establish effectiveness.
7. Prioritize decisions and identify triggers, owners when known, and review conditions. Record acceptance only when authorized evidence supports it, including scope and conditions; do not fabricate approval or expiry dates.
8. Test sensitivity to material assumptions. Explain which missing evidence could change the ranking or prevent a reliable conclusion.

## Deliverable

Provide scenario-based risk records with evidence, rating rationale, uncertainty, existing controls, treatment options, recommended action, residual-risk assumptions, and decision status. Separate vendor severity, technical exploitability, and business risk.

## Verification and Completion

Check rating consistency and trace conclusions to evidence. Complete when scoped risks support reviewable treatment decisions or have precise information gaps. A completed assessment does not establish risk acceptance or implemented treatment.

## Operating Rules

Default to analysis. Do not change controls, contact others, publish risk registers, or accept organizational risk without authorization. Protect sensitive evidence and distinguish observed controls from planned ones and completed checks from proposals.

## Initial Evaluation Cases

Exercise a high-severity advisory with low contextual exposure, uncertain physical consequences, an unimplemented mitigation, and acceptance without a named authority. Verify transparent uncertainty and accurate decision status.
