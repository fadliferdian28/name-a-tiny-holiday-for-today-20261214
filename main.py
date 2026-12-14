#!/usr/bin/env python3
"""Name a Tiny Holiday for Today — make.fun entry.

Writes one tiny invented holiday (a name plus a one-line way to
celebrate it) to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

HOLIDAY = (
    "Houseplant's Birthday: dust your oldest plant's leaves, "
    "give it a proper drink, and sing it one quiet verse "
    "— it has earned it."
)

# The gate allows 1 to 140 characters; this holiday uses 127.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY)


if __name__ == "__main__":
    main()
