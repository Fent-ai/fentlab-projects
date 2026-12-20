"""Parallel CPU throughput

Estimate CPU seconds per 100 wall seconds from the first and last [wall seconds, cumulative CPU seconds] readings. Parallel work can exceed 100. Returns -1 for invalid intervals. This draft uses floating-point arithmetic and can truncate near integer boundaries.
"""


def solve(rows):
    if len(rows) < 2:
        return -1
    first_row = rows[0]
    last_row = rows[-1]
    wall_start = first_row[0]
    wall_end = last_row[0]
    cpu_start = first_row[1]
    cpu_end = last_row[1]
    wall_elapsed = wall_end - wall_start
    if wall_elapsed <= 0:
        return -1
    if cpu_end < cpu_start:
        return -1
    cpu_elapsed = cpu_end - cpu_start
    return int(cpu_elapsed / wall_elapsed * 100)
