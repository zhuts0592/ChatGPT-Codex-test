#!/usr/bin/env python3
"""Simple command-line Pomodoro timer."""

from __future__ import annotations

import argparse
import sys
import time


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Run a Pomodoro timer from the terminal. "
            "Default cycle is 25m focus + 5m break."
        )
    )
    parser.add_argument("-f", "--focus", type=int, default=25, help="Focus duration in minutes.")
    parser.add_argument("-b", "--break", dest="break_minutes", type=int, default=5, help="Break duration in minutes.")
    parser.add_argument("-c", "--cycles", type=int, default=4, help="Number of pomodoro cycles to run.")
    parser.add_argument(
        "--seconds",
        action="store_true",
        help="Treat focus/break values as seconds (useful for testing).",
    )
    return parser.parse_args()


def countdown(seconds: int, label: str) -> None:
    print(f"\n{label} started ({seconds}s)")
    for remaining in range(seconds, 0, -1):
        mins, secs = divmod(remaining, 60)
        sys.stdout.write(f"\r{label}: {mins:02d}:{secs:02d}")
        sys.stdout.flush()
        time.sleep(1)

    sys.stdout.write("\r")
    sys.stdout.flush()
    print(f"{label} complete! \a")


def main() -> None:
    args = parse_args()

    if args.focus <= 0 or args.break_minutes <= 0 or args.cycles <= 0:
        raise SystemExit("Focus/break durations and cycles must be positive integers.")

    multiplier = 1 if args.seconds else 60
    focus_seconds = args.focus * multiplier
    break_seconds = args.break_minutes * multiplier

    print(
        "Pomodoro starting: "
        f"{args.cycles} cycle(s), focus={args.focus}{'s' if args.seconds else 'm'}, "
        f"break={args.break_minutes}{'s' if args.seconds else 'm'}"
    )

    for cycle in range(1, args.cycles + 1):
        countdown(focus_seconds, f"Cycle {cycle}/{args.cycles} Focus")
        if cycle < args.cycles:
            countdown(break_seconds, f"Cycle {cycle}/{args.cycles} Break")

    print("\nAll pomodoro cycles finished. Great work!")


if __name__ == "__main__":
    main()
