"""Entry for The GPS Has No Idea Where You Are.

A single line of dialogue in the voice of a GPS unit speaking to a
driver who is completely lost. The program validates a 200-character
gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 200


def build_entry() -> str:
    """Revised draft: confident wrong turn, cheerful fake reroute."""
    return (
        "Recalculating: in 400 feet, turn left — actually, never mind, "
        "at this point even I am guessing, but I say it with total "
        "confidence."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
