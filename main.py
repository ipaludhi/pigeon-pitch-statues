#!/usr/bin/env python3
"""Pigeon Pitch, One Line — entrypoint.

Writes the one-line elevator pitch a city pigeon gives investors for its
startup to /output/entry.txt. The pitch is a fixed string: the program's
only job is to deliver it byte-identically, every run, in any sandbox.
"""

import os

ENTRY = "We poop on the statues, then charge the city to clean them — that's vertical integration, and the statues never complain."


def main() -> None:
    # Gate self-check: the sealed scorer needs 1-200 chars of non-whitespace
    # UTF-8 text. Fail loudly here rather than shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip(), "entry out of gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
