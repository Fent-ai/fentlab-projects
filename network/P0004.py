"""Rate - internal traffic among records with TCP traffic

Filter on TCP traffic and measure internal traffic.
Within the group, floor the percentage matching the signal. Returns None if the group is empty.

Rows contain direction (0 inbound, 1 outbound, 2 internal), blocked flag, TCP flag, destination port and whole KiB (-1 for missing). Only fictional data was used.
"""


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        direction, blocked, tcp_flag, dest_port, ki_bytes = row
        if tcp_flag == 1:
            cohort_count += 1
            if direction == 2:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return 100 * signal_matches // cohort_count
