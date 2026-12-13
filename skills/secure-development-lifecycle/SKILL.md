---
name: secure-development-lifecycle
description: Integrate proportionate security activities into product discovery, design, implementation, verification, release, operation, and retirement. Use to improve lifecycle responsibilities, security checkpoints, evidence flow, and vulnerability handling within an existing delivery process.
---

# Secure Development Lifecycle

## Objective and Boundaries

Make security work part of actual product delivery with clear responsibilities and useful evidence. Adapt the existing process rather than building a parallel bureaucracy or claiming certification from process documentation.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without requiring or automatically invoking other EPL skills.

## Inputs

Establish product types, release cadence, existing workflow, team capacity, external suppliers, maintenance commitments, risk profile, and relevant obligations. Inspect available templates, CI configuration, decision records, test evidence, and vulnerability response practices.

Clarify missing responsibility or release authority where it blocks decisions. Propose roles without inventing assigned individuals or approved process changes.

## Method

1. Map the current lifecycle and handoffs using evidence. Distinguish documented policy from observed practice and identify existing effective controls before proposing additions.
2. Identify security needs by lifecycle stage and product risk: requirements, threat analysis, secure implementation, dependency handling, verification, release integrity, operation, update support, incident response, and retirement where applicable.
3. Define activities with purpose, trigger, responsible role, required inputs, expected evidence, and completion conditions. Keep small changes proportional while identifying changes that require deeper review.
4. Define release decisions and exception handling using established authority. Distinguish unresolved findings, approved exceptions, acceptance conditions, and verified remediation; passing a scanner is not a complete release decision.
5. Connect activities to existing tickets, reviews, CI, and release records where practical. Specify automation only where tools and ownership support it; do not require automatic execution of other skills.
6. Address post-release intake, vulnerability investigation, prioritization, fixes, customer communication responsibilities, and supported product versions. Keep contractual commitments and legal interpretations subject to verified sources and proper authority.
7. Choose a small improvement sequence based on actual gaps and team capacity. Define meaningful outcome measures such as finding recurrence or remediation delays without treating raw counts as security assurance.
8. Establish review triggers and feedback from incidents, escaped defects, product changes, and ineffective checkpoints. Remove redundant activities when evidence shows they add no value.

## Deliverable

Provide a lifecycle activity map, responsibilities and authority gaps, triggers and evidence expectations, release and exception decision flow, vulnerability response needs, and a prioritized adoption sequence. Reuse existing records and avoid unnecessary templates.

## Verification and Completion

Walk representative feature, high-risk change, urgent fix, and post-release vulnerability scenarios through the proposed process. Complete when the requested lifecycle improvements are practical and reviewable. Adoption and effectiveness require subsequent observed execution.

## Operating Rules

Do not alter CI enforcement, assign people, send messages, publish policy, or approve releases without authorization. Protect sensitive process evidence and distinguish recommendations, accepted policy, observed practice, and measured outcomes.

## Initial Evaluation Cases

Exercise a small team, an urgent security patch, an unowned release exception, and a product past normal support. Verify proportionate activities, clear authority, and realistic evidence expectations.
