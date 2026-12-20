"""Rate - outbound traffic among records with blocked events

Filter on blocked events and measure outbound traffic.
Within the group, floor the percentage matching the signal. Returns None if the group is empty.

Rows contain direction (0 inbound, 1 outbound, 2 internal), blocked flag, TCP flag, destination port and whole KiB (-1 for missing). Only fictional data was used.
"""


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        direction, blocked, tcp_flag, port, kib = row
        if blocked == 1:
            cohort_count += 1
            if direction == 1:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return 100 * signal_matches // cohort_count
