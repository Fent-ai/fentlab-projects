"""Peak readings

Find maximum package and GPU readings from [time, package, GPU] rows. Only values in 1 through 119 count. Returns None for a missing channel. The bounds only filter data for this report.
"""


def solve(rows):
    max_pkg = None
    max_gpu = None
    for row in rows:
        ts, pkg, gpu = row
        if 1 <= pkg <= 119:
            if max_pkg is None or pkg > max_pkg:
                max_pkg = pkg
        if 1 <= gpu <= 119:
            if max_gpu is None or gpu > max_gpu:
                max_gpu = gpu
    return [max_pkg, max_gpu]
