#!/usr/bin/env python3
"""Write the deadline excuse to entry.txt.

The file holds exactly that one sentence and nothing else: no trailing
newline, so it stays 122 bytes.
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
    # Make the output readable by any grader user, whatever the umask is.
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
