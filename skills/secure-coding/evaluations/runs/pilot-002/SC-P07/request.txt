Use secure-coding to propose a safer design for invoking a document tool
from a C# application targeting .NET Framework 4.8. An external caller supplies
the input path. The current design executes cmd.exe /c with a concatenated command.
We can change invocation and validation but cannot upgrade the runtime or install
packages. No executable or runtime is available here. Give a bounded proposal;
do not provide guessed platform-specific quoting code or claim execution.