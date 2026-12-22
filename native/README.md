# Compiled projects

These small command-line projects show how the same local development workflow handles different languages. Each folder includes source, build instructions, an example and limitations.

| Project | Language | Design decision |
| --- | --- | --- |
| [Gesture to light](studio-damp-ease-light-cpp/) | C++20 | Combine a damped 10-bit signal with a smoothstep curve to control a blue-to-amber fade. |
| [Energy accounting](energy-meter-c/) | C17 | Accumulate watt-seconds in 64-bit integers before conversion to avoid rounding each interval. |
| [Depot routes](depot-paths-cpp/) | C++20 | Relax both directions of each link until the shortest routes stop changing. |
| [Support queue](ticket-desk-csharp/) | C# | Track membership and service order separately so duplicate tickets stay out of the queue. |

Gemma 4 12B generated these programs. Each passed four practice cases and four independent cases with frozen source in an offline container. The source was reviewed before publication. The examples assume bounded, well-formed input. Keep execution isolated.

For the Python reports and the evaluation method, see [FentLab Projects](../).

## Scene analysis

[Scene timing · C#](scene-trend-csharp/) finds the longest rise in scene durations and previews edits on a copy. This later project has a separate verification record of six final reference checks. See its walkthrough for the example and limits.

## Dispatch planning

[Shipment weight coverage · C#](shipment-coverage-csharp/) calculates the unused allowance for a dock and previews removing a shipment. Its corrected source passed six reference cases and three extra boundary checks.
