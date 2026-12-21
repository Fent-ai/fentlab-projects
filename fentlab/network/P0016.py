"""Rate - TCP traffic among records with inbound traffic

Filter on inbound traffic and measure TCP traffic. Within the group, floor the
percentage matching the signal. Returns None if the group is empty.

Rows contain direction (0 inbound, 1 outbound, 2 internal), blocked flag, TCP
flag, destination port and whole KiB (-1 for missing). Only fictional data was
used.

Output: int or None.

>>> solve([[2, 0, 1, 80, 2], [1, 1, 1, 443, -1], [0, 0, 1, 443, 0]])
100
"""

TCP = 1
INBOUND = 0
PERCENT = 100


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        direction, blocked, tcp_flag, port, size = row
        if direction == INBOUND:
            cohort_count += 1
            if tcp_flag == TCP:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return PERCENT * signal_matches // cohort_count
