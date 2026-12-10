#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes a single line (<=140 chars) in the voice of the Moon reviewing
Earth after watching it for four billion years, to /output/entry.txt.

The line: the Moon pulls Earth's tides, and after four billion years
its "rent" is footprints on its face, floodlights ruining the night
it gave them, and one species finally staring back through glass.
Concrete Moon-specific observations (tides, lights, being stared back
at), a landlord's wit, and a quiet sting -- not generic space poetry.
"""

from pathlib import Path

LINE = (
    "Four billion years pulling their tides, and the rent is "
    "footprints, floodlights, and one species staring back through glass."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    # Read back: the gate counts bytes, so verify the file is exactly
    # the line -- no trailing newline, no extra whitespace.
    assert out.read_text(encoding="utf-8") == LINE


if __name__ == "__main__":
    main()
