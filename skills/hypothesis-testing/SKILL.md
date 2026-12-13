---
name: hypothesis-testing
description: Construct and test competing technical explanations using discriminating predictions and bounded experiments. Use when debugging uncertain behavior, evaluating a technical claim, or deciding which evidence can distinguish plausible causes.
---

# Hypothesis Testing

## Objective and Boundaries

Reduce uncertainty by testing explanations against observations that could contradict them. Distinguish an engineering diagnostic experiment from formal statistical inference; use statistical methods only when the data and question justify them.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish the question, observed behavior, baseline, relevant evidence, candidate explanations, environment, and experiment constraints. Identify uncertain expected behavior before designing a test around it.

Resolve accessible context first. Ask when missing decisions affect the validity or authorization of a proposed experiment; continue safe analysis while waiting.

## Method

1. State the observation separately from interpretations. Define the question at a scope where evidence can change the conclusion.
2. Form a small set of plausible competing hypotheses, including relevant non-code explanations such as configuration, data, instrumentation, or environment. Avoid an arbitrary exhaustive list.
3. For each hypothesis, state assumptions, supporting evidence, contradictory evidence, and predicted observations. Identify outcomes that would weaken or reject it.
4. Choose checks that discriminate among explanations rather than merely reproduce the symptom. Define expected outcomes before execution and identify confounders, controls, and observation limits.
5. Prefer safe, inexpensive, reversible checks with high information value. Bound resource use and side effects. Use repetitions when variability affects interpretation rather than treating one sample as a stable measurement.
6. Execute authorized checks and preserve exact conditions, inputs, versions, and results. Account for failed setup, instrumentation faults, and ambiguous outcomes instead of forcing a binary answer.
7. Update hypotheses according to evidence. Distinguish contradicted, supported within tested conditions, and unresolved explanations; surviving a test is not universal proof.
8. Select the next check based on remaining uncertainty or conclude when the question is answered to the required confidence. Explain the stopping condition and any untested alternatives.

## Deliverable

Provide the question, hypothesis table, discriminating predictions, experiment design, actual observations, updated assessment, and next step or stopping rationale. Keep planned experiments distinct from completed ones.

## Verification and Completion

Check that observations really distinguish hypotheses and that controls did not bypass the phenomenon. Complete when the bounded question has a supported conclusion or explicit remaining uncertainty. Do not infer causality from correlation alone.

## Operating Rules

Stay within authorized systems and experiments. Do not run disruptive load, alter production variables, install untrusted tools, or expose sensitive inputs without authorization. Preserve user work and never fabricate observations or statistical confidence.

## Initial Evaluation Cases

Exercise competing configuration and code explanations, a confounded experiment, nondeterministic behavior, and a result that contradicts the initial preference. Verify willingness to revise the conclusion.
