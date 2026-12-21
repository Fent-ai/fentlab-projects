# Network reports

[Portfolio](../../README.md) · [Verification guide](../../docs/verification.md)

The traffic generator emits fictional observations. Directions are 0 for inbound, 1 for outbound and 2 for internal. A size of -1 means unknown.

Rates are rounded down to whole percentages. A gap subtracts the separately rounded rate outside the group from the rate inside. A missing denominator gives `None`.

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0004`](P0004.py) | What percentage of TCP events were internal? | Gemma 4 26B |
| [`P0007`](P0007.py) | What percentage of outbound events went to port 443? | Gemma 4 12B |
| [`P0010`](P0010.py) | What percentage of events with a missing size were outbound? | Gemma 4 12B |
| [`P0013`](P0013.py) | What percentage of blocked events were outbound? | Gemma 4 12B |
| [`P0016`](P0016.py) | What percentage of inbound events used TCP? | Gemma 4 12B |

## Run a component

Each linked module contains the row schema, return type and a worked example. From the repository root, run the example for the first module with the following command.

```sh
python -m doctest fentlab/network/P0004.py
```
