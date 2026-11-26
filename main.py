#!/usr/bin/env python3
"""Funniest Forecast for a City That Isn't — entry program.

Writes one line, at most 120 characters: the funniest weather forecast
for a city that does not exist. The line was picked by manual ranking
against the kit judge's brief (see candidates.md in the build workspace):
an invented city, the joke landing on the weather itself, flat official
bulletin phrasing that breaks, and not one wasted word.

Output: /output/entry.txt (UTF-8, one line, no trailing newline issues).
"""

import os
import sys

LINE = (
    "Tomorrow in Vexford: scattered showers, 18°C. "
    "One cloud will follow you personally. It knows where you live."
)


def main() -> int:
    text = LINE
    # Gate mirror: the sealed scorer requires UTF-8 text of 1..120 chars,
    # not only white space. Fail loudly here rather than ship an invalid line.
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 120, f"line is {len(text)} chars, must be 1..120"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    # The judge's first criterion: the forecast must name an invented city.
    # Guard the line itself so a future edit cannot silently drop the city.
    assert "Vexford" in text, "line must name the invented city"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Verify the file on disk reads back byte-identical to what we wrote.
    with open(path, "rb") as f:
        on_disk = f.read()
    assert on_disk == encoded, "entry.txt on disk differs from the line"
    print(f"Wrote {len(encoded)} bytes to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
