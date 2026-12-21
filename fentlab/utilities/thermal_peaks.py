"""Peak readings

Find maximum package and GPU readings from [time, package, GPU] rows. Only values
in 1 through 119 count. Returns None for a missing channel. The bounds only filter
data for this report.

Output: list of two int or None values.

>>> solve([[0, 57, 40], [1, 65, 39]])
[65, 40]
"""

MIN_READING = 1
MAX_READING = 119


def solve(rows):
    max_pkg = None
    max_gpu = None
    for row in rows:
        ts, pkg, gpu = row
        if MIN_READING <= pkg <= MAX_READING:
            if max_pkg is None or pkg > max_pkg:
                max_pkg = pkg
        if MIN_READING <= gpu <= MAX_READING:
            if max_gpu is None or gpu > max_gpu:
                max_gpu = gpu
    return [max_pkg, max_gpu]
