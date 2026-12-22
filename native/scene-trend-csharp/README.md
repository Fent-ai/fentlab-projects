# Scene timing · C#

Which sequence of scenes keeps getting longer? This small console tool sorts the scenes in an act by ID, scans for the longest strictly increasing run of durations and returns its length and starting ID. Ties go to the earliest starting ID. A preview runs on copies of the records.

## Try it

From this folder, run `dotnet run --project SceneTrend.csproj` in an isolated environment with the .NET 10 SDK installed. No external packages are needed. Enter these lines and end the input with EOF.

```text
ADD 8 2 17
ADD 3 2 10
ADD 5 2 21
RUN 2
TRY 5 12 2
GET 5
RUN 2
```

Expected output

```text
OK
OK
OK
2 3
3 3
2 21
2 3
```

In scene order the durations are 10, 21 and 17 seconds. Previewing a 12-second middle scene makes all three increase. The saved middle scene stays at 21 seconds.

| Command | Result |
| --- | --- |
| `ADD id act seconds` | Register a unique scene and return OK |
| `GET id` | Act and duration |
| `COUNT act` | Number of scenes |
| `RUN act` | Run length and starting ID |
| `TRY id seconds act` | Preview one change and query the specified act |

Use short lines of space- or tab-separated commands with decimal IDs 1–99, acts 1–9 and durations 0–99. A single scene counts as a run. Duplicates, missing IDs and empty run queries return ERR. Data lasts for one process. The parser accepts some lowercase commands and is intended for bounded synthetic input.

## Evidence

Gemma 4 12B generated the C# source. The saved local release records six final reference checks in an isolated build. The source was reviewed before publication. The small SDK project and example were added for distribution and were not part of the original run.
