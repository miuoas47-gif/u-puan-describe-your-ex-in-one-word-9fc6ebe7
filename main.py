"""Describe Your Ex in One Word — make.fun entry.

Writes a single word to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The word: "Unsubscribe".

Why this word: the judge weighs, in order, whether the word is instantly
readable as a verdict on an ex, comic punch, surprise, craft (exactly one
word, spelled correctly, no punctuation tricks) and recognition. "Unsubscribe"
treats the ex like a mailing list you finally opted out of: one word, plainly
spelled, no punctuation, instantly clear as a verdict ("I unsubscribed from
you"), surprising rather than the obvious insult, and universally relatable —
everyone has hit unsubscribe on something that kept showing up uninvited.
"""

import os

WORD = "Unsubscribe"


def main() -> None:
    # Enforce the competition's own gate before writing: the sealed scorer
    # accepts only UTF-8 text of 1 to 111 characters, not only whitespace,
    # and the judge's craft criterion wants exactly one word, spelled
    # correctly, with no punctuation tricks.
    if not (1 <= len(WORD) <= 111):
        raise SystemExit(f"word must be 1-111 chars, got {len(WORD)}")
    if WORD != WORD.strip() or any(ch.isspace() for ch in WORD):
        raise SystemExit("word must be exactly one word with no whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
