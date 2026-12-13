---
name: mutation-testing
description: Evaluate test sensitivity by introducing controlled code mutations and analyzing whether relevant tests detect them. Use to investigate weak assertions and verification gaps, interpret surviving mutants, and improve tests without treating mutation scores as proof of correctness.
---

# Mutation Testing

## Objective and Boundaries

Determine which plausible implementation perturbations existing tests can detect and why others survive. Use controlled, bounded execution and classify results before changing tests or reporting a score.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Inspect target code, contracts, relevant tests, baseline test results, mutation-tool and runtime versions, build configuration, and available compute budget. Identify generated code, unsafe side effects, environment-sensitive tests, and exclusions.

Confirm mutation can occur in an isolated worktree, temporary build output, or tool-managed instrumentation without overwriting user changes. Ask only when required execution or scope decisions remain unresolved.

## Method

1. Run or inspect a reliable unmutated baseline. Investigate failing or flaky tests before attributing later outcomes to mutants. Record any limits that prevent establishing a trustworthy baseline.
2. Select a bounded target and relevant mutation operators. Prioritize behavior and risks of interest; do not scan the whole repository solely to maximize a metric. Estimate execution cost and use available timeout and resource limits.
3. Configure tool isolation, test selection, exclusions, and reporting. Keep mutations out of normal source artifacts and ensure abnormal termination does not leave altered behavior behind.
4. Execute mutations and distinguish outcomes: detected by an assertion or relevant failure, survived, not covered, invalid or noncompiling, timed out, and tool error. Interpret the tool's actual classifications rather than assuming all failures are meaningful kills.
5. Investigate important survivors using the original contract, reachable inputs, and assertions. Separate test gaps, unreachable behavior under valid preconditions, equivalent mutants, intentional semantics, and unresolved cases. Do not label a mutant equivalent merely because it is difficult to kill.
6. Strengthen tests only when a mutant exposes a meaningful missing behavior check. Assert the contract; do not couple tests to arbitrary implementation details or change intended semantics merely to improve the score.
7. Rerun the relevant tests and targeted mutants after meaningful changes. Verify the unmutated implementation remains intact and report excluded, invalid, timed-out, and unresolved cases separately.
8. Interpret aggregate scores using the tool's denominator and configuration. Explain selection and exclusions; do not compare incompatible runs as if they measured the same population.

## Deliverable

Provide baseline evidence, tool and configuration, target scope and exclusions, classified results, important survivor analyses, justified test improvements, rerun outcomes, and cleanup status. Report score definitions and limitations if including metrics.

## Verification and Completion

Check that purported detections relate to the mutated behavior rather than unrelated environment failure. Confirm restoration or isolation of altered code. Preserve evidence needed to reproduce material survivors.

Complete when the bounded run is accounted for and important results are explained or explicitly unresolved. A high mutation score is not evidence of complete requirements coverage or absence of defects.

## Operating Rules

Use only authorized, isolated execution and bounded resources. Do not mutate production or perform destructive cleanup of unrelated paths. Preserve user changes, protect sensitive artifacts, and never convert tool errors or unsupported exclusions into passing evidence.

## Initial Evaluation Cases

Exercise a meaningful surviving mutant, an equivalent mutant claim, an uncovered mutation, and a timeout or unrelated test failure. Verify correct classification and that score improvement follows behavior-sensitive assertions.
