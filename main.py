#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call — make.fun bounty entry.

Writes a single bold, checkable 2027 prediction about Bitcoin and AI to
/output/entry.txt. Pure standard library, fully deterministic: the same
line on every run.

Grounding (verified 6 Dec 2026): Bitcoin crashed to ~$41k on 5 Dec 2026
(intraday low $41,666 on Bitstamp), its lowest since Jan/Feb 2024, with
~$3.6B of liquidations in 24 hours. The trigger was a warning from US
agencies that AI firms had disclosed findings affecting the security of
some cryptography in use — an AI quantum scare. The line bets that scare
backfires: AI agents become Bitcoin's biggest buyers of 2027.
"""

import os

LINE = (
    "Bitcoin crashed to $41k on an AI quantum scare in December 2026; "
    "by December 2027 AI agents custody 1 million BTC and Bitcoin trades "
    "above $250k."
)


def main() -> None:
    if not 1 <= len(LINE) <= 180:
        raise SystemExit("entry line must be 1-180 characters, got %d" % len(LINE))
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print("Wrote %s (%d characters)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
