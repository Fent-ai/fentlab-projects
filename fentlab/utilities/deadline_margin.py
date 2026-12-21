"""Deadline margin

Find the smallest margin from [seconds until deadline, remaining seconds].
Negative remaining values mean unknown. Returns None if no estimate is available.

Output: int or None.

>>> solve([[40, 12], [5, 7]])
-2
"""

MIN_KNOWN_SECONDS = 0


def solve(rows):
    if not rows:
        return None
    best_margin = None
    for row in rows:
        deadline, remaining = row
        if remaining >= MIN_KNOWN_SECONDS:
            margin = deadline - remaining
            if best_margin is None or margin < best_margin:
                best_margin = margin
    return best_margin
