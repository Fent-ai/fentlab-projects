"""Count - staff gateway down among records with guest permission

Filter on guest permission and measure staff gateway down. Count rows matching
both the group and the signal.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff
permission, guest permission, latency in milliseconds, staff file access and guest
file access. Each field except latency is a binary flag.

Output: int.

>>> solve([[0, 1, 1, 1, 1, 1, 1, 81, 0, 1], [1, 0, 1, 1, 1, 1, 0, 80, 1, 0]])
1
"""

DOWN = 0
ALLOWED = 1


def solve(rows):
    count = 0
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
        if staff_gateway == DOWN and guest_permission == ALLOWED:
            count += 1
    return count
