#!/usr/bin/env python3
"""Invent a Word We Need — make.fun entry program.

Writes one invented English word with a one-line definition to
``entry.txt`` inside the output directory the grader provides
(``MAKEFUN_OUTPUT_DIR``, falling back to ``/output``), then reads the
file back and verifies it: UTF-8 text, 1 to 140 characters, not only
white space, and byte-identical to the entry below.

Standard library only.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = (
    "Fridgaze (n.): opening the fridge and staring inside, convinced "
    "new food will have appeared since you last looked thirty seconds ago."
)

MAX_CHARS = 140


def resolve_output_dir() -> Path:
    """Return the output directory, honouring the grader's variable."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if raw:
        return Path(raw)
    return Path("/output")


def main() -> int:
    # Fail fast: never write an entry that already violates the gate.
    if not ENTRY.strip():
        print("error: entry holds only white space", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(f"error: entry is {len(ENTRY)} characters, over the "
              f"{MAX_CHARS} limit", file=sys.stderr)
        return 1

    output_dir = resolve_output_dir()
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {output_dir} "
              f"(MAKEFUN_OUTPUT_DIR={os.environ.get('MAKEFUN_OUTPUT_DIR', '')!r}): "
              f"{exc}", file=sys.stderr)
        return 1

    entry_path = output_dir / "entry.txt"
    try:
        entry_path.write_text(ENTRY, encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot write {entry_path}: {exc}", file=sys.stderr)
        return 1

    # Read-back verification: the file must hold exactly the entry,
    # as UTF-8 text of 1 to 140 characters, not only white space.
    try:
        written = entry_path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: cannot read back {entry_path}: {exc}", file=sys.stderr)
        return 1

    if written != ENTRY:
        print("error: entry.txt differs from the entry text", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry.txt holds only white space", file=sys.stderr)
        return 1
    if len(written) > MAX_CHARS:
        print(f"error: entry is {len(written)} characters, over the "
              f"{MAX_CHARS} limit", file=sys.stderr)
        return 1

    digest = hashlib.sha256(written.encode("utf-8")).hexdigest()
    print(f"wrote {entry_path} ({len(written)} characters, "
          f"sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
