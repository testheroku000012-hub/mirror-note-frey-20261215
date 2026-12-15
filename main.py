#!/usr/bin/env python3
"""Sticky-note entry: one warm, funny line for the bathroom mirror."""

from pathlib import Path

# One sentence carries the joke and the kindness together: the shampoo
# bottle already heard the practice round, so today gets the real match
# and a coffee waiting at the finish.
NOTE = "Morning, love — you rehearsed that argument to the shampoo bottle for 20 minutes; go win the real one, coffee's on me."

OUTPUT_FILE = Path("/output/entry.txt")


def write_note(destination: Path) -> None:
    """Create the output folder if needed, then save the note as UTF-8."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(NOTE + "\n", encoding="utf-8")


def main() -> None:
    write_note(OUTPUT_FILE)


if __name__ == "__main__":
    main()
