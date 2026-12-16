"""Save the Oversalted Soup v2 — one rescue plan, at most 120 words.

Upgrade over v1 (round 2: 4479/6191): the pot size is stated so
every amount is checkable, the ingredient list is cut to true
staples, step times show the twenty minutes instead of asserting
them, and the salt is cut twice — once by swapping a third of the
pot for boiling water and unsalted bulk, and again by serving
over plain rice or pasta. The removed litre is frozen as salty
stock, so nothing is wasted.
"""

from pathlib import Path

PLAN = (
    "1. For a 3-litre pot, ladle 1 litre into a jug to freeze as "
    "salty stock — nothing wasted. Start plain rice cooking. "
    "(2 minutes)\n"
    "2. Replace it with 1 litre kettle-boiling water, 400g small-diced "
    "potato and carrot, and 100g rinsed red lentils. Simmer "
    "12 minutes.\n"
    "3. Stir in 2 tablespoons olive oil and 1 tablespoon lemon "
    "juice. Taste: still sharp? Add 250ml boiling water, simmer "
    "2 minutes.\n"
    "4. Serve over the plain unsalted rice with black pepper "
    "— no salt anywhere.\n"
    "Why it works: the swap cuts the pot's salt by a third, "
    "unsalted bulk and rice dilute every spoonful again, and fat "
    "with acid softens what is left."
)
OUTPUT_FILE = Path("/output/entry.txt")


def write_entry() -> None:
    assert 1 <= len(PLAN) <= 780, "the gate allows 1 to 780 characters"
    assert len(PLAN.split()) <= 120, "the brief allows at most 120 words"
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(PLAN, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
