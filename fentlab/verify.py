"""Discover components and compare exact output values and types offline."""

import json
import sys
from collections.abc import Callable
from copy import deepcopy
from dataclasses import dataclass, field
from importlib import import_module
from importlib.resources import files
from pkgutil import iter_modules

from . import independent, samples

DOMAINS = ("utilities", "network", "office", "engineering")
PANEL_SIZE = 4


def discover() -> list[str]:
    names = []
    for domain in DOMAINS:
        package = import_module(f"fentlab.{domain}")
        for item in iter_modules(package.__path__):
            if not item.name.startswith("_") and not item.ispkg:
                names.append(f"{domain}.{item.name}")
    return sorted(names)


def panels() -> dict[str, dict]:
    practice = json.loads(
        files("fentlab").joinpath("practice.json").read_text(encoding="utf8")
    )
    independent_cases = independent.cases()
    whole = samples.cases()
    keys = set(discover())
    reports = {key for key in keys if not key.startswith("utilities.")}
    if not keys:
        raise ValueError("No components found")
    for label, actual, expected in [
        ("practice", practice, keys),
        ("independent", independent_cases, keys),
        ("sample", whole, reports),
    ]:
        diff = set(actual) ^ expected
        if diff:
            raise ValueError(f"{label} manifest mismatch: {sorted(diff)}")
    result = {}
    for key in sorted(keys):
        checks = {"practice": practice[key], "independent": independent_cases[key]}
        for label, pairs in checks.items():
            if len(pairs) != PANEL_SIZE:
                raise ValueError(f"{key} needs {PANEL_SIZE} {label} cases")
        if key in whole:
            checks["sample"] = [whole[key]]
        result[key] = checks
    return result


def equal(actual, expected) -> bool:
    if type(actual) is not type(expected):
        return False
    if isinstance(expected, list):
        return len(actual) == len(expected) and all(
            equal(a, b) for a, b in zip(actual, expected)
        )
    return actual == expected


@dataclass
class Result:
    name: str
    passed: dict[str, int] = field(default_factory=dict)
    failures: list[str] = field(default_factory=list)

    def counts(self, label: str, group: dict) -> str:
        if label not in group:
            return "-"
        return f"{self.passed.get(label, 0)}/{len(group[label])}"


def check(name: str, group: dict, solve: Callable | None = None) -> Result:
    result = Result(name)
    try:
        if solve is None:
            solve = import_module("fentlab." + name).solve
    except Exception as exc:  # noqa: BLE001 - report the broken module and keep checking
        result.failures.append(f"{name} import: {exc}")
        return result
    for label, pairs in group.items():
        result.passed[label] = 0
        for n, (rows, expected) in enumerate(pairs, start=1):
            try:
                actual = solve(deepcopy(rows))
                if equal(actual, expected):
                    result.passed[label] += 1
                    continue
                error = f"expected {expected!r}, got {actual!r}"
            except Exception as exc:  # noqa: BLE001 - isolate errors to this input
                error = f"{type(exc).__name__}: {exc}"
            result.failures.append(f"{name} {label} #{n}: {error}")
    return result


def run() -> int:
    suite = panels()
    print(
        f"{'Component':<28} {'Status':<8} {'Practice':>9} {'Independent':>12} {'Sample':>8}"
    )
    passed = total = failed = 0
    for name, group in suite.items():
        r = check(name, group)
        status = "FAIL" if r.failures else "PASS"
        failed += bool(r.failures)
        passed += sum(r.passed.values())
        total += sum(map(len, group.values()))
        print(
            f"{name:<28} {status:<8} {r.counts('practice', group):>9} "
            f"{r.counts('independent', group):>12} {r.counts('sample', group):>8}"
        )
        for error in r.failures:
            print(error, file=sys.stderr)
    print(
        f"{len(suite) - failed}/{len(suite)} components passed | {passed}/{total} checks passed"
    )
    return int(bool(failed))
