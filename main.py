#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans -- entrypoint.

Writes one warning label (plain text, one line, <=25 words, 1-180 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Python 3.13 standard library only; no network, no Pillow.
"""

import os
import sys

LABEL = "WARNING: Contents will say 'I'm five minutes away' for the next forty minutes."

def main() -> int:
    label = LABEL.strip()
    chars = len(label)
    words = len(label.split())
    assert 1 <= chars <= 180, f"label is {chars} chars, gate is 1-180"
    assert words <= 25, f"label is {words} words, cap is 25"
    assert label and not label.isspace(), "label must not be only whitespace"
    assert "\n" not in label, "label must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(label + "\n")
    # Read-back round-trip check: what is on disk must be exactly the label.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == label + "\n", "round-trip check failed"
    print(f"wrote {path} ({chars} chars, {words} words)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
