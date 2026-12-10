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


def check(text):
    """Reject anything outside the gate: UTF-8, 1-240 chars, one line."""
    if text != text.strip() or not text:
        raise ValueError("entry is empty or padded with whitespace")
    if len(text) > 240:
        raise ValueError("entry is %d chars; the limit is 240" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry has to fit on a single line")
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
