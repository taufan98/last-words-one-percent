#!/usr/bin/env python3
"""Last Words at One Percent — a phone battery's final line at 1%.

Writes exactly one line of text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): the last words of a phone battery at 1%
before the screen goes black.

The line is petty, specific about the charger, and painfully true: a phone
really does linger at 1% for ages while its owner panics, with the charger
sitting right there unused.

Standard library only. No network, no secrets, no input files.
"""
import os
from pathlib import Path

LINE = (
    "I held 1% for two hours just to watch you panic. "
    "The charger was right there the whole time. Goodbye."
)


def main() -> None:
    # The gate requires 1-200 characters of non-whitespace UTF-8 text,
    # a single line.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit(f"entry line must be 1-200 non-blank chars, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry must be a single line")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    # The gate reads the file, not our variable: re-read it and confirm
    # exactly one line landed on disk, with no stray whitespace.
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n" or written.strip() != LINE:
        raise SystemExit("entry.txt on disk is not exactly the single entry line")
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
