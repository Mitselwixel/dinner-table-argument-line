#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one unpopular food opinion (max 180 characters, one line) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output), then self-checks the
result on every run: round-trip byte-identical, valid UTF-8, 1-180
characters, exactly one line, no trailing whitespace, mode 0644.
Fails hard if any check fails. Stdlib only, deterministic, no
network, no randomness, no clock.
"""

import os
import stat
import sys

LINE = (
    "Pineapple on pizza is fine. The real crime is people who eat "
    "pizza with a fork and knife at their own dinner table."
)


def main() -> int:
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 180:
        print(
            "error: entry length %d outside 1-180 characters" % len(LINE),
            file=sys.stderr,
        )
        return 1
    if "  " in LINE:
        print("error: entry contains double spaces", file=sys.stderr)
        return 1
    if LINE[-1] not in ".!?":
        print("error: entry must end with terminal punctuation", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Self-check: round-trip byte-identical.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != data:
        print("error: round-trip mismatch", file=sys.stderr)
        return 1
    text = raw.decode("utf-8")
    if text != LINE:
        print("error: decoded text differs from entry", file=sys.stderr)
        return 1
    if len(text) != len(LINE) or not 1 <= len(text) <= 180:
        print("error: length check failed", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("error: entry contains a newline", file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: trailing whitespace found", file=sys.stderr)
        return 1
    if os.path.getsize(path) != len(data):
        print("error: file size does not match entry bytes", file=sys.stderr)
        return 1
    mode = stat.S_IMODE(os.stat(path).st_mode)
    if mode != 0o644:
        print("error: mode is %o, expected 0644" % mode, file=sys.stderr)
        return 1

    print("wrote %s (%d chars)" % (path, len(LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
