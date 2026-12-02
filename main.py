#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work to /output/entry.txt.
The excuse keeps a straight face, sounds like something a person would
actually tell a boss, and finds a premise the rest of the field will not
use -- no alarm, no traffic, no dog: a GPS that rerouted the commuter
through 2019. Verified locally: 90 characters, inside the 1-159 gate.
"""

import os

EXCUSE = (
    "My GPS rerouted me through 2019 and I have only just now found "
    "my way back to this decade."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 159, f"excuse length {len(text)} out of range"
    assert "\n" not in text, "excuse must be a single line"
    assert text == text.strip(), "excuse must not start or end with whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the excuse: no trailing newline, so the file holds
    # one line of 1-159 characters and nothing else.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
