"""Run the offline verification harness from the checkout."""

import argparse
import sys

from . import verify


def main() -> int:
    parser = argparse.ArgumentParser(prog="python -m fentlab")
    commands = parser.add_subparsers(required=True)
    all_checks = commands.add_parser("verify", help="check all discovered components")
    all_checks.add_argument("--all", required=True, action="store_true")
    all_checks.set_defaults(action=verify.run)
    from .transfer import replay

    commands.add_parser("transfer", help="replay the rate-gap experiment").set_defaults(
        action=replay
    )
    args = parser.parse_args()
    try:
        return args.action()
    except (ValueError, OSError, ImportError) as exc:
        print(f"Verification unavailable: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
