#!/usr/bin/env python3
"""Write a one-line Yelp review from a dog's point of view."""

import sys
from pathlib import Path

# SPDX-License-Identifier: MIT

LINE = (
    "★★★★☆ 4/5 — He vacuums up my expertly buried left sock like it's "
    "trash, yet nightly he lifts the blanket so I can steal his warm "
    "spot; terrible housekeeping, excellent human. Would live here again."
)


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")

    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    else:
        target = Path("/output/entry.txt")

    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(LINE + "\n", encoding="utf-8")
        print(fallback)
    else:
        print(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
