"""Tom yum upgrade of one pack of instant noodles (variant B).

Writes the recipe text to /output/entry.txt first, then (guarded) to
./entry.txt. No network, no secrets, no reads outside the repo.
Deterministic: the same text on every run.
"""

import os

TEXT = """Tom Yum Upgrade: one 80 g pack chicken instant noodles. Broth: 500 ml water, seasoning sachet, 1 tbsp tom yum paste, 1 stalk lemongrass bruised, 2 torn kaffir lime leaves, 1 tsp fish sauce. Protein: 80 g peeled prawns. Vegetables: 60 g sliced mushrooms, 6 cherry tomatoes, 1 spring onion. Egg: 1 egg, 6½ minutes, jammy. Toppings: 1 tbsp fried shallots, 1 tsp chilli oil, 5 coriander leaves. Method: boil water on high; add lemongrass and lime leaves, simmer 3 min medium. Stir in paste, fish sauce, prawns; simmer 2 min. Cook noodles separately 2 min, drain. Add mushrooms and tomatoes to broth, simmer 1 min. Bowl the noodles, ladle broth over, top with egg, spring onion, shallots, chilli oil, coriander; finish with 1 tsp lime juice. Variations: swap prawns for 100 g shredded chicken; swap mushrooms for 60 g baby corn. Tips: cook noodles separately so they stay springy; lime juice off the heat keeps it bright; balance broth first — ½ tsp sugar if too sharp, ½ tsp fish sauce if too flat."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
