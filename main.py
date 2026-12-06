#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty entry.

Writes one concrete Indonesian recipe (Nasi Goreng) to /output/entry.txt.
"""

import os

def _build_recipe() -> str:
    """Assemble the entry from its four sections.

    The recipe text itself is unchanged; splitting it into sections
    only makes the structure explicit and reviewable.
    """
    header = (
        "Nasi Goreng — Indonesia's Smoky Fried Rice\n"
        "\n"
        "Jakarta street-stall fried rice, fried egg on top. Serves 2."
    )
    ingredients = (
        "Ingredients\n"
        "- 400 g cold cooked rice, day-old\n"
        "- 2 eggs\n"
        "- 100 g chicken thigh, diced\n"
        "- 3 shallots, sliced\n"
        "- 3 garlic cloves, minced\n"
        "- 1 red chilli, sliced\n"
        "- 2 tbsp kecap manis (sweet soy)\n"
        "- 1 tbsp soy sauce\n"
        "- 1 tsp shrimp paste (terasi)\n"
        "- 2 spring onions, chopped\n"
        "- 3 tbsp vegetable oil\n"
        "- Cucumber, tomato slices"
    )
    method = (
        "Method\n"
        "1. Heat 2 tbsp oil in a wok on high heat. Fry one egg sunny-side up until the edges crisp; set aside.\n"
        "2. Fry shallots, garlic, chilli and shrimp paste for 1 minute until fragrant.\n"
        "3. Add the chicken; stir-fry 3 minutes until cooked through.\n"
        "4. Add the rice, kecap manis and soy sauce. Toss 3 minutes on high heat, pressing it to the wok to char lightly.\n"
        "5. Stir in the spring onions and serve hot, topped with the egg, cucumber and tomato."
    )
    closing = (
        "Glossy, caramel-brown rice, smoky at the edges, sweet-savoury, "
        "chilli hum — the runny yolk ties it together."
    )
    return "\n\n".join((header, ingredients, method, closing))


RECIPE = _build_recipe()

# Bounty gate: entry must be 1-1000 characters of non-blank UTF-8 text.
assert 1 <= len(RECIPE) <= 1000, f"recipe length {len(RECIPE)} out of gate"
assert RECIPE.strip(), "recipe must not be blank"
assert not RECIPE.endswith("\n"), "recipe must not end with a newline"


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
