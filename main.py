"""Save the Oversalted Soup — one rescue plan, at most 120 words.

Strategy: dilution is the only fix that truly lowers salt concentration,
so a third of the pot is set aside (frozen as salty stock, not wasted)
and replaced with hot water plus unsalted bulk. Cream, butter and lemon
then rebalance flavour. Fractions scale to any pot size, frozen
vegetables and kettle water keep the whole rescue inside 20 minutes,
and the plan ends with one plain line on why it works.
"""

from pathlib import Path

PLAN = (
    "1. Ladle one-third of the soup into a jar and freeze it as salty "
    "stock for later — nothing wasted.\n"
    "2. Stir in the same volume of kettle-hot water, 300g frozen peas "
    "or corn, and one potato in small dice. Simmer 10 minutes.\n"
    "3. Add 150ml cream (or milk) and 1 tablespoon unsalted butter. "
    "Simmer 2 more minutes.\n"
    "4. Taste. Still too salty? Stir in 250ml more hot water and "
    "simmer 2 minutes.\n"
    "5. Finish with 2 teaspoons lemon juice, black pepper and chopped "
    "herbs. Serve with plain bread.\n"
    "Why it works: replacing a third cuts the salt by a third, while "
    "unsalted bulk, fat and acid rebalance every spoonful."
)
OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    assert 1 <= len(PLAN) <= 780, "the gate allows 1 to 780 characters"
    assert len(PLAN.split()) <= 120, "the brief allows at most 120 words"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
