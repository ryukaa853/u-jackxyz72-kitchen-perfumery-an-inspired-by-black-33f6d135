#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Black Opium recipe (make.fun entry).

Writes one beginner DIY perfume recipe (<=1000 characters) to
/output/entry.txt: grams per ingredient for a 50 g batch built on the
public Black Opium notes, mixing steps, maceration/curing, patch test.
"""

import os
import sys

ENTRY = """Inspired-by Black Opium, 50 g batch (about 55 ml, 20%). Need a 0.1 g scale, glass bottle, gloves.
Weigh into the bottle: vanilla absolute 2.5 g, coffee absolute 1.5 g, jasmine absolute 1.5 g, orange blossom absolute 1.0 g, pear accord (fragrance oil) 1.0 g, patchouli essential oil 1.0 g, cedarwood essential oil 1.0 g, pink pepper essential oil 0.5 g. That is 10 g of scent: vanilla and black coffee lead, white flowers soften, pear and pink pepper sparkle, patchouli and cedar ground it.
Add 40 g perfumer's alcohol (190-proof ethanol). Cap and shake 1 minute until clear; warm the capped bottle in warm water if absolutes stay thick.
Label with the date. Macerate 4 weeks in a cool dark cupboard, shaking daily the first week, then cure 1 more week untouched. If cloudy, chill overnight and pour through a coffee filter.
Patch test: dab a drop inside the elbow, wait 24-48 hours; use only if no redness or itch. Keep from eyes, broken skin and flames; stop if irritated."""

REQUIRED_NOTES = (
    "coffee", "vanilla", "jasmine", "orange blossom",
    "pear", "pink pepper", "patchouli", "cedar",
)


def output_path() -> str:
    """Default to the harness path; allow a local override for testing."""
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def check_entry(text: str) -> None:
    """Hold the line to the gate and the brief."""
    if not 1 <= len(text) <= 1000:
        raise ValueError("entry must be 1-1000 characters")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"missing note: {note}")
    for required in ("g ", "macerate", "cure", "patch test"):
        if required not in lowered:
            raise ValueError(f"missing requirement: {required}")


def main() -> None:
    check_entry(ENTRY)
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
