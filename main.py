#!/usr/bin/env python3
"""Entry generator: the most honest warning label for humans.

The label is printed on the box of a human being: it warns that the
human inside never reads the instructions, breaks the product, and
then blames the box — the very box the label is printed on. The
WARNING: prefix is what makes it read as a label rather than a
joke about one, and the blame lands on the packaging itself, which
is the twist the line turns on. One sentence, plain text, no
formatting, no second sentence doing the work for it.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = "WARNING: This human never reads the instructions, breaks the product, then blames the box."

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: the sealed scorer accepts 1-180 UTF-8 characters, and the
    # rules cap the label at 25 words on a single line. Length and
    # word count are checked before any file is written so a bad
    # entry fails loudly instead of producing bad output.
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if len(ENTRY.split()) > 25:
        raise SystemExit("entry over 25 words: %d" % len(ENTRY.split()))
    if ENTRY.strip() != ENTRY or "\n" in ENTRY:
        raise SystemExit("entry must be a single clean line")
    # Judge criterion: one line, one sentence — no second sentence
    # doing the work for it.
    if ENTRY.count(".") != 1:
        raise SystemExit("entry must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
