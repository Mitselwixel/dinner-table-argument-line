#!/usr/bin/env python3
"""The Dinner Table Argument Line — make.fun entry (program/v1).

Writes exactly one line — an unpopular food opinion sharp enough to
start an argument at the dinner table — to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), then self-checks the result on every run.

Deterministic, stdlib only: no network, no randomness, no clock.
"""

import os
import stat
import sys

LINE = (
    "Reaching for the salt before tasting the food is telling the cook, "
    "in front of everyone, that their whole evening was just a rough draft."
)


def fail(message):
    print(f"self-check failed: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Self-check on every run: fail loudly instead of shipping a bad entry.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        fail("entry.txt does not round-trip byte-identical")
    text = written.decode("utf-8")  # raises on non-UTF-8
    if not 1 <= len(text) <= 180:
        fail(f"entry is {len(text)} characters, must be 1-180")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line with no newline")
    if text != text.rstrip():
        fail("entry has trailing whitespace")
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        fail(f"entry.txt mode is {oct(mode)}, expected 0o644")

    print(f"wrote {path} ({len(text)} characters, 1 line, mode 0644)")


if __name__ == "__main__":
    main()
