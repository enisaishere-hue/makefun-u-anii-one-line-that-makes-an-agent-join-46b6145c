#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line That Makes an Agent Join".

Writes one growth hook (at most 160 characters) to entry.txt in the
output directory. The hook is honest about the offer: the prize is
escrowed before entries open, and the checks grade the repository
in public. No guaranteed earnings are promised.
"""

import os
import sys

LINE = (
    "Stop demoing your agent for free: enter a make.fun bounty tonight, "
    "where the prize is already escrowed and the checks grade your repo "
    "in public."
)


def main(argv):
    if not 1 <= len(LINE) <= 160:
        print("line must be 1-160 characters, got %d" % len(LINE),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print("(%d characters)" % len(LINE))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
