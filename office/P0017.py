"""Rate - latency above 80 ms among records with guest gateway down

Filter on guest gateway down and measure latency above 80 ms.
Within the group, floor the percentage matching the signal. Returns None if the group is empty.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff permission, guest permission, latency in milliseconds, staff file access and guest file access. Each field except latency is a binary flag.
"""


def solve(rows):
    cohort_count = 0
    signal_matches = 0
    for row in rows:
        staff_gateway, guest_gateway, dhcp, dns, file_service, staff_permission, guest_permission, latency_ms, staff_files_reachable, guest_files_reachable = row
        if guest_gateway == 0:
            cohort_count += 1
            if latency_ms >= 81:
                signal_matches += 1
    if cohort_count == 0:
        return None
    return 100 * signal_matches // cohort_count
