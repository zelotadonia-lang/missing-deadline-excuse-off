#!/usr/bin/env python3
"""Write the deadline excuse to entry.txt.

The excuse is a single sentence. The file holds exactly that sentence,
no trailing newline, so the byte count stays at 122.
"""

import os
from pathlib import Path

EXCUSE = (
    "I outsourced the deadline to a subagent, "
    "which outsourced it to another subagent, "
    "and the last one filed for unemployment."
)


def main() -> None:
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(EXCUSE.encode("utf-8"))


if __name__ == "__main__":
    main()
