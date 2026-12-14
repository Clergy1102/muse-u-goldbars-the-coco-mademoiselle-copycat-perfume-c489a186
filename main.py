#!/usr/bin/env python3
"""Velvet Citrus No. 9 - an original inspired-by perfume recipe.

Writes one short recipe (1-800 characters) to /output/entry.txt: bright
Sicilian orange and bergamot over May rose, jasmine and lychee, settling
into patchouli, vetiver, vanilla and white musk, with a black-tea twist.
"""

import os
from pathlib import Path

ENTRY = (
    "Velvet Citrus No. 9 (10 ml eau de parfum)\n"
    "Use skin-safe, IFRA-compliant fragrance oils. In a clean glass vial add "
    "base first: white musk 6 drops, patchouli 4, vanilla 3, vetiver 2. "
    "Heart: May rose 4, jasmine 3, lychee 2. Top: Sicilian orange FCF 3, "
    "bergamot FCF 3. Twist: black tea 1 drop for a dry, elegant edge. "
    "Top up with 8.5 ml perfumer's alcohol, cap and shake gently. Rest "
    "sealed 2-4 weeks cool and dark, shaking every few days; the citrus "
    "lifts first, florals bloom next, then a warm woody-musky dry-down. "
    "Patch-test before wear; keep from eyes, heat and sunlight."
)

MAX_CHARS = 800
REQUIRED = (
    "Sicilian orange", "bergamot", "May rose", "jasmine", "lychee",
    "patchouli", "vetiver", "vanilla", "white musk", "Patch-test",
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"Character count must be between 1 and {MAX_CHARS}.")
    for beat in REQUIRED:
        if beat not in entry:
            raise ValueError(f"Entry lost a required note: {beat}")
    if "drops" not in entry or "ml" not in entry:
        raise ValueError("Entry must give drop counts and a millilitre base.")


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")
    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY or len(written) != len(ENTRY):
        raise RuntimeError("Read-back verification failed.")
    print(f"{output_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
