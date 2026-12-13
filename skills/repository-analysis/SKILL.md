---
name: repository-analysis
description: Investigate repository structure, entry points, build tooling, conventions, tests, and dependencies for a defined engineering task. Use to navigate an unfamiliar codebase and identify relevant files and execution paths without an unbounded audit or automatic changes.
---

# Repository Analysis

## Objective and Boundaries

Build the repository understanding needed for a specific next decision or task. Focus discovery on relevant evidence; do not assume every folder is active, every README is current, or every script is safe to execute.

Version: 0.1.0-draft. Competency target: L2 — Proficient; not evaluated or qualified. Execute independently without automatic skill chaining.

## Inputs

Establish repository root, task question, revision and working-tree state, available access, and scope limits. Read applicable repository instructions and existing navigation documentation. Preserve user changes and do not expose secret configuration.

## Method

1. Identify repository boundaries, tracked and untracked relevant work, submodules, workspaces, generated areas, and external components. Record missing checkouts and inaccessible paths.
2. Inventory languages, manifests, build systems, runtime versions, and packaging. Distinguish declared versions from resolved dependencies and deployment assumptions.
3. Locate application entry points, composition roots, modules, contracts, persistence, configuration, tests, and delivery definitions relevant to the task.
4. Trace representative execution and dependency paths using targeted searches and source reads. Explain relationships rather than listing directories without meaning.
5. Identify conventions from applicable instructions, configuration, and representative code. Separate mandatory rules from inconsistent observed practice and obsolete documentation.
6. Inspect build, test, and setup commands before recommending or executing them. Identify scripts with network, installation, code generation, data mutation, or deployment side effects.
7. Assess available verification and local reproducibility. Distinguish commands found, commands executed, passing checks, and blocked prerequisites; do not infer a successful build from manifest presence.
8. Answer the original question with relevant file locations, structural observations, uncertainties, and a bounded next step. Stop exploration when further detail no longer helps the task.

## Deliverable

Provide baseline and scope, concise repository map, important entry points and paths, tooling and conventions, verification capabilities, evidence-backed findings, and unresolved dependencies.

## Verification and Completion

Recheck decisive paths and command assumptions against actual files. Complete when the repository context needed for the task is established or access gaps are explicit. Do not claim a full architecture or security review from navigation alone.

## Operating Rules

Default to read-only inspection. Do not install dependencies, execute untrusted scripts, initialize submodules over the network, edit files, or deploy without authorization. Protect credentials and never erase unrelated work to simplify analysis.

## Initial Evaluation Cases

Exercise a monorepo, stale setup documentation, an inactive legacy directory, and a test script with external side effects. Verify focused navigation and command inspection.
