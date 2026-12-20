"""Count - staff gateway up among records with guest gateway down

Filter on guest gateway down and measure staff gateway up.
Count rows matching both the group and the signal.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff permission, guest permission, latency in milliseconds, staff file access and guest file access. Each field except latency is a binary flag.
"""


def solve(rows):
    count = 0
    for row in rows:
        staff_gateway, guest_gateway, dhcp, dns, file_service, staff_permission, guest_permission, latency_ms, staff_files_reachable, guest_files_reachable = row
        if staff_gateway == 1 and guest_gateway == 0:
            count += 1
    return count
