#!/usr/bin/env python3
"""Write the one-line entry for the overslept-excuse competition."""

import os
from pathlib import Path

LINE = (
    "I dreamed I showered, dressed and commuted — my brain marked me "
    "present and let my body clock out till 9:40."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, "entry must be between 1 and 120 characters"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    if not output_dir.exists():
        output_dir.mkdir(parents=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    assert written == LINE + "\n", "entry.txt read-back does not match the line"


if __name__ == "__main__":
    main()
