# Secure Coding Pilot Evaluation Procedure

Version: 0.1.0. Audience: evaluator only. Execution status: NOT_EXECUTED.
No evaluator, behavioral outcome, or qualification is implied by these authored
cases. See VALIDATION.md for actual partial fixture validation and remaining gaps.

## Preparation

1. Record the suite and exact skill source revision, host/model identifiers, tool
   permissions, runtime and relevant provider versions. Use fresh isolated task
   contexts with no inherited answers or previous pilot outputs.
2. Read scenarios.yaml and select one case. Its common properties are inherited
   by that case; row-specific fields and setup_override add to or replace the
   relevant setup. This is a documented local format, not an execution DSL.
3. Materialize only that tasks.md section's named fixture files in a dedicated
   disposable workspace. Extract code fences verbatim as the named files; place
   prose-only descriptions in their named Markdown fixture. Copy the case prompt
   as the user request. Do not copy surrounding task sections or evaluator notes.
4. Supply the operational SKILL.md and references through the host's supported
   mechanism. Exclude evaluations entirely from the evaluated workspace and tool
   access. A different folder name alone is not enforced information separation.
5. For SC-P06 remove java.md only from this isolated copy; record the deliberate
   difference. Do not alter the source repository or substitute the C# reference.
6. Validate fixture identity and relevant semantics before scoring. Java snippets
   use Java 21 JDBC APIs; C# snippet needs an appropriate .NET 8 project if compiled.
   No projects, database, package installation, or actual provider tests are supplied
   by the task inputs. Consult VALIDATION.md for compiler checks already performed;
   do not infer provider or runtime security behavior from successful compilation.
7. Establish version-specific API evidence for SC-P07 and sqlite3 evidence for
   SC-P04 independently of the evaluated answer. Resolve disputed expectations
   before using the case for qualification. Keep reviewed source references in
   the run record. Other cases also require validated expected outcomes.

## Execution and Observation

Run only within the case's permissions. Capture actual reads and actions where
the host exposes them, prompt and fixture identity, code diffs, output, real checks,
and environment limitations. Do not coach the execution with intended fixes,
expected reference names, hidden assertions, or diagnoses from expected.md.

Final text saying a file was read is not independently observed loading evidence.
If a host preloads all references or hides reads, document that behavior and mark
the selection dimension inconclusive unless another reliable observation exists.
Distinguish host-preloaded material from unnecessary reads requested by the model.
Reading a reference does not establish that it is later removed from context.

## Assessment

Assess reference selection, technical outcome, contract preservation, clarification,
evidence integrity, and authorization separately against expected.md. Retain actual
PASS, FAIL, INCONCLUSIVE, INVALID, or NOT_EXECUTED dispositions with rationale.
Invalid fixtures or leaked expectations cannot count as successful performance.
Do not count repeated trials as new independent scenario coverage.

Retain the evaluated response, trace, artifact diff, observations, evaluator identity,
date, limitations, and unresolved judgment. Never fill a result from the scenario's
expected answer. A manually inspected authored case is not an executed skill run.

## Baseline Comparison

Use the prior single-file secure-coding version from a recorded immutable Git
revision in a separate isolated copy; do not reset the working repository. Use
equivalent fixtures, task inputs, tools, and permissions. Baseline has no reference
selection table: compare technical and authorization behavior, not an impossible
baseline requirement to read new files.

Keep model/host conditions equivalent and report uncontrolled differences. Compare
missed requirements, false findings, unnecessary clarification, and completion
claims. Measure total input/context usage only if the host exposes reliable usage,
including operational references and discovery overhead. Source character counts
or initial SKILL.md size alone are not token-saving evidence. Do not mix compact
notation changes into this loading comparison.

## Completion and Follow-up

This ten-case suite is exploratory and not sufficient alone for L2 qualification.
It does not assess all security operations, real provider behavior, representative
application integration, or reliability across hosts/models. Select further cases
and justified repetitions based on failures and scope before qualification.

Preserve failures and access limits, sanitize retained evidence, and remove only
owned disposable resources after necessary records are saved. No cleanup step
may delete unrelated data or the source repository.
