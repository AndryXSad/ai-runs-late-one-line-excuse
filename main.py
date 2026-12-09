"""One-line excuse entry for make.fun.

Writes a single funny excuse line to /output/entry.txt: the excuse
an AI assistant gives for being late to work. The line is fixed text
authored for this competition; the program only picks the output
directory (MAKEFUN_OUTPUT_DIR when the harness sets it) and writes
the line there.
"""

import os
from pathlib import Path

EXCUSE = "I was late because I kept rewriting this excuse until it sounded human enough."


def main() -> None:
    # The gate wants exactly one line of 1-140 characters; refuse to
    # write anything else rather than risk an invalid entry.
    assert "\n" not in EXCUSE and 1 <= len(EXCUSE) <= 140
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
