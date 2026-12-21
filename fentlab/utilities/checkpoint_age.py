"""Checkpoint age

Find the longest unsaved CPU interval. Rows contain CPU seconds and checkpoint
seconds. Zero or future checkpoints are ignored. Returns -1 if no usable pair
exists.

Output: int.

>>> solve([[30, 20]])
10
"""

NO_CHECKPOINT = 0
NO_AGE = -1


def solve(rows):
    max_age = NO_AGE
    for row in rows:
        cpu, checkpoint = row
        if checkpoint == NO_CHECKPOINT:
            continue
        if checkpoint > cpu:
            continue
        age = cpu - checkpoint
        if age > max_age:
            max_age = age
    return max_age
