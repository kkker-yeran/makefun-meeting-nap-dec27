#!/usr/bin/env python3
"""Write the one-line meeting-nap excuse entry."""

import argparse
from pathlib import Path

TEXT = "Sorry, I wasn't asleep; I was nodding in agreement so hard that my head just kept going after the agenda stopped deserving it."


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the one-line entry.")
    parser.add_argument("--output", default="/output/entry.txt")
    args = parser.parse_args()

    assert TEXT.isascii(), "TEXT must be ASCII only"
    assert "\n" not in TEXT and "\r" not in TEXT, "TEXT must be a single line"
    assert len(TEXT) <= 160, "TEXT must be 160 characters or fewer"

    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="ascii")
    print(TEXT)


if __name__ == "__main__":
    main()
