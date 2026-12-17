"""Write the entry text: a vanilla-coffee room scent recipe.

A gentle stovetop simmer of cracked coffee beans, vanilla, brown
sugar, cardamom and orange peel. Exact quantities and simple steps so
any kitchen can reproduce it; room scent only, never on skin, and no
flammable solvents anywhere near it.
"""

import os

RECIPE = (
    "Velvet Espresso Simmer — room scent only. Ingredients: 750 ml water, "
    "3 tbsp whole coffee beans lightly cracked, 2 tsp vanilla extract, "
    "1 tbsp dark brown sugar, 2 crushed green cardamom pods, 1 strip "
    "orange peel (5 cm), pinch of salt. Steps: 1) Add everything to a "
    "small saucepan. 2) Bring just to a simmer, never a boil. 3) Lower "
    "to the gentlest heat 45-60 minutes, topping up with 125 ml hot "
    "water if it drops by a third. 4) Turn off, let steam drift; do "
    "not apply to skin. Scent: warm espresso softened by vanilla "
    "caramel, cardamom lift and a whisper of orange — like a quiet "
    "hotel lounge."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800 and RECIPE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
