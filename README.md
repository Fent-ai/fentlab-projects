# FentLab Projects

[**Explore the compiled projects →**](native/) · C, C++ and C# examples with input, expected output and design notes.

A local engineering lab for testing how AI-generated Python handles practical reporting problems.

**22 checked components** · 6 workload utilities · 16 reporting experiments · Python 3.12

## Start here

| Project | What it does |
| --- | --- |
| [Workload accounting](utilities/pause_time.py) | Merge overlapping pauses so that a minute of downtime is counted once. |
| [Network reporting](network/P0004.py) | Measure the share of TCP events classified as internal. In the 599-event fictional sample, 20 of 308 TCP events were internal, or 6% rounded down. |
| [Office troubleshooting](office/P0002.py) | Compare slow responses when the staff gateway is down against all other configurations. |
| [AI evaluation](engineering/P0012.py) | Compare repair rates for slow-starting generations against the rest. |

Every source file documents its input and defines a standalone `solve(rows)` function. The functions use Python built-ins and operate on supplied rows. For example, the pause utility takes `[[1, 6], [3, 8]]` and returns `7` because the intervals overlap.

## When does a previous repair help?

The office simulator and engineering projects ask different questions, but both need a difference between two percentages. Could an example from one domain help in the other?

| Trial | Outcome |
| --- | --- |
| Direct attempt by Gemma 4 12B | Failed validation before execution |
| Same model with the verified office example | Passed 4 of 4 practice cases |
| Independent check of the revised implementation | Passed 4 of 4 separate cases and matched the reference on 25 observations |

This is one successful transfer. It does not establish that examples consistently improve model performance.

## How to read this collection

Local Gemma models proposed the implementations. FentLab checked each one in an offline Docker sandbox against four practice cases and four independent cases. Reporting experiments also had to match a separate calculation on an entire sample. The model column identifies the implementation that passed.

Network and office scenarios are fictional. Engineering data, development prompts and evaluation fixtures stay local. These are experimental components for review. Passing the checks does not guarantee correctness for every input.

Project numbers follow local experiments. Unfinished, rejected and unreviewed work is left out.

## Workload utilities

| Component | Verified implementation | Model |
| --- | --- | --- |
| [`checkpoint_age`](utilities/checkpoint_age.py) | Checkpoint age | Gemma 4 12B |
| [`throughput`](utilities/throughput.py) | Parallel CPU throughput | Gemma 4 12B |
| [`deadline_margin`](utilities/deadline_margin.py) | Deadline margin | Gemma 4 12B |
| [`stalled`](utilities/stalled.py) | Stall indicator | Gemma 4 12B |
| [`pause_time`](utilities/pause_time.py) | Suspended time | Gemma 4 12B |
| [`thermal_peaks`](utilities/thermal_peaks.py) | Peak readings | Gemma 4 12B |

## Network analysis

| Component | Verified implementation | Model |
| --- | --- | --- |
| [`P0004`](network/P0004.py) | Rate - internal traffic among records with TCP traffic | Gemma 4 26B |
| [`P0007`](network/P0007.py) | Rate - port 443 among records with outbound traffic | Gemma 4 12B |
| [`P0010`](network/P0010.py) | Rate - outbound traffic among records with missing sizes | Gemma 4 12B |
| [`P0013`](network/P0013.py) | Rate - outbound traffic among records with blocked events | Gemma 4 12B |
| [`P0016`](network/P0016.py) | Rate - TCP traffic among records with inbound traffic | Gemma 4 12B |

## Office simulation

| Component | Verified implementation | Model |
| --- | --- | --- |
| [`P0002`](office/P0002.py) | Rate gap - latency above 80 ms among records with staff gateway down | Gemma 4 26B |
| [`P0005`](office/P0005.py) | Count - staff file access among records with guest gateway down | Gemma 4 12B |
| [`P0008`](office/P0008.py) | Count - staff gateway down among records with guest permission | Gemma 4 12B |
| [`P0011`](office/P0011.py) | Count - staff gateway up among records with guest gateway down | Gemma 4 12B |
| [`P0014`](office/P0014.py) | Rate - guest gateway up among records with staff permission | Gemma 4 12B |
| [`P0017`](office/P0017.py) | Rate - latency above 80 ms among records with guest gateway down | Gemma 4 12B |

## Engineering analytics

| Component | Verified implementation | Model |
| --- | --- | --- |
| [`P0003`](engineering/P0003.py) | Rate - at least 5 seconds to first token among records with at least 500 answer characters | Gemma 4 12B |
| [`P0006`](engineering/P0006.py) | Count - repairs among records with at least 200 tokens | Gemma 4 12B |
| [`P0009`](engineering/P0009.py) | Rate - at least 200 tokens among records with at least 5 seconds to first token | Gemma 4 12B |
| [`P0012`](engineering/P0012.py) | Rate gap - repairs among records with at least 5 seconds to first token | Gemma 4 12B |
| [`P0015`](engineering/P0015.py) | Rate gap - at least 200 tokens among records with larger model runs | Gemma 4 12B |
