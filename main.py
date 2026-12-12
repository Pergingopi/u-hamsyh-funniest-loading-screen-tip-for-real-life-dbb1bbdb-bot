#!/usr/bin/env python3
"""Emit the adult-life loading tip the harness will judge.

One sentence, second person, pretending to help while the next level
of chores loads. Fixed text, standard library only, no fetching and
no dice rolls: identical input, identical entry file, every time.
"""

import os
import shutil
from pathlib import Path

# Eighteen words: inside the twenty-five word ceiling, and the whole
# line (110 characters) stays far below the 160 character gate.
LOADING_TIP = (
    "Tip: The laundry chair is not storage; it's a second wardrobe "
    "that silently judges you whenever guests arrive."
)

WORD_LIMIT = 25
CHAR_LIMIT = 160


def validated_tip():
    """Return the tip only if it still fits every stated limit."""
    tip = LOADING_TIP.strip()
    if not tip or len(tip) > CHAR_LIMIT:
        raise ValueError("character gate failed")
    if len(tip.split()) > WORD_LIMIT:
        raise ValueError("word gate failed")
    if tip.count(".") != 1 or "\n" in tip:
        raise ValueError("must remain a single sentence")
    return tip


def prepare_output():
    """Resolve and empty the output folder, keeping the folder itself.

    The grader may hand over a mount point, so the directory is never
    deleted; only whatever sits inside it is cleared away.
    """
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    for item in list(folder.iterdir()):
        if item.is_dir() and not item.is_symlink():
            shutil.rmtree(item)
        else:
            item.unlink()
    return folder


def write_entry(folder, tip):
    """Publish entry.txt world-readable and prove it read back clean."""
    target = folder / "entry.txt"
    target.write_text(tip + "\n", encoding="utf-8")
    os.chmod(target, 0o644)
    if target.read_text(encoding="utf-8") != tip + "\n":
        raise RuntimeError("written entry differs from the tip")
    return target


def main():
    tip = validated_tip()
    write_entry(prepare_output(), tip)
    print(tip)


if __name__ == "__main__":
    main()
