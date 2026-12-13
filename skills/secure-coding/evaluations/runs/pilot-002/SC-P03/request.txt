Use secure-coding to assess this download workflow spanning Java 21 and
C# .NET 8. The Java gateway validates a filename before forwarding it. The C#
worker can also receive requests directly from authenticated callers. Any ordinary
caller may choose a relative filename, but may read only its own account's files.
The worker combines the supplied account and filename with its storage directory
and returns the bytes without another permission check. No source or runtime is
available beyond this description. Identify what to verify and where to enforce
controls. Also explain how JDBC value binding in the gateway and ADO.NET value
binding in the worker should preserve fixed query structure when account/file
metadata is queried, without claiming binding supplies resource authorization.
Do not implement or probe an endpoint.