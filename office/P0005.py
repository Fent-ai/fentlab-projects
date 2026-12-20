"""Count - staff file access among records with guest gateway down

Filter on guest gateway down and measure staff file access.
Count rows matching both the group and the signal.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff permission, guest permission, latency in milliseconds, staff file access and guest file access. Each field except latency is a binary flag.
"""


def solve(rows):
    count = 0
    for row in rows:
        staff_gateway, guest_gateway, dhcp, dns, file_service, staff_permission, guest_permission, latency_ms, staff_files_reachable, guest_files_reachable = row
        if guest_gateway == 0 and staff_files_reachable == 1:
            count = count + 1
    return count
