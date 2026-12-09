"""Cat's one-line review of its human's life choices.

Reads the review line from line.txt next to this file and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (the file the judge reads), then prints it.
No network, no randomness: two runs write identical bytes.
"""

import os
from pathlib import Path


def main() -> None:
    line = Path(__file__).with_name("line.txt").read_text(encoding="utf-8").strip()
    # One line only: the judge gate is 1-199 characters, no extra whitespace.
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
