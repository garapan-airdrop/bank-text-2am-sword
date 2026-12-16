#!/usr/bin/env python3
"""Deliver one 2 a.m. text from a bank account to its owner."""

import os
from pathlib import Path

TEXT = (
    "Your account here: $237.40 to a sword website at 2:03 a.m. leaves "
    "$12.06, which is somehow still not the sharpest thing you own."
)


def main() -> None:
    # The bounty gate is 179 characters; a bank text that rambles gets cut.
    assert len(TEXT) <= 179, f"bank text is {len(TEXT)} chars, over the 179 gate"
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "entry.txt").open("w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
