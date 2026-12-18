#!/usr/bin/env python3
"""One line: the funniest excuse for being late to work.

The whole entry is a single sayable sentence. I wanted something you
could actually deliver at the office door without it sounding like a
template -- a specific time, a specific animal, and a negotiation
that clearly did not go my way.
"""

from pathlib import Path

# 7:40 is doing a lot of work here: late enough that I was already
# cutting it fine, early enough that the goose had seniority.
LINE = (
    "Sorry I'm late — a goose took my driveway hostage at 7:40 "
    "and honked like a car alarm every time I tried to negotiate."
)


def validate(line: str) -> str:
    """Gate-check the entry before it ever reaches /output.

    The bounty asks for at most 160 characters on one line, so that
    is the contract enforced here -- tighter than the 500-character
    file gate, which means a line that passes this passes both.
    """
    cleaned = line.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be one line"
    assert 1 <= len(cleaned) <= 160, f"entry is {len(cleaned)} chars, limit is 160"
    # A joke you cannot say in one breath is not really one line.
    assert len(cleaned.split()) >= 8, "entry is too thin to land"
    return cleaned


def main() -> None:
    line = validate(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
