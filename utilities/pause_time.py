"""Suspended time

Combine overlapping [start, end] intervals, presorted by start, and return the total duration. Non-positive intervals contribute nothing.
"""


def solve(rows):
    if not rows:
        return 0
    total_seconds = 0
    current_start = None
    current_end = None
    for row in rows:
        start, end = row
        if end <= start:
            continue
        if current_start is None:
            current_start = start
            current_end = end
        elif start <= current_end:
            if end > current_end:
                current_end = end
        else:
            total_seconds += current_end - current_start
            current_start = start
            current_end = end
    if current_start is not None:
        total_seconds += current_end - current_start
    return total_seconds
