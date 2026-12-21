"""Run the offline verification harness from the checkout."""

import argparse
import sys

from . import verify
from .find import find
from .transfer import replay


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m fentlab")
    commands = parser.add_subparsers(required=True)
    all_checks = commands.add_parser("verify", help="check all discovered components")
    all_checks.add_argument("--all", required=True, action="store_true")
    all_checks.set_defaults(action=verify.run)
    lookup = commands.add_parser("find", help="list projects or search by keyword")
    lookup.add_argument("words", nargs="*", help="all keywords must match")

    commands.add_parser("transfer", help="replay the rate-gap experiment").set_defaults(
        action=replay
    )
    args = parser.parse_args()
    try:
        if hasattr(args, "words"):
            return find(args.words)
        return args.action()
    except (ValueError, OSError, ImportError) as exc:
        print(f"Verification unavailable: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
