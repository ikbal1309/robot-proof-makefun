#!/usr/bin/env python3
"""make.fun entry for Funniest "I'm Not a Robot" Proof Wins."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I just blew on a spoonful of ice cream and still checked "
    "my empty kitchen for witnesses, proving no intelligence here is artificial."
)

MAX_WORDS = 25
MAX_CHARS = 250


def validate_entry(text: str) -> None:
    stripped = text.strip()
    if not stripped:
        raise ValueError("Entry must not be empty or whitespace-only.")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"Entry length must be 1..{MAX_CHARS} chars, got {len(text)}.")
    words = stripped.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"Entry must be at most {MAX_WORDS} words, got {len(words)}.")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
