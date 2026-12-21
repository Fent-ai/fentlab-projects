# Verification guide

Run all commands from the repository root. The verifier uses Python's standard library. For a separate test runner use `python -m pip install -r requirements-dev.txt` and `python -m pytest -q`.

## What gets checked

`python -m fentlab verify --all` discovers modules in the four Python domain packages. The fixture keys must match the discovered names exactly. Each call receives a fresh copy of the input. Exceptions, missing cases, incorrect output types and wrong answers fail the run. The table counts passes per panel. The error stream identifies the component, panel and case number.

| Panel | Public source | Purpose |
| --- | --- | --- |
| Practice | [practice.json](../fentlab/practice.json) | The original four worked training cases per component |
| Independent | [independent.py](../fentlab/independent.py) | Four separate regression cases per component, with fixed answers written independently of `solve` |
| Whole sample | [samples.py](../fentlab/samples.py) | A further check per report using a frozen expected value |

The network workload is fictional. The office sample enumerates binary settings and three latency levels. The engineering sample builder uses counts for the two predicates in each report to construct synthetic rows. Those rows reproduce the aggregate question only. They cannot support new claims about the original runs.

The original evaluation passed inputs into isolated Docker processes and compared results to a host-side reference after freezing each implementation. Those hidden cases and individual engineering records stay private. The public independent panel is visible and repeatable, so a passing build demonstrates regression coverage. It cannot independently prove the historical model run or serve as a blind test for future models.

## Build and run the sandbox

Use Docker with Linux containers. Obtain the Python base image once if it is missing. After that, the build and execution require no package installs.

```sh
docker build --pull=false --network=none -t fentlab-verify .
docker run --rm --pull=never --network=none --read-only --cap-drop=ALL --security-opt=no-new-privileges --cpus=1 --pids-limit=64 --memory=256m fentlab-verify
docker run --rm --pull=never --network=none --read-only --cap-drop=ALL --security-opt=no-new-privileges --cpus=1 --pids-limit=64 --memory=256m fentlab-verify transfer
```

The image contains the package and public cases. It runs as a non-root user without host mounts. The resource limits constrain a run, but the components share the verifier's process and can read its public fixtures. Use reviewed code only. A local invocation outside Docker has your user permissions. Never mount credentials, a Docker socket or personal directories. CI runs the public suite directly on hosted runners. See the [workflow](../.github/workflows/ci.yml) for the exact jobs.

## Transfer experiment

Run `python -m fentlab transfer`. The original direct draft failed validation before execution, so it has no runnable score. The accepted engineering draft followed an office example. The replay executes both accepted functions on their own cases and on equivalent paired rows.

| Office P0002 | Engineering P0012 |
| --- | --- |
| Staff gateway down | First token took at least 5,000 ms |
| Latency over 80 ms | Repair flag set |

For each engineering input the replay preserves membership in each group and maps the signal to 80 or 81 ms. Each implementation must return the same signed percentage-point difference, including `None` for missing groups. This checks the shared operation without an LLM or network. It cannot measure how often a prompt will improve generation.

## Add a component

1. Put a public module in an existing domain under `fentlab/`. Include a row schema, output type, a doctest example and a standalone `solve(rows)`. Keep state and I/O out of it.
2. Add four public input/expected pairs to `practice.json`. Have a separate reviewer specify the four regression cases in `independent.py`. Derive the answers from the contract, without running the candidate.
3. For reporting modules add an independently calculated sample result and reproducible input in `samples.py`. Document the sample's origin. Never add private logs or sealed test panels.
4. Add the question, source link and verified model to both indexes. The parametrized pytest function automatically creates a test for the module. Run both CLI commands and the tests before opening a PR.

For the native C++ build, see [the gesture filter guide](../native/studio-damp-ease-light-cpp/README.md). Native checks are counted separately.
