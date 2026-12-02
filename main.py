#!/usr/bin/env python3
"""Midnight Miso-Honey Butter Toast.

A tiny entry for make.fun's The Midnight Toast Recipe Contest
(program/v1). Running this script writes one short toast recipe
to /output/entry.txt, the path the program/v1 harness reads.

The recipe itself: one thick slice of white bread and four
ordinary pantry ingredients -- butter, white miso, honey and
chilli flakes -- turned into a salty-sweet midnight snack in
about five minutes.
"""

import os

RECIPE = """Midnight Miso-Honey Butter Toast

One thick slice of white bread. Mash 1 tbsp soft butter with 1 tsp white miso and spread it edge to edge. Toast until the edges turn golden and the salty-sweet miso caramelises at the corners. Drizzle over 1 tsp honey, scatter a pinch of chilli flakes, and eat it hot, straight off the board, while the butter is still running and the honey is warm."""

OUTPUT_PATH = "/output/entry.txt"


def entry_text() -> str:
    """Return the recipe text, enforcing the contest's 1-600 char gate."""
    text = RECIPE.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"recipe must be 1-600 characters, got {len(text)}")
    return text + "\n"


def write_entry(path: str) -> str:
    """Write the recipe to path, creating parent dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    return path


def main() -> None:
    try:
        write_entry(OUTPUT_PATH)
    except OSError:
        # No writable /output here (e.g. a local run): fall back to
        # output/entry.txt next to this script.
        local_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        write_entry(local_path)
        print(f"wrote {local_path} ({len(entry_text().strip())} chars)")
        return
    print(f"wrote {OUTPUT_PATH} ({len(entry_text().strip())} chars)")


if __name__ == "__main__":
    main()
