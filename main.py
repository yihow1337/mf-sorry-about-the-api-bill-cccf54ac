#!/usr/bin/env python3
"""Write the competition artifact to $MAKEFUN_OUTPUT_DIR/entry.txt (or /output).

The line itself lives in entry.txt beside this script, so there is one source
of truth. Reading a fixed file and writing it back is fully deterministic:
every run emits identical bytes. No network, no clock, no randomness, stdlib
only.
"""

import os
import pathlib
import sys

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"

MAX_CHARS = 140  # sealed gate: 1..140 UTF-8 characters
MAX_WORDS = 20  # task cap


def load_entry() -> str:
    """Read the line, dropping the file's trailing newline."""
    return SOURCE.read_text(encoding="utf-8").strip("\n")


def check(entry: str) -> None:
    """Fail loudly rather than ship an artifact the gate would reject."""
    if not entry.strip():
        sys.exit("entry is empty or whitespace only")
    if len(entry) > MAX_CHARS:
        sys.exit(f"entry is {len(entry)} characters, over the {MAX_CHARS} limit")
    if len(entry.split()) > MAX_WORDS:
        sys.exit(f"entry is {len(entry.split())} words, over the {MAX_WORDS} cap")


def output_dir() -> pathlib.Path:
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    entry = load_entry()
    check(entry)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(entry, encoding="utf-8")
    print(f"wrote {path} ({len(entry)} chars, {len(entry.split())} words)")


if __name__ == "__main__":
    main()
