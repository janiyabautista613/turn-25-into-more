#!/usr/bin/env python3
"""Write the one-line $25-in-7-days plan to the output path make.fun requires.

The grader runs `python3 -P -s /bot/main.py` with MAKEFUN_OUTPUT_DIR set;
the entry text is written to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
"""

import os
import sys

ENTRY = (
    "Buy 10 thrift-store board games at $2 each ($20) plus $5 on cleaning "
    "supplies, clean and list each at $10 on Facebook Marketplace today "
    "\u2014 target $100 in 7 days; unsold by day 4, cut to $5.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
