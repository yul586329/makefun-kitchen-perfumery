#!/usr/bin/env python3
"""Write the entry for the make.fun bounty: Kitchen Perfumery: An Inspired-by Black Opium Recipe."""

import os
from pathlib import Path

ENTRY = "Midnight Pantry, 30 ml eau de parfum (inspired by Black Opium's notes, not its formula)\nFragrance oils: black coffee 2.4 g, vanilla 2.0 g, jasmine 0.9 g, orange blossom 0.7 g, pear 0.6 g, pink pepper 0.3 g, patchouli 0.7 g, cedar 0.4 g. Perfumer's alcohol 22 g.\n1. Weigh oils into a clean amber glass bottle; coffee and vanilla go in first so the bitter base anchors the sweetness.\n2. Add alcohol, cap, shake 30 seconds. The pear and pepper should sparkle on top, never shout.\n3. Macerate 14 days in a dark cupboard, shaking daily; then rest 3 more days untouched (curing) before first spray.\n4. Filter through a coffee filter if cloudy; bottle and label with the date.\nPatch test: one spray on the inner elbow, wait 24 hours; stop if red or itchy. Keep away from eyes, flames and broken skin; do not ingest. If it smells like a cafe, add 0.2 g patchouli; if too sweet, add 0.2 g coffee and rest a week."
LIMIT = 1000
MULTILINE = True


def validate(entry):
    if not entry or entry.strip() != entry:
        raise ValueError("entry must be non-empty without surrounding whitespace")
    if len(entry) > LIMIT:
        raise ValueError("entry exceeds the character limit")
    if not MULTILINE and ("\n" in entry or "\r" in entry):
        raise ValueError("entry must be one line")


def main():
    validate(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
