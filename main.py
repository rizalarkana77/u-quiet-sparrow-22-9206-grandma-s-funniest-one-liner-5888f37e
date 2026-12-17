#!/usr/bin/env python3
"""Grandma's funniest one-liner.

Prints exactly one line — at most 120 characters, no trailing
punctuation tricks — in an authentic grandma voice: polite to a
fault, hospitable past all caution, and signed off with love.
"""

MAX_LENGTH = 120

LINE = (
    "Sweetie, I told the scammer I was married, but he was so polite "
    "I invited him to Thanksgiving. Bring pie. Love, Grandma"
)


def validate(line: str) -> str:
    """Return ``line`` unchanged, or raise if it breaks the rules."""
    if not line.strip():
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"line is {len(line)} chars, max is {MAX_LENGTH}")
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
