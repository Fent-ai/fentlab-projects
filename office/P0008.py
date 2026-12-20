"""Count - staff gateway down among records with guest permission

Filter on guest permission and measure staff gateway down.
Count rows matching both the group and the signal.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff permission, guest permission, latency in milliseconds, staff file access and guest file access. Each field except latency is a binary flag.
"""


def solve(rows):
    count = 0
    for row in rows:
        staff_gateway, guest_gateway, dhcp, dns, file_service, staff_permission, guest_permission, latency_ms, staff_files_reachable, guest_files_reachable = row
        if staff_gateway == 0 and guest_permission == 1:
            count += 1
    return count
