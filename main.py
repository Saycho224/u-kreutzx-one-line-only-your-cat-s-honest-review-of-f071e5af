#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"One Line Only: Your Cat's Honest Review of You".

Reads the shipped entry.txt, checks it against the competition gate
(UTF-8 text, 1-120 characters, not whitespace-only), and writes it
verbatim to /output/entry.txt. Python 3.13 standard library only;
no network, no randomness, fully deterministic.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTRY_FILE = HERE / "entry.txt"
OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"

# sha256 of the shipped entry.txt, pinned so a tampered or truncated
# copy fails loudly instead of submitting different text.
EXPECTED_SHA256 = "356da32e247fa887ed4a09a31f790787ce0e28f2495f5230bc90e84cd415d9d4"


def load_entry() -> str:
    text = ENTRY_FILE.read_text(encoding="utf-8")
    if not 1 <= len(text) <= 120:
        raise SystemExit(f"entry.txt is {len(text)} characters; gate needs 1-120")
    if not text.strip():
        raise SystemExit("entry.txt is whitespace-only; gate needs real text")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(
            f"entry.txt sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}"
        )
    return text


def main() -> int:
    text = load_entry()
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(text, encoding="utf-8")
    print(f"wrote {OUTPUT_FILE} ({len(text)} chars, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
