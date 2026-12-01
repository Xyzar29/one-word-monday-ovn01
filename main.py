#!/usr/bin/env python3
"""One Word for Monday: Nova.

Writes the single-word replacement name for Monday to /output/entry.txt.
Deterministic: the same bytes on every run. No input, no network.
"""

import os
from pathlib import Path

WORD = "Nova"  # No trailing newline: the gate counts bytes, and on an
# exact rate tie the smaller text places first.


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
