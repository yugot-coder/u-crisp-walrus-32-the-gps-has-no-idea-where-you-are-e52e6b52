#!/usr/bin/env python3
"""Entry for make.fun's "The GPS Has No Idea Where You Are".

Writes a single line of dialogue, spoken by a GPS unit to a driver who
is completely lost, to /output/entry.txt.

Standard library only. Deterministic: the same bytes every run.
"""

import hashlib
import os
import sys

LINE = "You have reached your destination. It is a field. I have never been prouder of us."


def gate_ok(text):
    """Mirror the competition gate: UTF-8 text of 1-200 characters,
    not only white space."""
    return 1 <= len(text) <= 200 and text.strip() != ""


def main():
    if not gate_ok(LINE):
        print("error: line fails the gate (must be 1-200 non-blank chars)",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # No trailing newline: the file holds exactly the line, 82 chars.
    with open(path, "wb") as f:
        f.write(data)
    # Read back and verify: the graded file must be exactly the line.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("error: wrote %d bytes, expected %d"
              % (len(written), len(data)), file=sys.stderr)
        return 1
    print(LINE)
    print("sha256:", hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
