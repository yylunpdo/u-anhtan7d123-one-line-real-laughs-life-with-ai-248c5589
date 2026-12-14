#!/usr/bin/env python3
"""One Line, Real Laughs: Life With AI Assistants entry.

Writes one funny line about daily life with AI assistants to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The joke: the speaker asked an assistant to make ordinary texts
sound confident, and the confidence overshot so far that a
grocery errand now reads like corporate warfare. The humour is
recognition -- assistants really do inflate tone on request --
plus the absurd gap between oat milk and a hostile takeover,
with aisle four as the contested territory.

Gate: UTF-8 text of 1 to 140 characters, not only whitespace.
This line is one sentence, no trailing newline.
Pure standard library, deterministic, no network, no input.
"""

import os
from pathlib import Path

ENTRY = (
    "My assistant turned my grocery list into a hostile takeover: "
    "'Acquire oat milk. Resistance is expected in aisle four.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    target.write_bytes(data)

    # Read back byte for byte: what the gate sees is what we wrote.
    assert target.read_bytes() == data
    print(ENTRY)


if __name__ == "__main__":
    main()
