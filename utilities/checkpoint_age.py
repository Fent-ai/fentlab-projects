"""Checkpoint age

Find the longest unsaved CPU interval. Rows contain CPU seconds and checkpoint seconds. Zero or future checkpoints are ignored. Returns -1 if no usable pair exists.
"""


def solve(rows):
    max_age = -1
    for row in rows:
        cpu, checkpoint = row
        if checkpoint == 0:
            continue
        if checkpoint > cpu:
            continue
        age = cpu - checkpoint
        if age > max_age:
            max_age = age
    return max_age
