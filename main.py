#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

Writes one committed, single-sentence Bitcoin price call to
/output/entry.txt. No network, no dependencies, fully deterministic:
the same bytes on every run.
"""

import os

CALL = (
    "Bitcoin snaps back to $48,000 by Monday as the 16% flush exhausts "
    "weak hands at the $44,000 base and dip buyers step in."
)


def main() -> None:
    # Self-check the competition gate: 1-160 UTF-8 characters, one sentence.
    assert 1 <= len(CALL) <= 160, "call must be 1-160 characters"
    assert CALL.strip() == CALL and "\n" not in CALL
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
