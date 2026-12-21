"""Rate gap - latency above 80 ms among records with staff gateway down

Filter on staff gateway down and measure latency above 80 ms. Subtract the signal
percentage outside the group from that within the group. Floor each percentage
before subtracting. Empty groups yield None.

Rows contain staff gateway, guest gateway, DHCP, DNS, file service, staff
permission, guest permission, latency in milliseconds, staff file access and guest
file access. Each field except latency is a binary flag.

Output: int or None.

>>> solve([[0, 1, 1, 1, 1, 1, 1, 81, 0, 1], [1, 0, 1, 1, 1, 1, 0, 80, 1, 0]])
100
"""

DOWN = 0
SLOW_MS = 81
PERCENT = 100


def solve(rows):
    cohort_signals = 0
    cohort_count = 0
    other_signals = 0
    other_count = 0
    for row in rows:
        (
            staff_gw,
            guest_gw,
            dhcp,
            dns,
            file_svc,
            staff_p,
            guest_p,
            latency,
            staff_reach,
            guest_reach,
        ) = row
        is_signal = 0
        if latency >= SLOW_MS:
            is_signal = 1
        if staff_gw == DOWN:
            cohort_count += 1
            cohort_signals += is_signal
        else:
            other_count += 1
            other_signals += is_signal
    if cohort_count == 0 or other_count == 0:
        return None
    cohort_pct = cohort_signals * PERCENT // cohort_count
    other_pct = other_signals * PERCENT // other_count
    return cohort_pct - other_pct
