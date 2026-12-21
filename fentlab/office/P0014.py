"""Rate - guest gateway up among records with staff permission

Filter on staff permission and measure guest gateway up. Within the group, floor
the percentage matching the signal. Returns None if the group is empty.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff
permission, guest permission, latency in milliseconds, staff file access and guest
file access. Each field except latency is a binary flag.

Output: int or None.

>>> solve([[0, 1, 1, 1, 1, 1, 1, 81, 0, 1], [1, 0, 1, 1, 1, 1, 0, 80, 1, 0]])
50
"""

UP = 1
ALLOWED = 1
PERCENT = 100


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        (
            staff_gateway,
            guest_gateway,
            dhcp,
            dns,
            file_service,
            staff_permission,
            guest_permission,
            latency_ms,
            staff_files_reachable,
            guest_files_reachable,
        ) = row
        if staff_permission == ALLOWED:
            cohort_count += 1
            if guest_gateway == UP:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return PERCENT * signal_matches // cohort_count
