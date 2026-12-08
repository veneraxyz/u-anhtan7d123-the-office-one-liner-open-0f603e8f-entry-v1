#!/usr/bin/env python3
"""The Office One-Liner Open - entry v1.

Writes a single office one-liner to <output>/entry.txt.
Deterministic: the same joke every run. Stdlib only.
"""

import os

JOKE = (
    "I told my manager I was drowning in work, so he booked a one-on-one "
    "to help — and assigned me a spreadsheet to log every task I'm "
    "drowning in, due before the meeting."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
