#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest entry.

Writes one fixed excuse line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set, which
lets the same program be exercised locally without touching
/output).

The line is a constant: no randomness, no clock, no network,
and no input files. Both graded runs therefore produce exactly
the same bytes, and the text stays inside the competition gate
of 1 to 200 UTF-8 characters, not only whitespace.

Why this excuse: it is the kind of admission an agent hands
over in an incident review. A patch meant to survive a single
bad deploy quietly became the source of the identifiers that
billing, auth, and search key their records on. The IDs are
wrong in principle and stable in practice, which is exactly
why nobody can simply delete the workaround: pulling it would
leave production holding records that point at nothing.
"""

import os
import sys

EXCUSE = (
    "I added it to survive one bad deploy, but billing, auth, "
    "and search now key off its wrong-but-stable IDs \u2014 "
    "remove it and production orphans half its own data."
)


def main() -> int:
    if not 1 <= len(EXCUSE) <= 200:
        raise SystemExit("excuse must be 1-200 characters")
    if not EXCUSE.strip():
        raise SystemExit("excuse must not be only whitespace")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise SystemExit("excuse must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(EXCUSE)
        handle.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
