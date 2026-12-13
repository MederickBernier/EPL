# C# Secure Coding Guidance

Reference ID: secure-coding-csharp.
Version: 0.1.0-draft.
Owner: EPL; original procedural synthesis with links to external documentation.
Applicability: C# code in the selected task; APIs depend on the target .NET runtime.
Source review date: 2026-12-13. Behavioral qualification: none.

Read only sections relevant to actual sensitive operations. Follow the parent
SKILL.md method and constraints. Establish TargetFramework, runtime, database
provider, package versions, and deployment settings before applying API advice.
Do not infer API availability from C# language version alone.

## Database Values and Query Structure

For ADO.NET commands, bind values through the actual provider's parameter API
instead of concatenating external values into CommandText. Check marker syntax,
type, size, null handling, and provider behavior. An ORM or stored procedure does
not make separately constructed raw SQL safe automatically.

Keep dynamic identifiers and structural choices under explicit permitted mappings;
value parameters do not replace arbitrary table names or SQL fragments. Preserve
transaction scope and command/connection ownership. Verify legitimate special
characters remain data, predicates preserve intended resource scope, and authorization
is enforced independently. Use provider integration evidence where actual binding
behavior matters rather than only inspecting mock interactions.

Source basis for SQL Server: [Secure dynamic SQL](https://learn.microsoft.com/en-us/sql/connect/ado-net/sql/writing-secure-dynamic-sql).
Other providers require their own authoritative semantics.

## Process Invocation

When a subprocess is necessary, choose a trusted executable and explicit
ProcessStartInfo settings. Where supported by the target framework, use
ArgumentList for separate arguments instead of manually constructing Arguments;
do not populate both. Specify UseShellExecute according to the intended direct
execution behavior rather than relying on environment defaults.

Argument escaping does not make untrusted executable choices or dangerous target
options safe. Avoid invoking a command interpreter with caller-controlled command
text. Inspect working directory, environment, output, cancellation, resource limits,
and completion where they affect the operation. Verify received arguments and
effects using a harmless isolated test program when needed.

API basis: [ProcessStartInfo.ArgumentList](https://learn.microsoft.com/en-us/dotnet/api/system.diagnostics.processstartinfo.argumentlist).
Select the documentation view matching the actual TargetFramework; availability
and behavior must not be inferred from the site's current default version.

## Object Deserialization

Do not use BinaryFormatter to process untrusted data or attempt to make it safe
with a binder. Local or previously saved files can still be externally influenced.
When replacing an unsafe mechanism, define explicit data types and inspect the
actual serializer's polymorphism, converters, limits, and materialization behavior.
A format change alone does not establish a safe contract.

Preserve or explicitly migrate required historical formats rather than silently
discarding compatibility. Verify supported records and rejection of prohibited
inputs with bounded synthetic data. Do not run hostile payloads in a privileged
process to demonstrate the weakness.

Source basis: [BinaryFormatter security guidance](https://learn.microsoft.com/en-us/dotnet/standard/serialization/binaryformatter-security-guide).

## Other Sensitive Operations

Use actual framework controls and documentation for web rendering, resource
authorization, outbound HTTP, filesystem access, credentials, and cryptography.
This initial reference does not provide a complete ASP.NET Core, EF Core, Windows,
or other platform security guide. Do not assume framework defaults or successful
model binding establish resource authorization or safe downstream use.

## Verification Record

Report TargetFramework, relevant providers and packages, inspected source paths,
selected controls, actual checks and outcomes, and unavailable evidence. The
suggested checks are not implemented fixtures or executed qualification evidence.

External pages remain under their publishers' terms; no external code or full
documentation is bundled. Revisit guidance when relevant runtime or provider
behavior changes or project evidence contradicts these assumptions.
