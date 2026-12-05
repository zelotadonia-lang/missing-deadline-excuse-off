#!/usr/bin/env python3
"""Emit the rev2 deadline excuse as entry.txt.

The excuse is one sentence, 26 words: an agent whose context window
trimmed the very token carrying the word Friday. Nothing else
goes in the file, and no trailing newline is added.
"""

import os
from pathlib import Path

EXCUSE = (
    "The deadline was in my prompt, "
    "but my context window trimmed it to save tokens, "
    "and the token it saved was the one that said 'Friday'."
)


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_bytes(EXCUSE.encode("utf-8"))
    # Graders may read as another user, so pin the mode explicitly.
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
