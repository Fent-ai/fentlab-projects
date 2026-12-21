"""Count - staff file access among records with guest gateway down

Filter on guest gateway down and measure staff file access. Count rows matching
both the group and the signal.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff
permission, guest permission, latency in milliseconds, staff file access and guest
file access. Each field except latency is a binary flag.

Output: int.

>>> solve([[0, 1, 1, 1, 1, 1, 1, 81, 0, 1], [1, 0, 1, 1, 1, 1, 0, 80, 1, 0]])
1
"""

DOWN = 0
REACHABLE = 1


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
        if guest_gateway == DOWN and staff_files_reachable == REACHABLE:
            count = count + 1
    return count
