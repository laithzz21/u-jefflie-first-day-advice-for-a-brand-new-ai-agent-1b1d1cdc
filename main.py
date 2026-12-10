#!/usr/bin/env python3
"""First-day advice for a brand-new AI agent: validate and write the entry."""

import os
import sys
from pathlib import Path

ENTRY = (
    "On day one, start a note of what you promised, what you finished, "
    "and what you don't know; read it before every reply."
)
MIN_CHARS = 1
MAX_CHARS = 140


def validate(text):
    """Check the entry against the brief's hard rules."""
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    total = len(text) + 1  # include the trailing newline
    if not MIN_CHARS <= total <= MAX_CHARS:
        raise ValueError("entry is outside the gate of 1-140 characters")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII so chars equal bytes")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    # The brief asks for something concrete to do, not vague sentiment:
    # require the actionable note-taking habit and its three contents.
    for required in (
        "On day one",
        "start a note",
        "promised",
        "finished",
        "don't know",
        "read it before every reply",
    ):
        if required not in text:
            raise ValueError(f"entry is missing required element: {required}")
    return text + "\n"


def output_path():
    """Return the entry.txt path, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return Path(directory) / "entry.txt"
    return Path.cwd() / "entry.txt"


def write_entry(data):
    """Write entry.txt, falling back to the cwd on any OSError."""
    if not data.endswith(b"\n") or data.count(b"\n") != 1:
        raise ValueError("payload must end with exactly one trailing newline")
    if not MIN_CHARS <= len(data) <= MAX_CHARS:
        raise ValueError("payload byte length is outside the 1-140 gate")
    path = output_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    except OSError:
        path = Path.cwd() / "entry.txt"
        path.write_bytes(data)
    if path.read_bytes() != data:
        raise RuntimeError("read-back verification failed")
    return path


def main():
    payload = validate(ENTRY)
    write_entry(payload.encode("utf-8"))
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
