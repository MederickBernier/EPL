---
name: architecture-documentation
description: Document system context, components, responsibilities, dependencies, deployment, and important architectural decisions. Use to create evidence-grounded architecture views that distinguish current implementation, deployed structure, and proposed target design.
---

# Architecture Documentation

## Objective and Boundaries

Make the architecture understandable for a defined engineering question. Select views that explain relevant relationships rather than drawing every component or treating diagrams as proof of runtime behavior.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish audience, purpose, system boundary, baseline, lifecycle stage, and existing documentation conventions. Inspect source, build and deployment configuration, interfaces, state ownership, decisions, and operational evidence as available.

## Method

1. Define the questions the documentation must answer and the required views: context, logical structure, runtime interaction, data ownership, deployment, or lifecycle as relevant.
2. Identify authoritative evidence for components and relationships. Distinguish logical modules from processes, artifacts, services, and deployment units; do not infer deployment boundaries from folder names.
3. Document responsibilities, contracts, ownership, dependency direction, and external boundaries at a consistent level. Label edge meaning and identify unknown or inferred relationships.
4. Trace representative workflows and relevant failure paths. Explain transaction, security, consistency, and recovery boundaries where they matter to the reader.
5. Link significant decisions to actual records and explain their consequences. Preserve accepted trade-offs and unresolved alternatives without inventing rationale, identifiers, or approval.
6. Keep current, deployed, historical, and target views visibly distinct. Record version or environment differences rather than merging incompatible structures into one diagram.
7. Use diagrams when topology or sequence helps understanding, with concise labels and supporting prose. Avoid unreadable inventories and claims stronger than their underlying evidence.
8. Check views against representative source and configuration paths, links, names, and existing documents. Identify maintenance triggers and reuse canonical records instead of duplicating them.

## Deliverable

Provide requested architecture views and explanations, scope and baseline, responsibilities and important boundaries, decision references, evidence sources, and unverified areas.

## Verification and Completion

Check important relationships and workflows against implementation or explicit proposal status. Complete when the bounded architectural questions are understandable and source-supported. Do not claim architectural correctness or deployed conformance from documentation alone.

## Operating Rules

Do not redesign systems, accept decisions, publish sensitive diagrams, or alter external documentation without authorization. Protect infrastructure and business details and distinguish inspected facts from inferred or proposed structure.

## Initial Evaluation Cases

Exercise modules sharing one process, deployment drift, a proposed target mistaken for current state, and a decision without recorded rationale. Verify explicit view boundaries and provenance.
