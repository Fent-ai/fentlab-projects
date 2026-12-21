"""One named pytest item per discovered component, including its worked example."""

import doctest
from importlib import import_module

import pytest

from fentlab import verify
from fentlab.utilities.pause_time import solve

SUITE = verify.panels()


@pytest.mark.parametrize("name", sorted(SUITE))
def test_component(name):
    result = verify.check(name, SUITE[name])
    assert not result.failures, result.failures
    module = import_module(f"fentlab.{name}")
    failed, tried = doctest.testmod(module)
    assert tried >= 1 and not failed


@pytest.mark.parametrize(
    ("intervals", "duration"),
    [
        ([], 0),
        ([[1, 6]], 5),
        ([[1, 6], [3, 8]], 7),
        ([[1, 3], [6, 9]], 5),
        ([[1, 8], [2, 4]], 7),
        ([[1, 3], [3, 5]], 4),
        ([[5, 5], [8, 7]], 0),
    ],
)
def test_half_open_union(intervals, duration):
    assert solve(intervals) == duration
