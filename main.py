#!/usr/bin/env python3
"""Write this entry's one-line apology to $MAKEFUN_OUTPUT_DIR/entry.txt.

The gate reads that file (1-200 UTF-8 characters, not only whitespace)
and the judge compares its text against the other entries. The entry
is a single sentence, written to be read aloud. The program takes no
input and writes the same text on every run, so its two graded runs
are byte for byte identical.
"""

import os
from pathlib import Path

ENTRY = "Sorry \u2014 I celebrated fixing your bug before noticing I'd flawlessly fixed a different one, and yours is still sitting right there."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
