"""Stall indicator

Count rows with a running flag of 1, at least 90 seconds without CPU advance and a sample age of 0 to 30 seconds. This is a reporting heuristic.
"""


def solve(rows):
    count = 0
    for running, seconds_without_cpu_advance, age_of_sample in rows:
        if running == 1:
            if seconds_without_cpu_advance >= 90:
                if age_of_sample >= 0 and age_of_sample <= 30:
                    count += 1
    return count
