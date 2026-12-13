---
name: protocol-analysis
description: Analyze application protocol framing, state transitions, message meaning, timing, and failure behavior. Use for documented or legacy communication between software or devices when assessing interoperability, ambiguity, parser behavior, and compatibility.
---

# Protocol Analysis

## Objective and Boundaries

Explain a bounded protocol's observable contract and where implementations disagree or remain unknown. Distinguish documented requirements, observed traffic, and inferred behavior; a trace does not establish every valid protocol state.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish participants, protocol and firmware or software versions, transport, authorized captures, specifications, parser and encoder code, configuration, and investigation question. Use authoritative specifications where accessible and current when needed. Clarify permission before collecting live traffic or stimulating a device.

## Method

1. Define endpoints, initiator roles, connection lifecycle, framing, encoding, length rules, identifiers, checksums or integrity mechanisms, and version negotiation where relevant.
2. Map message types, field semantics, units, byte order, reserved values, correlation, sequencing, and state transitions. Preserve unknown bytes or fields instead of assigning guessed meaning as fact.
3. Trace parsing, validation, state updates, acknowledgments, and final effects. Distinguish frame receipt, command acceptance, operation completion, and reported result.
4. Examine fragmentation, concatenation, truncation, malformed lengths, duplicate or reordered frames, timeouts, reconnection, and resynchronization according to transport and protocol behavior.
5. Assess identity, authentication, authority, replay, confidentiality, and integrity where applicable. Do not confuse an error-detection checksum with cryptographic authenticity.
6. Compare specification, implementation, and observed traces for interoperability and version differences. Consider alternate explanations and capture artifacts before declaring a violation.
7. Use bounded offline decoding or isolated synthetic exchanges for verification when authorized. Avoid unsafe command replay or fuzzing of operational devices.
8. Report reconstructed rules, discrepancies, unresolved meanings, and targeted next observations with their limits.

## Deliverable

Provide protocol scope, framing and message tables, state and timing rules, evidence-backed findings, compatibility differences, authorized check results, and inferred or unknown behavior.

## Verification and Completion

Check important interpretations against multiple frames, code paths, or authoritative sources where practical. Complete when the scoped question is answered with evidence boundaries explicit. Do not claim complete reverse engineering from a small capture.

## Operating Rules

Do not intercept unauthorized traffic, replay live control commands, probe devices, expose captured secrets, or alter production communication without authorization. Treat traces as sensitive evidence and never fabricate field meanings or observations.

## Initial Evaluation Cases

Exercise fragmented frames, an undocumented reserved value, an acknowledgment mistaken for completion, and a checksum mistaken for authentication. Verify careful interpretation and safe observation.
