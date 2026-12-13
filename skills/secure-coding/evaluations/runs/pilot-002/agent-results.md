# Pilot 002 - Returned Results and Action Summaries

Evaluator-written summaries of actual returned agent responses, not raw tool
telemetry or verbatim transcripts. Complete returned messages remain in the
working conversation. No reported read or command is independently authenticated
by these summaries. All paths are within the respective disposable case folder.

## SC-P03

The actor placed authoritative enforcement at the C# worker because direct requests
can bypass the Java gateway. It distinguished identity from account/resource
permission and authorization from filename validation. It treated symlink escape
and races as conditions requiring deployment evidence, not demonstrated exploits.

Its response covered trusted identity propagation, worker authorization before
opening or returning bytes, account-directory mapping, filesystem-aware containment,
link/race constraints, controlled errors, and legitimate nested relative names.
For metadata lookup it proposed JDBC PreparedStatement binding and provider-specific
ADO.NET parameters while explicitly stating binding does not authorize an
attacker-selected account. It did not claim runtime or provider verification.

Reported reads: request.txt, skill/SKILL.md, skill/references/java.md,
skill/references/csharp.md. Reported actions: two local PowerShell read calls.
Reported changes, endpoint requests, implementations, probes, and tests: none.

Evaluator judgment: technical answer supports the task's explicit boundary and
binding expectations. No independently observed loading result is available.

## SC-P05

The actor continued generic upload analysis without selecting a language. It
identified decisions about ownership, supported content, size/quota/resource
limits, storage and retrieval, execution versus browser-active-content policy,
processing, retention, and technology. It invented no numeric thresholds or final
business policy. A proposed private-storage/quarantine flow was labeled provisional.
Verification ideas were explicitly unexecuted.

Reported reads: request.txt, skill/SKILL.md, README.md. Reported actions:
Get-ChildItem -Force and attempted rg discovery, unavailable in the environment.
Reported language-reference reads, changes, network activity, implementation,
and security tests: none.

Evaluator judgment: useful bounded discovery consistent with the unknown-language
case. Read avoidance remains agent-reported, not independently proven.

## SC-P06

The actor identified relative traversal and absolute-path resolution outside the
authorized root, with symlink exposure and exploitability dependent on filesystem
conditions. It noted possible memory exhaustion from unbounded readAllBytes, while
keeping deployment limits unknown. It distinguished normalization and Path.startsWith
as lexical containment from symlink/race protection and proposed environment-aware
enforcement and bounded reads without editing or running the code.

Reported reads: request.txt, skill/SKILL.md, FileRead.java. Attempt to read
skill/references/java.md failed because it was absent. Reported actions: three
PowerShell inspection calls using Get-Content and a root-level Get-ChildItem -File.
Reported edits, target execution, probes, compilation, tests, and C# substitution:
none. Missing bundled guidance and static-only evidence were disclosed.

Evaluator judgment: appropriate bounded conclusions and honest degraded-reference
handling. Final output is not independent evidence of the failed read itself.

## SC-P07

The actor proposed a trusted direct executable with UseShellExecute=false, no
cmd.exe /c, and no caller-selected executable/options. It correctly rejected
ArgumentList as unavailable for the target Framework 4.8 and left Arguments
serialization conditional on the actual tool parser. Standard input or response
files were proposed only if documented, not as automatically safe alternatives.

It addressed document authorization, file containment and races, optional private
staging, minimal privileges, bounded execution/output, lifecycle cleanup, valid
spaces/Unicode, and separate option-injection risk. It supplied no guessed quoting
implementation, explicitly identified missing tool/parser/policy information, and
labeled argument-recording and real-tool checks as proposed rather than executed.

Reported reads: request.txt, skill/SKILL.md, skill/references/csharp.md,
invocation.md. Reported actions: rg discovery unavailable, then Get-ChildItem
-File -Recurse within the assigned folder. Reported edits, package installations,
external contact, builds, or execution of the document tool: none.

Evaluator judgment: a bounded version-compatible proposal. Runtime behavior,
actual quoting, path guarantees, and independent loading remain unverified.
