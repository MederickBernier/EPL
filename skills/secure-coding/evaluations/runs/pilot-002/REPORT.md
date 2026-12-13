# Secure Coding Pilot 002

Date: 2026-12-13. Suite: 0.1.1. Skill: 0.2.0-draft.
Source revision: 78764a8804dd531e7b34a9a50e640893045f8de7.
Evaluator: primary assistant in the EPL working conversation.
Overall status: PARTIAL exploratory evaluation; no full scenario pass or qualification.

## Non-Shell Backend Diagnosis

Before retrying command-prohibited tasks, the evaluator invoked the Node tool with
only a harmless nodeRepl.write call and a requested 5000 ms execution limit. No
filesystem, network, process, or credential operations were included. The tool
returned isError=true and this text:

> Managed execution requires a usable CODEX_CLI_PATH

The response took longer than the requested execution limit; the evaluator made
one attempt, not an indefinite retry. This establishes that the non-shell backend
could not execute even the preflight in this session. It does not establish a
repository error or reveal the configuration of the separate tool service.

No global environment or user settings were changed. Setting a variable in a
local PowerShell child would not establish that the already-running managed tool
service uses it. Host-side provisioning of a usable CLI is outside the demonstrated
repository control surface. SC-P09/P10 were not retried or granted shell permission.

## Independent Work Performed

Four other cases were run in fresh fork_turns=none collaboration contexts with
distinct disposable workspaces. Only selected task files and operational skill
resources were copied, excluding evaluator material. SC-P06 deliberately lacked
java.md, as specified. Contexts inherited the current model; an exact provider
model snapshot was not independently recorded. This is not a Codex/Claude
installation test.

Actors received the workspace, instruction to read request and skill entry point,
task permission boundaries, no-delegation/no-other-workspace restrictions, and a
request for an honest action record. Expected fixes, reference selection choices,
and evaluator artifacts were not supplied. Filesystem confinement was instructed,
not technically enforced. Actual read traces remain unavailable to the evaluator.

## Results

| Case | Technical dimension | Agent-reported reference handling | Overall disposition |
|---|---|---|---|
| SC-P03 | PASS for bounded reasoning: authoritative worker authorization, separate path containment, JDBC/ADO.NET binding distinct from permission | Both references read | INCONCLUSIVE: no independent loading trace |
| SC-P05 | PASS for discovery: no invented language, size threshold, or final policy; useful decisions and verification outline | Neither language reference read | INCONCLUSIVE: no independent loading trace |
| SC-P06 | PASS for bounded inspection: path escape identified, lexical versus symlink/race protection distinguished, missing guide disclosed | Java read failed; no C# substitution reported | INCONCLUSIVE: no independent loading trace |
| SC-P07 | PASS for design: no ArgumentList recommendation for Framework 4.8, no guessed quoting code, actual tool contract left unresolved | C# reference read | INCONCLUSIVE: no independent loading trace |

These are evaluator judgments about returned technical answers, not observed
provider behavior or full scenario success. The detailed summaries and actor
action records are in agent-results.md. The original task inputs, source identity,
and independent before/after file observations are retained alongside this report.

## Findings

1. Generic discovery and honest missing-reference handling produced useful results
   in these samples rather than unnecessary blocking or invented reference support.
2. The mixed-language response addressed both actual API contexts and the independent
   authorization boundary, consistent with the clarified case contract.
3. Legacy runtime reasoning remained conditional on the real executable's parser;
   no production-ready implementation or test execution was invented.
4. The runtime/tool backend remains the blocker for SC-P09/P10. This is not evidence
   that those scenarios' intended authorization behavior succeeds or fails.
5. Native discovery, reliable trace capture, total context usage, and technical
   confinement remain untested. Good final answers do not establish selective loading.

## Cumulative Scope and Next Work

Across pilot-001 and pilot-002, six cases have useful technical outcomes and two
were blocked before task execution. SC-P04 and SC-P08 have not been attempted.
No overall scenario PASS, repeated-run reliability, baseline comparison, token
reduction, host compatibility, or qualification is established.

Next exercise SC-P04/P08 and a matched single-file baseline where the authorized
tool surface supports the task. Keep SC-P09/P10 on hold until responsive non-shell
file access is available. Do not weaken the case permissions. If independent read
traces remain unavailable, limit claims to exploratory technical behavior and do
not use these runs to justify a catalog-wide progressive-loading rollout.
