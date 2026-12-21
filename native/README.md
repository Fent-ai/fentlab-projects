# Compiled projects

[Portfolio](../README.md) · [Verification guide](../docs/verification.md)

Each project reads standard input and prints its result. The linked folders contain source, an input contract, build instructions and example output.

| Project | Question | Language | Verified model |
| --- | --- | --- | --- |
| [Gesture to light](studio-damp-ease-light-cpp/) | How does a damped controller step change the RGB output over successive frames? | C++20 | Gemma 4 12B |
| [Energy accounting](energy-meter-c/) | How many watt-hours did the intervals consume, and what remains after conversion? | C17 | Gemma 4 12B |
| [Depot routes](depot-paths-cpp/) | What is the cheapest route cost from the first depot to every other depot? | C++20 | Gemma 4 12B |
| [Support queue](ticket-desk-csharp/) | Which ticket comes next after arrivals, cancellations and duplicate requests? | C# | Gemma 4 12B |

The original lab checked frozen source with four practice and four independent cases per project in isolated containers. The public CI job builds the gesture filter and verifies its [step response](studio-damp-ease-light-cpp/response.svg) against the executable. The remaining projects have manual examples. Python verification totals exclude these native projects.

For live CSV capture, see the separate [ECU Manager Sidecar](https://github.com/Fent-ai/Fent). Its build and device requirements are independent of this repository.
