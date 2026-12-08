"""Entry for The GPS Has No Idea Where You Are.

A single line of dialogue in the voice of a GPS unit speaking to a
driver who is completely lost. The program validates a 200-character
gate and writes the line to /output/entry.txt.
"""

import os


MAX_CHARS = 200

ENTRY = (
    "Recalculating: great news, the exit you just missed was the "
    "wrong one anyway, so in 400 feet, turn left and trust me "
    "completely."
)


def build_entry() -> str:
    """Return the GPS line: confident wrong turns, cheerful guessing."""
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the competition gate: one line, within the limit."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
