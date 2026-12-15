#!/usr/bin/env python3
"""Write the one-line excuse for missing the 9 AM call.

The line is built around a specific, lived-in morning disaster: a toddler
throwing up in her car seat three minutes before the call. The timestamps
(8:57, then 9:05) make it feel reported rather than invented, and the punch
lands in the final clause — by the time the call was underway, the parent
was wearing it too. No alarm clock, no traffic, no oversleeping.

Rationale: the excuse earns belief through specificity (8:57 / 9:05,
car seat) and sympathy through shared consequence, while staying at
111 characters — comfortably inside the 1-120 gate enforced below.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I missed the 9am call — my toddler threw up in her car seat "
    "at 8:57, and by 9:05 we were both wearing it."
)


def validate_excuse(text):
    """Enforce the 1-120 character gate before anything is written."""
    if not 1 <= len(text) <= 120:
        raise ValueError(f"excuse length {len(text)} outside gate 1-120")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def output_targets():
    """Yield candidate destinations, most specific first."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir) / "entry.txt"
    yield Path("/output/entry.txt")
    yield Path(__file__).resolve().parent / "entry.txt"


def main():
    line = validate_excuse(EXCUSE)
    for target in output_targets():
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
