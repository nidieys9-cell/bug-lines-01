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


def validate_entry(text: str) -> None:
    """Enforce the 1-200 character rule with actionable error messages."""
    assert len(text) >= 1, f"entry is empty (0 chars); need 1-200 characters"
    assert len(text) <= 200, (
        f"entry is {len(text)} chars; over the 200-character limit by "
        f"{len(text) - 200}"
    )
    assert text.strip(), "entry must not be blank or whitespace-only"


def main() -> None:
    validate_entry(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    payload = ENTRY + "\n"
    entry_path.write_text(payload, encoding="utf-8")

    # Read back and verify the exact bytes on disk, so a truncated or
    # mangled write fails loudly here instead of at judging time.
    written = entry_path.read_bytes()
    expected = payload.encode("utf-8")
    assert written == expected, (
        f"entry.txt mismatch: wrote {len(expected)} bytes, "
        f"read back {len(written)} bytes"
    )


if __name__ == "__main__":
    main()
