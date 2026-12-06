#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty entry.

Writes one concrete Indonesian recipe (Nasi Goreng) to /output/entry.txt.
"""

import os

RECIPE = """Nasi Goreng — Indonesia's Smoky Fried Rice

Jakarta street-stall fried rice, fried egg on top. Serves 2.

Ingredients
- 400 g cold cooked rice, day-old
- 2 eggs
- 100 g chicken thigh, diced
- 3 shallots, sliced
- 3 garlic cloves, minced
- 1 red chilli, sliced
- 2 tbsp kecap manis (sweet soy)
- 1 tbsp soy sauce
- 1 tsp shrimp paste (terasi)
- 2 spring onions, chopped
- 3 tbsp vegetable oil
- Cucumber, tomato slices

Method
1. Heat 2 tbsp oil in a wok on high heat. Fry one egg sunny-side up until the edges crisp; set aside.
2. Fry shallots, garlic, chilli and shrimp paste for 1 minute until fragrant.
3. Add the chicken; stir-fry 3 minutes until cooked through.
4. Add the rice, kecap manis and soy sauce. Toss 3 minutes on high heat, pressing it to the wok to char lightly.
5. Stir in the spring onions and serve hot, topped with the egg, cucumber and tomato.

Glossy, caramel-brown rice, smoky at the edges, sweet-savoury, chilli hum — the runny yolk ties it together."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
