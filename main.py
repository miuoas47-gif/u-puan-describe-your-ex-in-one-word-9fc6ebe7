"""Describe Your Ex in One Word — make.fun entry.

The entry is a single word, "unsubscribe": one word that sums up an ex.
The program prints the word to stdout and writes it (plus a newline) to
entry.txt inside the output directory the grader provides.
"""

import os
from pathlib import Path

WORD = "unsubscribe"
OUTPUT_FILE = "entry.txt"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # The file holds the word plus one trailing newline: 11 chars + "\n".
    text = WORD + "\n"
    (output_dir / OUTPUT_FILE).write_text(text, encoding="utf-8")
    print(WORD)


if __name__ == "__main__":
    main()
