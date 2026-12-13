---
name: integration-testing
description: Implement and run tests of interactions across components, databases, protocols, or external dependencies. Use to verify real contracts, configuration, serialization, persistence, transaction behavior, and relevant failure recovery at an explicitly defined integration boundary.
---

# Integration Testing

## Objective and Boundaries

Verify that selected components work together through their actual integration mechanisms. State which boundaries are real and which are simulated. Focus on implementing and executing tests; a broad integration strategy alone is a different deliverable.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Inspect contracts, callers and providers, configuration, deployment assumptions, dependency versions, schemas, existing tests, and environment instructions. Establish authorized test resources, credentials handling, network restrictions, data ownership, and cleanup responsibilities.

Ask when environment ownership or expected behavior is unclear. Continue safe preparation without contacting an unapproved system or assuming a production endpoint is a test target.

## Method

1. Define the integration boundary and the behavior requiring real interaction. Record participating versions, configuration, schema state, and any known differences from deployment.
2. Select an isolated environment matching the relevant semantics. Use real dependencies or suitable ephemeral instances where feasible. Explain where an emulator or stub may differ, especially for transactions, collation, locking, authentication, or delivery guarantees.
3. Create minimal representative data with unique ownership or namespaces. Establish readiness through bounded observable checks rather than fixed sleeps. Design cleanup to run after failures without deleting unrelated resources.
4. Exercise the actual adapter, serialization, query, protocol, or composition path under test. Avoid bypassing the boundary through direct fixture manipulation when that would conceal the target defect.
5. Verify successful interactions and applicable contract errors, rollback, timeouts, duplicate delivery, retry, or partial-failure outcomes. Inject failures only within the controlled environment and scope.
6. Observe externally meaningful results, including persisted state or messages where relevant. Synchronize asynchronous assertions with bounded condition-based waits and diagnostic timeouts; distinguish acceptance from completed processing.
7. Run the relevant tests, retain useful sanitized evidence, and confirm test discovery and environment identity. Investigate failures without automatically attributing them to infrastructure.
8. Verify cleanup and resource release. Report configuration differences, simulated boundaries, unavailable cases, and residual resources requiring action.

## Deliverable

Provide test implementation, environment and dependency requirements, exercised contracts, setup and cleanup behavior, execution results, and limitations. Explain what this evidence establishes beyond unit-level checks.

## Verification and Completion

Confirm that tests actually traverse the declared integration boundary and assert the final effects relevant to the contract. Assess whether reused state, stale messages, permissive stubs, or test ordering could cause false success.

Complete when the requested tests have run in the disclosed environment and results and cleanup are accounted for. Mark blocked or simulated coverage explicitly; passing integration tests do not establish all deployment configurations work.

## Operating Rules

Use only authorized resources and appropriately sanitized data. Do not contact production, migrate shared databases, run destructive fault injection, or install dependencies outside scope. Protect credentials and sensitive logs. Distinguish observed results from proposed scenarios.

## Initial Evaluation Cases

Exercise real persistence, serialization incompatibility, asynchronous completion, and a failed test requiring cleanup. Verify real boundary traversal, bounded waits, and isolation from unrelated resources.
