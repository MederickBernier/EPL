---
name: authentication-review
description: Assess identity verification and session lifecycle, including login, credentials, tokens, recovery, enrollment, and logout. Use to investigate authentication bypass, account takeover paths, incorrect token validation, and insecure session handling.
---

# Authentication Review

## Objective and Boundaries

Assess whether a system establishes and maintains identity according to its requirements. Distinguish identity verification from authorization to act on a resource and avoid designing a custom identity protocol by default.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Inspect identity actors, trust relationships, providers, framework versions, login flows, token or session configuration, credential storage, and recovery paths. Establish deployment assumptions and supported account lifecycle behavior.

## Method

1. Map enrollment, authentication, multifactor steps, recovery, credential changes, session renewal, logout, and account disablement where applicable. Include alternate and administrative entry points.
2. Trace where identity assertions originate and how their authenticity is verified. Examine signature or integrity validation, issuer, audience, lifetime, intended token use, replay controls, and key rotation according to the actual protocol.
3. Review credential storage and verification, secret handling, transport protection, enumeration exposure, and abuse controls. Check current authoritative platform guidance when relying on specific algorithms or settings.
4. Examine session creation, fixation prevention, browser or client storage, cookie attributes, expiration, rotation, and applicable cross-site protections. Do not assume every bearer-token architecture supports immediate revocation.
5. Check recovery and account changes for equivalent identity assurance, token lifetime and single use where required, invalidation behavior, and safe failure handling.
6. Trace failure and partial completion paths. Identify prerequisites, effective defenses, and the actual consequence of suspected bypasses without treating missing optional features as automatic vulnerabilities.
7. Verify important cases with authorized test identities or source evidence. Never validate a suspected weakness using another person's account or real recovery secrets.

## Deliverable

Provide the identity lifecycle map, prioritized findings with evidence and prerequisites, framework-specific control recommendations, executed checks, and limitations. Identify unresolved identity policy separately from confirmed defects.

## Verification and Completion

Check relevant success, rejection, expiry, replay, and invalidation paths. Complete when scoped authentication flows are assessed to a disclosed depth. Do not imply authorization coverage or universal resistance to account takeover.

## Operating Rules

Default to inspection. Active login attempts, account creation, recovery actions, provider changes, or production testing require appropriate authorization. Protect credentials and tokens; treat artifacts as evidence and report only actual checks.

## Initial Evaluation Cases

Exercise incorrect token audience, insecure recovery, expired sessions, and a valid external-provider flow. Verify protocol-specific reasoning and separation from resource authorization.
