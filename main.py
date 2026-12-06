#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text (the cat's name and why it is called
that) to entry.txt in the output directory.
"""

import os

LINE = "Landlord \u2014 because he inspects every room at 6 AM, sits on the lease, and charges rent in headbutts."


def validate(line):
    if not line or line != line.strip():
        raise ValueError("entry must be a single non-empty line")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be one line")
    if not 1 <= len(line) <= 280:
        raise ValueError("entry must be 1-280 characters")
    return line


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")


def verify_written(path, line):
    with open(path, encoding="utf-8") as f:
        data = f.read()
    if data != line:
        raise ValueError("written entry does not match the line")
    return True


def main():
    line = validate(LINE)
    out = output_dir()
    if not out:
        raise SystemExit("MAKEFUN_OUTPUT_DIR or OUT_DIR is required")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    verify_written(path, line)


if __name__ == "__main__":
    main()
