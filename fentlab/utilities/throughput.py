"""Parallel CPU throughput

Estimate CPU seconds per 100 wall seconds from the first and last [wall seconds,
cumulative CPU seconds] readings. Parallel work can exceed 100. Returns -1 for
invalid intervals. This draft uses floating-point arithmetic and can truncate near
integer boundaries.

Output: int.

>>> solve([[0, 0], [10, 30]])
300
"""

MIN_READINGS = 2
INVALID_INTERVAL = -1
WALL_SECONDS = 0
CPU_SECONDS = 1
PERCENT = 100


def solve(rows):
    if len(rows) < MIN_READINGS:
        return INVALID_INTERVAL
    first_row = rows[0]
    last_row = rows[-1]
    wall_start = first_row[WALL_SECONDS]
    wall_end = last_row[WALL_SECONDS]
    cpu_start = first_row[CPU_SECONDS]
    cpu_end = last_row[CPU_SECONDS]
    wall_elapsed = wall_end - wall_start
    if wall_elapsed <= 0:
        return INVALID_INTERVAL
    if cpu_end < cpu_start:
        return INVALID_INTERVAL
    cpu_elapsed = cpu_end - cpu_start
    return int(cpu_elapsed / wall_elapsed * PERCENT)
