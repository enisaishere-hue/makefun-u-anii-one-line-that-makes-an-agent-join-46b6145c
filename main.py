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


def validate(line):
    """Return an error message if line breaks the entry rules, else None.

    The bounty takes exactly one line of 1-160 characters, so a stray
    newline would silently turn the entry into two lines and fail the
    gate; reject it here instead of writing a broken entry.txt.
    """
    if "\n" in line or "\r" in line:
        return "line must be a single line, without newline characters"
    if line != line.strip():
        return "line must not start or end with whitespace"
    if not 1 <= len(line) <= 160:
        return "line must be 1-160 characters, got %d" % len(line)
    return None


def main(argv):
    error = validate(LINE)
    if error:
        print(error, file=sys.stderr)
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
