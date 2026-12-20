"""Rate - port 443 among records with outbound traffic

Filter on outbound traffic and measure port 443.
Within the group, floor the percentage matching the signal. Returns None if the group is empty.

Rows contain direction (0 inbound, 1 outbound, 2 internal), blocked flag, TCP flag, destination port and whole KiB (-1 for missing). Only fictional data was used.
"""


def solve(rows):
    cohort_count = 0
    signal_count = 0
    for row in rows:
        direction, blocked, tcp_flag, port, size = row
        if direction == 1:
            cohort_count += 1
            if port == 443:
                signal_count += 1
    if cohort_count == 0:
        return None
    return 100 * signal_count // cohort_count
