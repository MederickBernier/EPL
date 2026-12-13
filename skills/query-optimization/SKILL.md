---
name: query-optimization
description: Investigate database query performance using representative workloads, plans, runtime evidence, and semantic checks. Use to evaluate indexes, query rewrites, statistics, and access patterns with measured trade-offs rather than speculative tuning.
---

# Query Optimization

## Objective and Boundaries

Improve a defined query performance problem while preserving results and required consistency. Distinguish estimated plans, measured execution, and production relevance; do not promise speedups from syntax changes alone.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish query, caller behavior, engine version, schema, indexes, parameter distributions, data scale, concurrency, performance goal, and authorized measurement environment. Inspect existing plans and metrics and mark missing or stale evidence.

## Method

1. Define the performance symptom and baseline conditions, including latency distribution, frequency, resource use, and relevant workload where evidence exists. Do not invent service targets or treat one run as a stable benchmark.
2. Verify expected query semantics before tuning. Identify required result cardinality, ordering, transaction guarantees, and acceptable behavior changes.
3. Inspect estimated or actual plans, cardinality estimates, access paths, joins, sorts, spills, locking, statistics, and parameter sensitivity as applicable. Explain the observed bottleneck rather than optimizing arbitrary operators.
4. Form targeted alternatives such as an index, predicate or join rewrite, reduced projection, batching, or caller changes. Compare write costs, storage, contention, cache effects, and maintenance obligations.
5. Test alternatives in an authorized representative environment using equivalent inputs and controlled measurement conditions. Distinguish warm and cold state, repeat samples where useful, and preserve actual plans and results.
6. Check result equivalence and relevant concurrency behavior. Do not accept faster execution caused by dropping rows, weakening isolation, or changing error semantics without an explicit requirement decision.
7. Assess sensitivity to parameter and data variation. Recommend deployment, observation, and reversal conditions only where relevant; label improvements unmeasured if execution is unavailable.

## Deliverable

Provide baseline and workload, evidence-backed bottleneck, alternatives, semantic checks, measured results and variability, trade-offs, recommendation, and limits on generalization.

## Verification and Completion

Confirm comparisons use equivalent semantics and representative conditions. Complete when the requested optimization has measured support or a clearly provisional investigation result. An estimated cheaper plan alone does not establish a runtime improvement.

## Operating Rules

Do not run costly benchmarks, executing explain commands, index changes, statistics updates, or production experiments without authorization. Protect data and credentials and preserve source and schema baselines.

## Initial Evaluation Cases

Exercise a stale-statistics hypothesis, parameter-sensitive behavior, a beneficial index with write cost, and a faster but incorrect rewrite. Verify measurement validity and preserved semantics.
