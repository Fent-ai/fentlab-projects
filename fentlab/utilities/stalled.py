"""Stall indicator

Rows are [running, seconds without CPU advance, sample age in seconds]. Count rows
with a running flag of 1, at least 90 seconds without CPU advance and a sample age
of 0 to 30 seconds. This is a reporting heuristic.

Output: int.

>>> solve([[1, 90, 0]])
1
"""

RUNNING = 1
STALL_SECONDS = 90
MIN_AGE_SECONDS = 0
MAX_AGE_SECONDS = 30


def solve(rows):
    count = 0
    for running, seconds_without_cpu_advance, age_of_sample in rows:
        if running == RUNNING:
            if seconds_without_cpu_advance >= STALL_SECONDS:
                if (
                    age_of_sample >= MIN_AGE_SECONDS
                    and age_of_sample <= MAX_AGE_SECONDS
                ):
                    count += 1
    return count
