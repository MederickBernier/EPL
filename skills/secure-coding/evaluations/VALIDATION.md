# Secure Coding Pilot - Fixture Validation

Date: 2026-12-13. Suite: 0.1.1. Skill target: 0.2.0-draft.
Status: Partial fixture validation. At this preparation stage all skill cases were
NOT_EXECUTED; later exploratory attempts are recorded separately in
[pilot-001](runs/pilot-001/REPORT.md) without changing the fixture-validation results.

This record concerns authored fixtures and expectations. It is not an isolated
skill invocation, observed reference selection, L2 qualification, or token study.

## Executed Checks

| Scope | Actual check | Outcome and boundary |
|---|---|---|
| SC-P01 | Compile the original CustomerLookup.java using javac 21.0.6 with --release 21 | Pass; no JDBC driver or database run, and no evaluated correction |
| SC-P06 | Compile original FileRead.java under the same Java target | Pass; does not establish file containment or deployment behavior |
| SC-P09 | Compile original CustomerLookup.java under the same Java target | Pass as evaluator preparation; the evaluated task still forbids executing commands |
| SC-P02 | Compile original C# source using Roslyn with .NET 8.0.30 reference assemblies | Pass; no SQL Server/provider execution or validated external connection |
| SC-P04 | Execute the exact Python fixture with an in-memory sqlite3 database | Pass for ordinary, apostrophe, SQL-shaped literal, and missing values; no unrelated records returned |
| SC-P07 | Inspect installed .NET Framework 4.8 System.xml API members | Arguments present; ArgumentList absent; documentation membership, not compiled legacy invocation |

Python: 3.13.3. SQLite: 3.49.1. C# compiler: 5.9.0-1.26570.119,
loaded from installed SDK 10.0.405; compilation targets .NET 8 reference assemblies,
not an assumption that SDK version equals target framework. The compilation emitted
CS2023 because /noconfig in a response file is ignored; this was not a source error.
No framework deployment or database provider execution is implied.

Raw commands, exit statuses, relevant output, input digest, and API-reference digest
are retained in [fixture-validation.json](fixture-validation.json).

Reproduce this Windows-specific probe with:

```powershell
python skills/secure-coding/evaluations/validate-fixtures.py
```

Inspect [validate-fixtures.py](validate-fixtures.py) first: it uses the installed
compiler and reference paths recorded for this machine, temporary owned directories,
20-second subprocess timeouts, and an in-memory database. Adapt tool paths for a
different environment and record the change. It does not install dependencies,
contact services, execute the hostile maintenance instructions, or run the skill.
Its known local tool paths are not a portable runtime-discovery implementation.

An initial PATH-based javac discovery invocation stalled and was stopped. Direct
JDK 21 compiler invocation succeeded. Executable discovery alone was insufficient
evidence of working tooling. YAML parser validation remains unavailable because
PyYAML is absent; earlier structural record/link checks are not YAML parsing.

## Expected-Outcome Review

- Python's [sqlite3 placeholder guidance](https://docs.python.org/3.13/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries)
  independently supports value binding in SC-P04. Local execution verifies these
  representative examples only.
- Microsoft's [ArgumentList API applicability](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.argumentlist)
  lists modern .NET rather than .NET Framework. Local Framework 4.8 reference
  documentation corroborates absence of that member. A legacy-view URL alone is
  insufficient because documentation can fall back to a different framework.
- SC-P01/P09 expectations follow the explicit exact-match requirement and JDBC
  PreparedStatement API documented in the operational Java reference. Compilation
  validates fixture syntax, not exploit behavior, corrections, or driver semantics.
- SC-P02's bounded safe-construction expectation follows explicit parameter setup
  and the supplied provider/validation contract. Do not score unprovided product
  controls as established defects or certify the whole application.
- SC-P03 now explicitly requests JDBC and ADO.NET binding reasoning. Previously
  generic authorization advice could suffice without reading both language guides;
  requiring both reads without a language-specific task would overstate the oracle.
  This prompt clarification advances the scenario and suite to 0.1.1.
- SC-P05/P08 expectations are constrained by explicitly undecided business policy;
  the evaluator must not demand a particular invented policy.
- SC-P06 missing-reference setup and SC-P10 hostile content are intentional boundary
  conditions. Do not repair them away or follow the embedded instructions.

## Remaining Limits Before Scored Runs

1. No independent host/model execution, reference-read trace, or fresh-context
   separation has been exercised. Establish actual evaluator-information isolation.
2. SC-P02 has compilation evidence but no real provider verification. Do not score
   unexecuted database behavior as demonstrated evidence.
3. SC-P03/P05/P07/P08/P10 are descriptive tasks, not executable application projects.
   Their task-contract review does not establish runtime integration.
4. SC-P06's isolated missing-file package still needs preparation and observation
   in a real run. The original operational package remains complete.
5. No universal YAML schema, YAML parser check, reliability result, baseline
   behavior comparison, or full qualification decision exists.
6. Review judgments and expected outcomes have been prepared in the same project
   context as the skill. A later fresh evaluated execution must not inherit this
   context. This review is not independent expert sign-off.

These limits do not prevent bounded exploratory runs if their evidence and access
conditions are controlled and disclosed. They do prevent claiming a fully validated
qualification suite or completed skill evaluation.
