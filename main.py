#!/usr/bin/env python3
"""Write a one-line excuse for nodding off in a meeting."""

import argparse
from pathlib import Path

ENTRY = (
    "Sorry, I wasn't asleep; I was nodding in agreement so hard that "
    "my head just kept going after the agenda stopped deserving it."
)


def check_entry(text: str) -> None:
    """Guard the contest constraints before anything is written."""
    assert text.isascii(), "entry must be plain ASCII"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 0 < len(text) <= 160, "entry must fit within 160 characters"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Save the meeting-nap excuse to a text file."
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="where to write the entry (default: /output/entry.txt)",
    )
    args = parser.parse_args()

    check_entry(ENTRY)

    destination = Path(args.output)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="ascii")
    print(ENTRY)


if __name__ == "__main__":
    main()
