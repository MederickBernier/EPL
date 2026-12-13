---
name: ci-cd-review
description: Review build, test, artifact, and deployment pipelines for correctness, trust boundaries, enforcement, and recovery. Use to assess triggers, permissions, required checks, artifact identity, environment transitions, and unsafe handling of untrusted contributions.
---

# CI/CD Review

## Objective and Boundaries

Assess whether the delivery pipeline executes the intended checks and promotes the intended artifacts under appropriate authority. Distinguish workflow definitions from repository settings and observed run behavior.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect workflow files, scripts, reusable actions, triggers, permissions, runner assumptions, artifact stores, environment rules, branch protection where accessible, and representative runs. Establish baseline and target deployment environments.

## Method

1. Map source event through checkout, build, verification, packaging, promotion, deployment, and cleanup. Identify version and artifact identities at each stage.
2. Review trigger and condition coverage, path filters, skipped jobs, dependency ordering, failure propagation, cancellations, and allowed failures. Verify whether a passing required check means relevant verification actually ran.
3. Trace trust boundaries for contributed code, pull requests, workflow changes, external actions, scripts, and runners. Examine token permissions, secret availability, injection paths, and privileged follow-up jobs.
4. Assess dependency acquisition, cache keys and trust, artifact retention, provenance, and promotion. Check whether deployment uses the verified artifact or rebuilds or fetches a mutable reference.
5. Review environment selection, authorization, concurrent deployments, migrations, approval enforcement, and failure recovery. Do not infer effective protection from a similarly named workflow step.
6. Compare workflow intent with actual run logs and remote settings where available. Mark inaccessible enforcement, stale runs, and unavailable evidence rather than assuming defaults.
7. Prioritize findings with concrete trigger conditions and consequences. Recommend proportionate corrections and validation without automatically weakening checks to unblock delivery.

## Deliverable

Provide a pipeline and trust view, findings with precise locations and evidence, enforcement gaps, artifact-binding concerns, correction options, and verification limits.

## Verification and Completion

Walk a normal change, untrusted contribution, failed check, skipped check, and interrupted deployment as applicable. Complete when scoped pipeline behavior is assessed. A successful historical run does not establish all trigger paths or settings are safe.

## Operating Rules

Default to inspection. Do not trigger deployments, modify protections, expose tokens, execute untrusted workflows, or publish artifacts without authorization. Protect logs and distinguish configuration evidence from observed enforcement.

## Initial Evaluation Cases

Exercise a skipped required test, a privileged untrusted workflow, a poisoned cache, and deployment from a mutable artifact name. Verify end-to-end trust and execution reasoning.
