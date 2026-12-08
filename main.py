#!/usr/bin/env python3
"""Your houseplant's one-line review of you.

Writes the review to entry.txt inside the output directory given by
OUTPUT_DIR (default /output). Standard library only, no network, no
secrets. The output directory itself is never removed or recreated --
files are only written inside it.
"""

import os

LINE = (
    "You water me like a rumor \u2014 rarely, and only when someone "
    "mentions it. Still, I grew. Three stars, and I'm being generous."
)


def main():
    assert 1 <= len(LINE.strip()) <= 199, "line must fit the 1-199 gate"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
