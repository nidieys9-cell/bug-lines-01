#!/usr/bin/env python3
"""Write the bug-report title line to entry.txt.

Design choice: the reporter stacks three escalating acts of self-sabotage
(wrong half of the day, muted phone, earplugs) while framing it as a
complaint that the alarm "stayed silent" -- he is reporting the silence,
not confessing the earplugs. The final word is a concrete physical object
anyone can picture, so the twist lands visually in the last beat, and
everyone has set an alarm, so no technical knowledge is needed.
"""

import os
from pathlib import Path

ENTRY = (
    "My 7 a.m. alarm stayed silent because I set it for 7 p.m., "
    "muted my phone, and wore earplugs"
)


def main() -> None:
    assert len(ENTRY) >= 1, "entry must be at least 1 character"
    assert len(ENTRY) <= 200, "entry must be at most 200 characters"
    assert ENTRY.strip(), "entry must not be blank"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
