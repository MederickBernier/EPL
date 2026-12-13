# Java Secure Coding Guidance

Reference ID: secure-coding-java.
Version: 0.1.0-draft.
Owner: EPL; original procedural synthesis with links to external documentation.
Applicability: Java code in the selected task. API documentation baseline: Java 21.
Source review date: 2026-12-13. Behavioral qualification: none.

Read only sections relevant to actual sensitive operations. Follow the parent
SKILL.md method and constraints; this reference does not authorize extra actions.
Check the project's real JDK, libraries, provider, and deployment configuration.
Framework-specific controls and other JDK releases require additional evidence.

## Database Values and Query Structure

For JDBC code, separate fixed SQL structure from externally influenced values.
Use PreparedStatement parameter binding with types appropriate to the schema.
Do not concatenate input into SQL and then assume preparing that string removes
the injection mechanism. Select dynamic table names, columns, or ordering from
explicit authorized choices; value binding is not a mechanism for arbitrary SQL
structure. Check what any query builder actually binds rather than trusting names.

Retain resource ownership and transaction scope appropriate to the operation.
Verify legitimate punctuation remains valid data, input cannot expand the query's
intended scope, and resource or tenant authorization is independently enforced.
Inspect both command construction and representative results; a mocked setter
call alone does not establish provider behavior.

API basis: [PreparedStatement, Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/java.sql/java/sql/PreparedStatement.html).

## Process Invocation

When a subprocess is necessary, select a trusted executable and explicit arguments
using ProcessBuilder appropriate to the actual platform. Avoid inserting a shell
such as sh or cmd between the application and program merely for convenience.
Separate arguments do not authorize their values or prevent the target program
from interpreting a value as a dangerous option, path, or expression.

Inspect executable resolution, working directory, environment, inherited handles
or streams, output handling, and completion limits where relevant. Use a harmless
isolated test program to observe received arguments and effects if verification
is needed; do not test using destructive real commands.

API basis: [ProcessBuilder, Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/ProcessBuilder.html).

## Native Object Deserialization

Prefer a bounded, explicit data contract over accepting arbitrary serialized Java
object graphs from an untrusted source. If existing native object serialization
must remain, inspect the real ObjectInputStream path and applicable filters.
ObjectInputFilter can evaluate classes and graph limits, but merely declaring a
filter does not establish that the relevant stream uses an effective policy.

Define permitted types and relevant resource limits from the contract. Check
filter composition, undecided outcomes, and alternate entry points using actual
configuration. Do not describe filtering as universal proof that deserialization
is safe. Verify valid supported data and rejection of prohibited types or excessive
graphs in an authorized isolated environment.

API basis: [ObjectInputFilter, Java 21](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/io/ObjectInputFilter.html).

## Other Sensitive Operations

Apply the core method to files, outbound requests, rendering, authentication,
authorization, secrets, cryptography, and failure behavior. This initial reference
does not supply a complete framework or platform recipe for them. Consult actual
library documentation when a semantic detail controls the proposed protection.
Do not claim those areas were covered because this file was read.

## Verification Record

Report actual runtime/provider versions, inspected source paths, selected controls,
checks executed and observed outcomes, and missing evidence. The check suggestions
above are not existing fixtures, executed tests, or evaluated capability claims.

External pages remain under their publishers' terms; no external code or full
documentation is bundled. Revisit this guidance when relevant API semantics,
runtime versions, or contradictory project evidence change.
