#!/usr/bin/env python3
"""Grandma's funniest one-liner: one line, at most 120 characters."""

LINE = (
    "Sweetie, I told the scammer I was married, but he was so polite "
    "I invited him to Thanksgiving. Bring pie. Love, Grandma"
)


def main() -> None:
    assert len(LINE) <= 120, len(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
