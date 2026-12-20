# Support ticket dispatcher

Offline command-line application. Read a decimal count N (0..100) on the first line of stdin, then N valid records, one per line. Use single spaces between fields, ordinary decimal integers, and only the requested lines on stdout. No prompts. Each record is OPEN id, CANCEL id or NEXT. IDs are integers 1..9999. OPEN appends a ticket to the end of a queue unless already queued. CANCEL removes that ticket if present. A removed ticket can be opened again at the end. NEXT removes and prints the oldest queued ticket ID, printing EMPTY if none. Print nothing for OPEN or CANCEL. End with PENDING followed by the remaining ticket count.

## Build and run

This is generated source for review. Keep it in an isolated offline sandbox. The verified build uses C# .NET 10, explicit Program.Main and separate Logic class, no namespace.

    dotnet build Tool.csproj -c Release
    dotnet bin/Release/net10.0/Tool.dll

## Try a case

A reopened ticket goes to the back of the line. Removing an item takes linear time. The queue resets when the process closes.

Input

```text
7
OPEN 41
OPEN 52
OPEN 41
CANCEL 41
OPEN 41
NEXT
NEXT
```

Expected output

```text
52
41
PENDING 0
```

Gemma 4 12B generated the source. It passed four practice examples and four independent cases in isolated offline containers. Coverage is limited to the stated contract.
