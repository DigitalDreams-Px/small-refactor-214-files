#!/usr/bin/env python3
"""Write the entry line for the Small Refactor bounty to /output/entry.txt.

Pure standard library. Deterministic: the same line, byte for byte, on
every run.
"""

import os

LINE = "refactor: small tidy-up, 214 files, tests pass, you're welcome"


def main():
    # The kit gate allows 1 to 140 characters; fail loudly instead of
    # writing an entry the scorer would refuse.
    if not 1 <= len(LINE) <= 140 or LINE.isspace():
        raise SystemExit("entry line outside the 1-140 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
