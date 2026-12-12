#!/usr/bin/env python3
"""Three ingredients, one expensive-tasting plate.

Butter, pasta and parmesan are cheap; the trick is emulsion.
Starchy pasta water, whisked in off the heat, turns melted
butter and cheese into a glossy sauce that clings like the
kind restaurants charge Manhattan prices for.
Standard library only, deterministic, no network.
Revised after gate check: ingredient and trick anchors asserted.
"""

import os
from pathlib import Path

INGREDIENTS = ("butter", "pasta", "parmesan")
TRICK = "save a cup of starchy pasta water, emulsify off the heat"
LINE = (
    "Butter, pasta, parmesan: save a cup of starchy pasta water, "
    "emulsify off the heat, finish with black pepper, and it eats "
    "like a $32 Manhattan plate."
)
MAX_CHARS = 160


def validate(line):
    """Gate: one trimmed line, cap respected, ingredients named."""
    if line != line.strip() or "\n" in line:
        raise ValueError("entry must be a single trimmed line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"{len(line)} chars over the {MAX_CHARS} gate")
    lowered = line.lower()
    missing = [name for name in INGREDIENTS if name not in lowered]
    if missing:
        raise ValueError(f"ingredients not named: {missing}")
    if "pasta water" not in lowered:
        raise ValueError("the trick went missing")
    return line


def main():
    line = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"served {len(line)} chars to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
