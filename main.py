#!/usr/bin/env python3
"""The Funniest Thing Your Washing Machine Would Say (make.fun).

Writes a single first-person line in the washing machine's voice to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: the machine is dramatic about the spin cycle -- it reframes the
twenty-minute spin as the only time anyone lets it scream. The voice could
only be a washing machine's (spin cycle, twenty minutes), the turn is a
surprise (spin = screaming), and the bite lands fast.
"""

import os
import sys

ENTRY = (
    "You call it a spin cycle. I call it the only twenty minutes "
    "a week anyone lets me scream."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(ENTRY)}")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
