#!/usr/bin/env python3
"""The Solana One-Liner Open — one-line entry.
The line imagines peer-to-peer solar energy traded on Solana.
Speed matters: the sale must settle before the cloud passes.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt):

    On Solana, a solar panel sells its sunlight to the house next door before the cloud passes.

Gate (competition.yaml): UTF-8 text, 1-200 characters, not only
whitespace, one line. The program enforces the gate itself before
writing, so a bad line can never be submitted by accident.
"""

import hashlib
import os
import sys

LINE = "On Solana, a solar panel sells its sunlight to the house next door before the cloud passes."

# Pinned digest of the exact bytes written (91 chars / 91 bytes).
# A tampered copy that changes even one character fails loudly
# instead of submitting a different line.
EXPECTED_SHA256 = "9a16451c0831a719042cb391bdfb04de2ec959d2ef74475e46423ed577d09a11"


def main() -> int:
    # Gate: 1-200 chars, one line, not only whitespace, no control chars.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} chars, gate allows 1-200")
    if LINE.strip() == "":
        raise ValueError("line is only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if any(ord(ch) < 0x20 and ch not in "\t" for ch in LINE):
        raise ValueError("line contains control characters")

    data = LINE.encode("utf-8")
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        raise ValueError("line digest mismatch: refusing to write")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
