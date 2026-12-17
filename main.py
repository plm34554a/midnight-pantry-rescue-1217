"""Midnight Pantry Rescue recipe card: writes the entry text to /output/entry.txt."""

import os

CARD = """MIDNIGHT PEANUT-CHILI NOODLES + CRISPY CHICKPEAS
Serves 1 - 12 min - no shopping, one pot + pan

INGREDIENTS
100g spaghetti/instant noodles (no seasoning packet)
120g chickpeas, drained (1/2 tin), patted dry
1 tbsp neutral oil + pinch of salt
Sauce 3-2-1: 3 tbsp peanut butter, 2 tbsp soy sauce, 1 tbsp rice
vinegar, 2 tsp sugar, 1 tsp chili crisp, 1/2 tsp garlic powder
120ml noodle water, reserved

METHOD
1. Boil salted water; noodles 1 min under packet time.
Reserve 120ml water, drain.
2. Meanwhile, oil on medium-high: chickpeas in one layer, still
2 min, shake, fry 2-3 min more until golden-spotted. Salt.
3. Serving bowl: whisk sauce + 80ml hot water until glossy,
like double cream.
4. Toss noodles 30 sec, adding remaining water 1 tbsp at a
time until strands shine and no sauce pools.
5. Chickpeas on top; eat from the bowl.

PRO TIP: Dry chickpeas + no early stirring = crunch; surface
water steams them soft. No chickpeas? Fried egg on top.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CARD)


if __name__ == "__main__":
    main()
