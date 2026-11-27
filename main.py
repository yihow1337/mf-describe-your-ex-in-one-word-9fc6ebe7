#!/usr/bin/env python3
"""Write the competition artifact: one word describing an ex.

The verdict is "Timeshare" -- shared on a schedule, sold to you as paradise,
impossible to get out of, and you keep paying long after you stop visiting.

The word lives in entry.txt beside this script so the text and the program
that ships it have one source of truth. Output is byte-identical on every
run: no clock, no randomness, no network, no trailing newline.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
MAX_CHARS = 111


def word():
    """The entry text: exactly one word, nothing else attached."""
    with open(SOURCE, encoding="utf-8") as fh:
        return fh.read().strip()


def main():
    text = word()

    # The gate: UTF-8, 1..111 characters, not only whitespace. The judge's
    # craft rule is stricter -- one word, no punctuation tricks -- so check it.
    if not 1 <= len(text) <= MAX_CHARS or len(text.split()) != 1 or not text.isalpha():
        print("entry text fails the gate: %r" % text, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)

    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
