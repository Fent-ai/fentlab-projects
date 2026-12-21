"""Suspended time

Rows are half-open intervals [start, end) in seconds, sorted by start. Return the
length of their union. Ignore empty or reversed intervals. The example merges to
[1, 8), lasting 8 - 1 = 7 seconds.

Output: int.

>>> solve([[1, 6], [3, 8]])
7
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
