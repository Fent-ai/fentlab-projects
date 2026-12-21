"""Replay the accepted transfer and test the shared rate-gap operation."""

from .engineering.P0012 import solve as engineering
from .office.P0002 import solve as office
from .samples import development
from .verify import check, panels


def as_office(rows):
    """Preserve group and signal truth, with different fields and units."""
    for repair, _, _, _, _, _, delay, _ in rows:
        # Slow first token maps to gateway down, repair maps to high latency.
        yield [int(delay < 5000), 1, 1, 1, 1, 0, 0, 81 if repair else 80, 0, 0]


def replay() -> int:
    suite = panels()
    failed = False
    print(
        "Historical record: direct draft rejected during validation. No executable baseline."
    )
    print("Replay: verified office example -> accepted engineering implementation.")
    for name in ("office.P0002", "engineering.P0012"):
        group = suite[name]
        r = check(name, group)
        print(name, *(f"{k} {r.counts(k, group)}" for k in group))
        for error in r.failures:
            print(error)
            failed = True

    # Exercise the same predicate transformation on every engineering batch.
    for batch in suite["engineering.P0012"].values():
        for rows, expected in batch:
            if (
                office(list(as_office(rows))) != expected
                or engineering(rows) != expected
            ):
                print("Cross-domain replay failed")
                failed = True

    rows = development("P0012")
    slow = [r for r in rows if r[6] >= 5000]
    fast = [r for r in rows if r[6] < 5000]
    print(
        f"Synthetic rows {len(rows)} | repairs {sum(r[0] for r in slow)}/{len(slow)} "
        f"vs {sum(r[0] for r in fast)}/{len(fast)} | gap {engineering(rows)} percentage points"
    )
    print("FAIL" if failed else "PASS")
    return int(failed)
