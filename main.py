#!/usr/bin/env python3
"""One-line excuse for being late to work.

Writes a single original excuse line to /output/entry.txt
(falling back to ./output/entry.txt when /output is not writable).
Python 3 standard library only, no network, deterministic.
"""

import os
import sys

LINE = "My GPS sent me through a parade, a farmers' market, and a wedding I wasn't invited to."

MAX_CHARS = 160


def validate(text: str) -> str:
    """Normalise to exactly one line with one trailing newline.

    Raises ValueError when the line is empty, longer than the
    competition's 160-character limit, or contains a line break.
    """
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )
    return line + "\n"


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    for path in ("/output/entry.txt", "output/entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            return 0
        except OSError:
            continue
    print("error: could not write entry.txt to any output path", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
