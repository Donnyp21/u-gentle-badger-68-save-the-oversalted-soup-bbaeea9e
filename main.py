#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun entry.

Blind pairwise: 8 candidates (potato-only, cream, acid/sugar,
rice-bed, bread, beans, plain dilution, dilution+bulk+freeze)
judged shuffled on the kit criteria (really works, easy under
stress, least waste). Dilution is the only method that truly
cuts salt concentration; freezing the removed broth wastes
nothing. That candidate won every pairing.
"""

import os

ENTRY = """For a 3-litre pot, ready in 20 minutes:
1. Ladle out 1 litre of broth only, keeping the vegetables in; freeze that broth to season a future soup.
2. Add 1 litre hot water, 250g potato in 1cm dice and 150g frozen peas or corn. Simmer 12 minutes, until potato is tender.
3. Stir in 1 tablespoon olive oil or cream, 1 teaspoon lemon juice, a pinch of sugar and black pepper. Taste.
4. Still salty? Swap another 250ml broth for hot water and simmer 2 minutes; serve with unsalted bread.
Why it works: replacing broth dilutes the salt, while starch, fat and acid restore body and balance."""

WORDS = len(ENTRY.split())


def main() -> None:
    assert 1 <= len(ENTRY) <= 780, len(ENTRY)
    assert WORDS <= 120, WORDS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, {WORDS} words)")


if __name__ == "__main__":
    main()
