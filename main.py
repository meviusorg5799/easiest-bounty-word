"""Write the single-word entry for 'The Easiest Bounty in the World'.

Reads entry.txt beside this script, validates the gate limits
(UTF-8, 1-280 characters, not only whitespace, exactly one word),
and writes the word plus a newline to the output directory.
"""

import os
import sys
from pathlib import Path


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    script_dir = Path(__file__).parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        fail(f"source file not found: {source}")

    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        fail(f"source file is not valid UTF-8: {exc}")
    except OSError as exc:
        fail(f"could not read source file: {exc}")

    # Allow at most one trailing newline; reject any other surrounding
    # whitespace so the shipped word is exactly what gets judged.
    word = text[:-1] if text.endswith("\n") else text
    if not word or word != word.strip():
        fail("entry is empty or has surrounding whitespace")
    if len(word) < 1 or len(word) > 280:
        fail(f"entry length {len(word)} is outside 1-280 characters")
    if len(word.split()) != 1 or any(ch.isspace() for ch in word):
        fail("entry must be exactly one word")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in word):
        fail("entry must not contain control characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(word + "\n", encoding="utf-8")
    except OSError as exc:
        fail(f"could not write output: {exc}")


if __name__ == "__main__":
    main()
