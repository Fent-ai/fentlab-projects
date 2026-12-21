# Workload utilities

[Portfolio](../../README.md) · [Verification guide](../../docs/verification.md)

Durations use elapsed seconds. Supply pause intervals sorted by start, with an exclusive end. Parallel throughput can exceed 100. The temperature bounds filter invalid observations only.

| Component | Question | Verified model |
| --- | --- | --- |
| [`checkpoint_age`](checkpoint_age.py) | How many CPU seconds could be lost since the oldest usable checkpoint? | Gemma 4 12B |
| [`throughput`](throughput.py) | How many CPU seconds accrued per 100 seconds of wall time? | Gemma 4 12B |
| [`deadline_margin`](deadline_margin.py) | Which known estimate has the smallest margin before its deadline? | Gemma 4 12B |
| [`stalled`](stalled.py) | How many running jobs have fresh readings but no recent CPU advance? | Gemma 4 12B |
| [`pause_time`](pause_time.py) | How many seconds were suspended after merging overlapping half-open intervals? | Gemma 4 12B |
| [`thermal_peaks`](thermal_peaks.py) | What are the peak valid package and GPU readings? | Gemma 4 12B |

## Run a component

Each linked module contains the row schema, return type and a worked example. From the repository root, run the example for the first module with the following command.

```sh
python -m doctest fentlab/utilities/checkpoint_age.py
```
