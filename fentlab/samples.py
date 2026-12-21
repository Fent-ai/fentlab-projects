"""Whole-sample replays. No personal activity, logs or model prompts."""

import math
from itertools import product


def network() -> list[list[int]]:
    """Regenerate the fictional traffic workload with its frozen draw order."""
    state = 37

    def draw(n):
        nonlocal state
        state = (1664525 * state + 1013904223) % (2**32)
        return state * n // (2**32)

    apps = ((443, 1), (53, 0), (443, 1), (443, 0), (8443, 1), (123, 0))
    events = []
    for minute in range(60):
        volume = (
            3
            + draw(7)
            + math.floor(
                14 * math.exp(-(((minute - 19) / 5) ** 2))
                + 22 * math.exp(-(((minute - 45) / 4) ** 2))
            )
        )
        for j in range(volume):
            inbound = draw(100) < 31
            internal = draw(12) == 0
            burst = minute == 45 and j < 11
            blocked = draw(20) == 0 or burst
            direction = 0 if burst else 2 if internal else 0 if inbound else 1
            # Preserve draws for fields the original simulator did not export.
            draw(9)
            if not burst:
                draw(3)
                draw(140)
            port, tcp = apps[draw(6)]
            size = (
                -1
                if blocked
                else (draw(80000) + (12582912 if minute in (33, 55) and j == 0 else 0))
                // 1024
            )
            stamp = minute * 60000 + draw(59850)
            draw(50000)
            events.append(
                (stamp, [direction, int(blocked), tcp, 8443 if burst else port, size])
            )
    return [row for _, row in sorted(events, key=lambda event: event[0])]


def office() -> list[list[int]]:
    """Exercise all binary configurations at three latency levels."""
    rows = []
    for flags in product((0, 1), repeat=7):
        staff, guest, dhcp, dns, service, allow_staff, allow_guest = flags
        ready = dhcp * dns * service
        for latency in (35, 80, 100):
            rows.append(
                [
                    *flags,
                    latency,
                    staff * ready * allow_staff,
                    guest * ready * allow_guest,
                ]
            )
    return rows


# Aggregate group sizes and hit counts. Construct entirely fictional rows for
# each report, preserving its two relevant predicates but no original record.
# Fields: total, in group, hits inside, hits outside, group field, signal field.
DEVELOPMENT = {
    "P0003": (8, 3, 1, 1, 7, 6),
    "P0006": (13, 2, 1, 1, 5, 0),
    "P0009": (19, 5, 1, 1, 6, 5),
    "P0012": (25, 9, 2, 0, 6, 0),
    "P0015": (30, 2, 1, 2, 1, 5),
}


def development(name: str) -> list[list[int]]:
    total, inside, hits, other_hits, group, signal = DEVELOPMENT[name]
    off = [0, 0, 1, 4, 10, 190, 4800, 490]
    on = [1, 1, 1, 4, 10, 210, 5200, 510]
    rows = []
    for i in range(total):
        row = off.copy()
        if i < inside:
            row[group] = on[group]
        if i < hits or inside <= i < inside + other_hits:
            row[signal] = on[signal]
        rows.append(row)
    return rows


# Frozen expected answers from the project records, independent of solve().
EXPECTED = {
    "network": {"P0004": 6, "P0007": 51, "P0010": 48, "P0013": 48, "P0016": 50},
    "office": {
        "P0002": 0,
        "P0005": 6,
        "P0008": 96,
        "P0011": 96,
        "P0014": 50,
        "P0017": 33,
    },
    "engineering": {"P0003": 33, "P0006": 1, "P0009": 20, "P0012": 22, "P0015": 43},
}


def cases() -> dict:
    rows = {"network": network(), "office": office()}
    return {
        f"{domain}.{name}": (
            development(name) if domain == "engineering" else rows[domain],
            answer,
        )
        for domain, reports in EXPECTED.items()
        for name, answer in reports.items()
    }
