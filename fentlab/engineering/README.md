# Engineering reports

[Portfolio](../../README.md) · [Verification guide](../../docs/verification.md)

The public samples use synthetic rows reconstructed from aggregate counts. A slow start means at least 5,000 milliseconds to the first token. No individual development runs are included.

Rates are rounded down to whole percentages. A gap subtracts the separately rounded rate outside the group from the rate inside. A missing denominator gives `None`.

| Component | Question | Verified model |
| --- | --- | --- |
| [`P0003`](P0003.py) | For answers at least 500 characters long, how often did the first token take at least five seconds? | Gemma 4 12B |
| [`P0006`](P0006.py) | How many runs with at least 200 tokens involved repair? | Gemma 4 12B |
| [`P0009`](P0009.py) | What percentage of slow starts produced at least 200 tokens? | Gemma 4 12B |
| [`P0012`](P0012.py) | How does the repair rate differ between slow and faster starts? | Gemma 4 12B |
| [`P0015`](P0015.py) | How does the rate of runs with at least 200 tokens differ for larger models? | Gemma 4 12B |

## Run a component

Each linked module contains the row schema, return type and a worked example. From the repository root, run the example for the first module with the following command.

```sh
python -m doctest fentlab/engineering/P0003.py
```
