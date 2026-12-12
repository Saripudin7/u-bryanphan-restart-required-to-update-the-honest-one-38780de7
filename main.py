#!/usr/bin/env python3
"""Write the honest restart-popup entry to entry.txt.

Deterministic, standard library only, no network access.
"""

import os
from pathlib import Path

ENTRY = (
    "Restart Required: I waited for 40 unsaved tabs, a half-filled form, "
    "and your meeting in 2 minutes to move one Settings icon. "
    "[Restart now] [Remind me mid-presentation]"
)


def validate_entry(entry):
    """Return entry unchanged if it satisfies the one-line gate."""
    if not 1 <= len(entry) <= 199:
        raise ValueError("entry must be 1-199 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    return entry


def write_entry():
    """Validate ENTRY and write it with a trailing newline."""
    entry = validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


def main():
    write_entry()


if __name__ == "__main__":
    main()
