# Office simulation

[Portfolio](../../README.md) · [Verification guide](../../docs/verification.md)

The fictional sample covers every combination of seven binary flags at three latencies. Each row ends with the two calculated file-access flags.

Rates are rounded down to whole percentages. A gap subtracts the separately rounded rate outside the group from the rate inside. A missing denominator gives `None`.

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0002`](P0002.py) | How much does the rate of latency over 80 ms differ when the staff gateway is down? | Gemma 4 26B |
| [`P0005`](P0005.py) | How many configurations allow staff file access while the guest gateway is down? | Gemma 4 12B |
| [`P0008`](P0008.py) | How often is the staff gateway down when guest permission is enabled, counted in rows? | Gemma 4 12B |
| [`P0011`](P0011.py) | In how many configurations is only the staff gateway up? | Gemma 4 12B |
| [`P0014`](P0014.py) | What percentage of configurations with staff permission have a working guest gateway? | Gemma 4 12B |
| [`P0017`](P0017.py) | How often does latency exceed 80 ms when the guest gateway is down? | Gemma 4 12B |

## Run a component

Each linked module contains the row schema, return type and a worked example. From the repository root, run the example for the first module with the following command.

```sh
python -m doctest fentlab/office/P0002.py
```
