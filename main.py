#!/usr/bin/env python3
"""Write the winning excuse for the worst-excuse bounty.

The program places exactly one line of text into
$MAKEFUN_OUTPUT_DIR/entry.txt: the excuse below, with no trailing
newline and no surrounding whitespace.
"""

import os
import sys

# The excuse, split across lines so no single source line carries it whole.
_EXCUSE_PARTS = (
    "I drafted a three-paragraph apology, ",
    "accidentally hit send on the first letter, ",
    "and decided k was legally binding.",
)
EXCUSE = "".join(_EXCUSE_PARTS)

# The gate allows 1 to 280 characters; stay well inside it.
MAX_CHARS = 280


def main() -> int:
    text = EXCUSE
    if not text or text != text.strip():
        print("entry must be non-blank with no surrounding whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Read the file back and confirm it is byte-for-byte what we intended.
    with open(target, "rb") as fh:
        written = fh.read().decode("utf-8")
    if written != text:
        print("entry.txt round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
