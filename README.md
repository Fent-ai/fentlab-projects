# FentLab Projects

[![CI](https://github.com/Fent-ai/fentlab-projects/actions/workflows/ci.yml/badge.svg)](https://github.com/Fent-ai/fentlab-projects/actions/workflows/ci.yml)
![Python 3.11 and 3.12](https://img.shields.io/badge/python-3.11%20%7C%203.12-3477ab)
[![MIT license](https://img.shields.io/badge/license-MIT-277a50)](LICENSE)

An engineering lab for reproducible verification of AI-generated code. Run the offline harness to see which implementations pass, which input exposed a regression and whether a calculation transfers between domains.

## Quick start

From a checkout, use Python 3.11 or 3.12. The first two commands need only the standard library. The test suite also needs pytest.

```sh
python -m fentlab verify --all
python -m fentlab transfer
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

The verifier discovers **22 Python components**. Each runs against four practice cases and four independently authored public regression cases. Each of the 16 reports also runs on a full sample. That gives **192 checks**. A mismatch, missing fixture or component error makes the command fail. [How the sandbox and test sets work](docs/verification.md)

## Can an office example help with a coding report?

An [office report](fentlab/office/P0002.py) measures the difference in slow-response rates when a gateway goes down. An [engineering report](fentlab/engineering/P0012.py) asks whether slow starts see more repairs. Both subtract two percentages, rounding down **each** percentage before subtraction.

In the original local trial, validation rejected the direct engineering draft before it ran. With the verified office implementation as an example, the same model produced the accepted engineering code. That is one observation. The replay checks the shared calculation without repeating model generation.

`python -m fentlab transfer` checks both implementations, then translates every engineering case into the office schema. In the synthetic 25-row replay, 2 of 9 slow starts needed repair versus 0 of 16 faster starts. Both functions return a **22 percentage point** gap. [Replay source](fentlab/transfer.py) · [Data provenance](docs/verification.md#transfer-experiment)

## Find a project

Search the checkout offline, or leave out the keywords to list everything. A Python result includes its import statement and contract. A native result points to its build guide.

```sh
python -m fentlab find pause
python -m fentlab find gesture cmake
python -m fentlab find Haltech
```

| I want to… | Open | Run from the root |
| --- | --- | --- |
| Calculate downtime | [Workload utilities](fentlab/utilities/) | `python -m doctest fentlab/utilities/pause_time.py` |
| Inspect traffic or office scenarios | [Network](fentlab/network/) · [Office](fentlab/office/) | `python -m pytest -q -k "network or office"` |
| Study model behavior | [Engineering](fentlab/engineering/) | `python -m fentlab transfer` |
| Build C, C++ or C# | [Compiled projects](native/) | [Build and check the gesture filter](native/studio-damp-ease-light-cpp/#build-and-verify) |
| Record ECU channels to CSV | [C# ECU Manager Sidecar](https://github.com/Fent-ai/Fent) | [Separate Windows project and build steps](https://github.com/Fent-ai/Fent#readme) |

**Pause intervals are half-open** `[start, end)`. For example, `[1, 6)` and `[3, 8)` merge into `[1, 8)`, which lasts seven seconds. Supply rows sorted by start.

```sh
python -c "from fentlab.utilities.pause_time import solve; print(solve([[1, 6], [3, 8]]))"
```

### C++ gesture filter

The filter turns a sequence of controller inputs into RGB values. The plot comes from the compiled executable. [Raw response](native/studio-damp-ease-light-cpp/response.csv) · [Rebuild and check the plot](native/studio-damp-ease-light-cpp/)

![Controller step and measured RGB output](native/studio-damp-ease-light-cpp/response.svg)

## What this repo is / is not

- **Scope.** Reviewed functions, executable examples and tests. Each Python module documents its row format, output and an example. The model column credits the implementation that passed the original evaluation.
- **Evidence.** CI runs the public cases on both Python versions and builds the gesture filter. The original offline lab kept hidden cases and original engineering records private. The public replay uses new independent cases and synthetic engineering rows preserving the measured group totals.
- **Limits.** Passing examples cannot establish correctness for every input or a general model advantage. The external sidecar has its own build. There are no ECU binaries, vehicle logs, credentials or live services here.

## Python index

Use `from fentlab.<folder>.<component> import solve`. The project IDs match the original lab records. Each link goes directly to the implementation.

### [Workload utilities](fentlab/utilities/)

| Component | Question | Verified model |
| --- | --- | --- |
| [`checkpoint_age`](fentlab/utilities/checkpoint_age.py) | How many CPU seconds could be lost since the oldest usable checkpoint? | Gemma 4 12B |
| [`throughput`](fentlab/utilities/throughput.py) | How many CPU seconds accrued per 100 seconds of wall time? | Gemma 4 12B |
| [`deadline_margin`](fentlab/utilities/deadline_margin.py) | Which known estimate has the smallest margin before its deadline? | Gemma 4 12B |
| [`stalled`](fentlab/utilities/stalled.py) | How many running jobs have fresh readings but no recent CPU advance? | Gemma 4 12B |
| [`pause_time`](fentlab/utilities/pause_time.py) | How many seconds were suspended after merging overlapping half-open intervals? | Gemma 4 12B |
| [`thermal_peaks`](fentlab/utilities/thermal_peaks.py) | What are the peak valid package and GPU readings? | Gemma 4 12B |

### [Network reports](fentlab/network/)

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0004`](fentlab/network/P0004.py) | What percentage of TCP events were internal? | Gemma 4 26B |
| [`P0007`](fentlab/network/P0007.py) | What percentage of outbound events went to port 443? | Gemma 4 12B |
| [`P0010`](fentlab/network/P0010.py) | What percentage of events with a missing size were outbound? | Gemma 4 12B |
| [`P0013`](fentlab/network/P0013.py) | What percentage of blocked events were outbound? | Gemma 4 12B |
| [`P0016`](fentlab/network/P0016.py) | What percentage of inbound events used TCP? | Gemma 4 12B |

### [Office simulation](fentlab/office/)

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0002`](fentlab/office/P0002.py) | How much does the rate of latency over 80 ms differ when the staff gateway is down? | Gemma 4 26B |
| [`P0005`](fentlab/office/P0005.py) | How many configurations allow staff file access while the guest gateway is down? | Gemma 4 12B |
| [`P0008`](fentlab/office/P0008.py) | How often is the staff gateway down when guest permission is enabled, counted in rows? | Gemma 4 12B |
| [`P0011`](fentlab/office/P0011.py) | In how many configurations is only the staff gateway up? | Gemma 4 12B |
| [`P0014`](fentlab/office/P0014.py) | What percentage of configurations with staff permission have a working guest gateway? | Gemma 4 12B |
| [`P0017`](fentlab/office/P0017.py) | How often does latency exceed 80 ms when the guest gateway is down? | Gemma 4 12B |

### [Engineering reports](fentlab/engineering/)

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0003`](fentlab/engineering/P0003.py) | For answers at least 500 characters long, how often did the first token take at least five seconds? | Gemma 4 12B |
| [`P0006`](fentlab/engineering/P0006.py) | How many runs with at least 200 tokens involved repair? | Gemma 4 12B |
| [`P0009`](fentlab/engineering/P0009.py) | What percentage of slow starts produced at least 200 tokens? | Gemma 4 12B |
| [`P0012`](fentlab/engineering/P0012.py) | How does the repair rate differ between slow and faster starts? | Gemma 4 12B |
| [`P0015`](fentlab/engineering/P0015.py) | How does the rate of runs with at least 200 tokens differ for larger models? | Gemma 4 12B |

[Contributing](CONTRIBUTING.md) · [MIT license](LICENSE)
