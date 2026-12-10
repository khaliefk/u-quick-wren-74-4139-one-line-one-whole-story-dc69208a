#!/usr/bin/env python3
"""One whole story in one line, written to a text file.

The story: a father keeps a porch light burning for eleven years
for the son who ran away. The night he finally gives up and screws
in a dead bulb on purpose, a key turns in the lock. The surrender
and the return land in the same breath, which is the whole arc:
waiting, letting go, and the door opening anyway.
"""

import os
import sys

ENTRY = (
    "For eleven years Elias left the porch light burning for his "
    "runaway son; the night he screwed in a dead bulb on purpose, "
    "a key turned in the lock."
)


LINE_BREAKS = ("\n", "\r", "\v", "\f", "\x85", "\u2028", "\u2029")


def check(text):
    """Reject anything outside the gate: UTF-8, 1-240 chars, one line.

    A whole story in one line also needs a turn, so the text must
    carry a semicolon with a real clause on each side of it. The
    setup sits before the semicolon; the reversal lands after it.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be text, got %s" % type(text).__name__)
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry is padded with whitespace")

    lines = text.splitlines()
    if len(lines) != 1:
        raise ValueError("entry spans %d lines; one line only" % len(lines))
    for number, line in enumerate(lines, start=1):
        if not line.strip():
            raise ValueError("line %d holds only whitespace" % number)
        if line != line.strip():
            raise ValueError("line %d is padded with whitespace" % number)
    for mark in LINE_BREAKS:
        if mark in text:
            raise ValueError("entry contains a line break: %r" % mark)
    if "\t" in text:
        raise ValueError("entry contains a tab; use plain spaces")

    if not 1 <= len(text) <= 240:
        raise ValueError("entry is %d chars; the gate is 1-240" % len(text))

    if ";" not in text:
        raise ValueError("entry has no turn; a story needs its semicolon")
    setup, _, turn = text.partition(";")
    if len(setup.split()) < 3:
        raise ValueError("setup before the semicolon is too thin")
    if len(turn.split()) < 3:
        raise ValueError("turn after the semicolon is too thin")
    if not text.endswith((".", "!", "?")):
        raise ValueError("entry must close with sentence punctuation")

    text.encode("utf-8")
    return text


def save(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        target = os.path.join(os.getcwd(), "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    return target


def run():
    entry = check(ENTRY)
    path = save(entry)
    print("entry ready: %d chars at %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(run())
