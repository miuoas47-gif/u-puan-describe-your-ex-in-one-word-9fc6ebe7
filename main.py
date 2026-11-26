#!/usr/bin/env python3
"""Describe Your Ex in One Word.

Prints the one-word verdict and writes it to output/entry.txt.
Deterministic: the same word, every run.
"""

from pathlib import Path

WORD = "unsubscribe"  # One word, 11 chars: the ex, unsubscribed like a newsletter.
MAX_CHARS = 111


def main() -> None:
    assert WORD.isalpha() and len(WORD.split()) == 1, "must be one word"
    assert 1 <= len(WORD) <= MAX_CHARS, "word must fit the cap"
    out_dir = Path(__file__).resolve().parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD + "\n", encoding="utf-8")
    print(WORD)


if __name__ == "__main__":
    main()
