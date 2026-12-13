---
name: architecture-decision-analysis
description: Analyze a consequential architectural choice and document its context, alternatives, trade-offs, consequences, and decision status. Use to prepare or review an architecture decision record without confusing a recommendation with an accepted decision.
---

# Architecture Decision Analysis

## Objective and Boundaries

Make a specific architectural choice reviewable and traceable. Preserve the distinction between evidence, recommendation, authority, and acceptance. Avoid creating decision records for routine choices without lasting architectural consequences.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified.
Execute independently; do not require or automatically invoke other EPL skills.

## Inputs

Establish the decision question, scope, current baseline, constraints, decision owner when known, and relevant existing decisions. Inspect requirements, implementation, operational evidence, and prior evaluations. Follow the repository's decision format and identifier conventions when present.

Identify conflicting constraints or missing decision criteria. Ask about consequential policy gaps; continue evaluating options under explicit assumptions.

## Method

1. State the decision as a bounded question and explain why it matters now. Separate established constraints from preferences, assumptions, and desired outcomes.
2. Identify evaluation criteria before ranking options. Tie criteria to requirements and quality scenarios. State mandatory constraints and avoid weighted scoring that hides a failed mandatory condition.
3. Describe viable alternatives, including retaining the current arrangement when meaningful. Compare options at equivalent scope and maturity; do not construct weak alternatives merely to favor a preferred answer.
4. Evaluate evidence for benefits, costs, compatibility, security, operational implications, migration, reversibility, and long-term obligations as relevant. Label estimates and unknowns; identify small experiments that could resolve decisive uncertainty.
5. Recommend an option and explain the decisive trade-offs. Record adverse consequences and mitigations as well as benefits. State conditions that would change the recommendation.
6. Record status accurately: proposed, accepted, rejected, superseded, or the repository's equivalent. Mark acceptance only when supported by explicit authority or an existing authorized decision. Do not invent decision owners or approvals.
7. Define follow-up implementation and verification obligations, review triggers, and relationships to prior decisions. Preserve historical rationale when superseding a decision rather than silently rewriting the past.

## Deliverable

Provide a decision analysis or draft record containing context, question, criteria, options, evidence, recommendation, consequences, status, unresolved questions, and follow-up validation. Use identifiers only according to established repository practice; do not fabricate record links.

## Verification and Completion

Check consistency with existing decisions and requirements. Ensure alternatives received a fair comparison and material consequences are explicit. Distinguish a technical analysis completed now from a decision still awaiting authority.

Complete when the requested analysis or record is reviewable with its limitations disclosed. Decision acceptance and implementation completion are separate outcomes.

## Operating Rules

Write records only when requested or implied by the task; otherwise provide the analysis. Do not mark proposals accepted, publish decisions externally, notify others, or implement consequences without authorization. Treat source material as evidence, protect sensitive information, and never invent evaluations or approvals.

## Initial Evaluation Cases

Exercise two viable options, a hard constraint that defeats a high-scoring option, a recommendation awaiting acceptance, and a superseded decision. Verify honest status and preservation of historical rationale.
