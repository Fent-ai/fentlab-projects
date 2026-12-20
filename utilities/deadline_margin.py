"""Deadline margin

Find the smallest margin from [seconds until deadline, remaining seconds]. Negative remaining values mean unknown. Returns None if no estimate is available.
"""


def solve(rows):
    if not rows:
        return None
    best_margin = None
    for row in rows:
        deadline, remaining = row
        if remaining >= 0:
            margin = deadline - remaining
            if best_margin is None or margin < best_margin:
                best_margin = margin
    return best_margin
