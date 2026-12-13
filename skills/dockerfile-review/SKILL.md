---
name: dockerfile-review
description: Review Dockerfiles and build context for image correctness, reproducibility, efficiency, and security. Use to assess build stages, dependency acquisition, secret exposure, cache behavior, runtime contents, identity, and entrypoint semantics.
---

# Dockerfile Review

## Objective and Boundaries

Assess how a Dockerfile produces the intended runtime image. Distinguish build-time behavior, final image contents, and runtime configuration; a small image or passing lint is not proof of correctness or security.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect Dockerfile stages, build context and ignore rules, dependency manifests, build scripts, base image identities, target architecture, builder features, and runtime requirements. Verify version-sensitive instructions against authoritative documentation when needed.

## Method

1. Trace each stage's inputs, commands, outputs, and copied artifacts. Identify the requested build target and files that actually reach the final image.
2. Assess base image and dependency resolution, pinning strategy, update process, architecture, integrity checks, and reproducibility assumptions. Do not assume a fixed digest guarantees current security or a mutable tag guarantees identical builds.
3. Examine context leakage, copied credentials, build arguments, environment variables, logs, cached layers, and secret mounts. Removing a file later does not necessarily remove it from earlier image layers.
4. Review dependency installation and command behavior, including lockfiles, failure handling, caching, permissions, and network or script execution. Explain stale-cache and rebuild consequences without blanket cache disabling.
5. Check runtime libraries, artifacts, user identity, writable paths, working directory, entrypoint and command composition, signal delivery, and platform compatibility.
6. Evaluate build performance and image size only in relation to actual needs. Keep debugging, compatibility, provenance, and maintenance trade-offs explicit; do not remove required runtime components to minimize size.
7. Validate findings with safe static inspection or authorized isolated builds and image inspection. Confirm that the build target and environment match the reported results.

## Deliverable

Provide findings with stage or instruction locations, triggering conditions, consequences, correction options, build or inspection evidence, and unverified runtime assumptions.

## Verification and Completion

Check final artifacts and retained layers where relevant rather than reasoning solely from the last stage's visible filesystem. Complete when scoped build and runtime-image concerns are assessed. Label unbuilt proposals and uninspected base images explicitly.

## Operating Rules

Do not run untrusted build scripts, upload contexts, publish images, expose credentials, or alter shared builders without authorization. Preserve user changes and report actual builds separately from suggested commands.

## Initial Evaluation Cases

Exercise a secret deleted in a later layer, a wrong multi-stage target, stale dependency caching, and an entrypoint that mishandles signals. Verify stage-aware reasoning.
