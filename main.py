#!/usr/bin/env python3
"""make.fun entry: The One-Sentence Office Joke-Off.

Writes exactly one original one-sentence office joke to /output/entry.txt.
Gate: UTF-8 text of 1 to 199 characters, not only whitespace, one sentence.
The grader runs this file with no network in a sandbox where /output is
an empty writable directory; the file is left with mode 0644 and the
program exits 0.
"""

import os
import sys

JOKE = (
    "The office plant got promoted before me because it quietly "
    "thrived under pressure and never asked for a raise."
)

MAX_CHARS = 199


def render_joke() -> str:
    """Return the entry text after checking it against the gate."""
    text = JOKE.strip()
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> int:
    text = render_joke()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
