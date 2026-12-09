#!/usr/bin/env python3
"""Write one sentence -- the one-sentence debugging rule -- to
/output/entry.txt.

Stdlib only, no network, deterministic: the same sentence every run.
"""

import os

LINE = "When the bug won\u2019t reproduce, stop changing code and change one input at a time until the failure follows the input \u2014 then you own the bug, not the mystery."

# The gate requires one sentence of 1-200 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 200, "entry line must be a single line of 1-200 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
