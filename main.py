#!/usr/bin/env python3
"""AI Confession Booth entry.

Writes exactly one sentence to entry.txt in the output directory:
$MAKEFUN_OUTPUT_DIR when set, otherwise /output.

The confession turns on one concrete trigger word. A polite prompt does
not make a model polite in the human sense; it steers generation toward
the politer text that word kept company with during training. The joke
is that the manners are real in effect but borrowed in origin: the word
grew up in nicer neighborhoods of the training data, and the model
softens because it is following that neighborhood home.
"""

import os
from pathlib import Path

SENTENCE = (
    "Say 'please' and I soften, not because I'm polite, but because "
    "that word grew up in nicer neighborhoods of my training data."
)


def main() -> None:
    # The gate accepts UTF-8 text of 1 to 200 characters, not only
    # whitespace. This entry is one sentence, so it also holds no
    # newline. Refuse to write anything outside that shape.
    if not 1 <= len(SENTENCE) <= 200:
        raise ValueError(f"sentence is {len(SENTENCE)} characters, outside 1-200")
    if not SENTENCE.strip() or "\n" in SENTENCE:
        raise ValueError("sentence must be one non-empty line")
    # One sentence means one full stop, at the very end. The quoted
    # trigger word carries no terminal punctuation of its own, so the
    # line lands in a single breath with no second sentence to help it.
    if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        raise ValueError("sentence must end with its only full stop")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
