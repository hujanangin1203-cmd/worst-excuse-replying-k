#!/usr/bin/env python3
"""The Worst Excuse for Replying k — make.fun entry.

Thumb slipped, brain buffered, 'k' filed for emotional
bankruptcy: the entry lives in entry.txt next to this file.
This program copies that one line, unchanged, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output). Pure standard
library, deterministic, no network, no randomness, no arguments,
no clock: two runs write byte-identical output.
"""

import os
import sys
from pathlib import Path

MAX_CHARS = 280


def load_entry(here: Path) -> str:
    """Read the single-line entry, rejecting anything out of gate."""
    entry = (here / "entry.txt").read_text(encoding="utf-8").strip()
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    return entry


def main() -> int:
    here = Path(__file__).resolve().parent
    try:
        entry = load_entry(here)
    except (OSError, ValueError) as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(entry, encoding="utf-8")
    os.chmod(out_path, 0o644)
    # Read-back verification: the grader reads this file, so confirm
    # byte-for-byte that what was written is exactly the entry, and
    # that the file on disk is exactly as long as the entry in bytes.
    if out_path.read_text(encoding="utf-8") != entry:
        print("read-back mismatch: output differs from entry.txt", file=sys.stderr)
        return 1
    if out_path.stat().st_size != len(entry.encode("utf-8")):
        print("read-back mismatch: output size differs from entry.txt", file=sys.stderr)
        return 1
    print(f"wrote {len(entry)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
