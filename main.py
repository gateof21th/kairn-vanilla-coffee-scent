"""Write a short vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso, Room Only

Ingredients: 750 ml water; 35 g coffee beans; 1/2 vanilla pod, split, seeds scraped; 40 g dark brown sugar; 5 cm orange peel, no pith; 2 cardamom pods, bruised; 1/4 tsp salt.

1. Crack beans coarsely (rolling pin). Dry-toast with sugar in a 1-litre pan, medium heat, 2 minutes, until toffee-scented, not smoking.
2. Add water, peel, cardamom, salt (rounds bitterness). Simmer uncovered 15 minutes at lazy bubbles, never hard-boiling.
3. Off heat, add vanilla; cover 5 minutes. Vanilla last stays silky, not cooked flat.
4. Strain into a heatproof bowl; leave in room 2 hours. Rewarm once with 100 ml water. Room only, never on skin.

Scent: orange-cardamom sparkle over roast coffee, settling into vanilla toffee: plush, balanced, a hotel lounge after espresso.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
