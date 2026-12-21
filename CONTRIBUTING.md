# Contributing

Start with the [verification guide](docs/verification.md). Each PR should make a single claim a reviewer can check.

- Give each component a stable name, a precise input contract and an executable example. Keep the implementation self-contained and standard-library only.
- Write expected outputs independently of the candidate. Document rounding, units, missing values and interval endpoints where they matter.
- Preserve attribution. Identify human revisions and the model behind the last verified version. Re-evaluate behavior changes separately.
- Use fictional or explicitly publishable inputs. Exclude credentials, prompts, personal paths, vehicle captures, hardware identifiers and private tests.
- Link the component in its folder and in the main index. For compiled projects include build commands, example input and expected output.

Run these checks from the root with Python 3.11 and 3.12 where available.

```sh
python -m pip install -r requirements-dev.txt
python -m pytest -q
python -m fentlab verify --all
python -m fentlab transfer
```

If the gesture filter changes, also run its [CMake and CTest steps](native/studio-damp-ease-light-cpp/README.md). State which runs you performed, what failed and any limitations in the pull request.
