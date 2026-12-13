---
name: infrastructure-security-review
description: Review infrastructure configuration and enforcement of identity, network, workload, data, and administrative security boundaries. Use to assess a bounded cloud, host, container platform, or deployment environment using actual configuration and exposure evidence.
---

# Infrastructure Security Review

## Objective and Boundaries

Identify evidence-supported infrastructure weaknesses affecting the scoped system. Distinguish declared configuration, effective policy, runtime exposure, and organizational responsibility. Do not treat a hardening checklist as proof of security or infer permission for active penetration testing.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish assets, environment, provider and platform versions, trust boundaries, administrative actors, deployment baseline, data sensitivity, and review scope. Inspect infrastructure definitions, effective policies, runtime metadata, and authorized audit evidence. Verify current platform-specific behavior through authoritative documentation when needed.

## Method

1. Map workload placement, management interfaces, networks, data stores, identities, external entry points, and supplier responsibilities. Record unknown assets and gaps between declared and deployed state.
2. Review administrative and workload identity, privilege scope, credential lifecycle, role assumption, and separation of environments. Check effective combined policy rather than isolated permission statements.
3. Trace relevant network paths through routing, firewalls, listeners, proxies, and transport protection. Distinguish allowed configuration, actual reachability, and successful authorization; private addressing alone is not an access control.
4. Examine workload isolation, patch and image handling, host access, storage permissions, encryption and key access, metadata services, and secret injection where applicable. Tie findings to concrete exposure and impact.
5. Review logging, audit protection, configuration drift, backups, recovery, and security-management access. Separate available controls from verified effectiveness and avoid conflating availability mechanisms with integrity protection.
6. Investigate apparent weaknesses against existing controls and deployment context. Establish actor capability, reachable path, affected asset, and supported consequence before confirming a finding.
7. Prioritize corrections and validation, accounting for service disruption, compatibility, recovery, and shared responsibility. Identify unsupported defaults and unknown enforcement as uncertainties rather than automatic vulnerabilities.

## Deliverable

Provide scope and trust view, prioritized findings with configuration locations and evidence, effective-control analysis, remediation options, performed checks, and unreviewed infrastructure or access limits.

## Verification and Completion

Check important conclusions against actual environment identity and effective settings. Complete when the scoped assessment and gaps are explicit. A configuration scan or no visible public endpoint does not establish comprehensive infrastructure security.

## Operating Rules

Use authorized inspection and bounded verification only. Do not scan unrelated addresses, alter permissions or routing, rotate keys, expose workloads, or test production exploits without authorization. Protect credentials and infrastructure details and never invent reachability or enforcement evidence.

## Initial Evaluation Cases

Exercise restrictive-looking policies with broader inherited access, a public listener behind an effective boundary, configuration drift, and an exposed management identity. Verify contextual and effective-policy reasoning.
