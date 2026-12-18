"""Write one cold brew concentrate recipe to /output/entry.txt.

The recipe is built from weighed parts so every number the judge reads
(coffee grams, water grams, steep hours, dilution) stays consistent:
90 g of coarse coffee to 630 g of cold water is a 1:7 concentrate,
fridge-steeped 16 hours, paper-filtered without squeezing the grounds
(squeezing forces bitter fines through the filter), then diluted 1:1
as 100 g concentrate plus 100 g cold water.
"""

import os

COFFEE_G = 90
WATER_G = 630
STEEP_HOURS = 16
SERVE_G = 100
MAX_CHARS = 180


def recipe() -> str:
    """Assemble the numbered recipe from the weighed constants above."""
    ratio = WATER_G // COFFEE_G
    steps = [
        f"1) {COFFEE_G}g coarse coffee (sea-salt size) + {WATER_G}g cold "
        f"water (1:{ratio}), jar; stir 10s.",
        f"2) Fridge-steep {STEEP_HOURS}h.",
        "3) Paper-filter; never squeeze—bitter fines stay out.",
        f"4) Dilute 1:1 ({SERVE_G}g+{SERVE_G}g).",
    ]
    return " ".join(steps)


def check(text: str) -> None:
    """Fail loudly if the text ever drifts from the brief's five parts."""
    required = [
        f"{COFFEE_G}g",          # exact coffee grams
        f"{WATER_G}g",           # exact water grams
        "sea-salt size",         # grind cue
        f"{STEEP_HOURS}h",       # steep time
        "1:1",                   # dilution ratio
        "never squeeze",         # anti-bitterness secret
    ]
    missing = [part for part in required if part not in text]
    if missing:
        raise ValueError(f"recipe is missing: {missing}")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"recipe is {len(text)} chars, cap is {MAX_CHARS}")
    if WATER_G != COFFEE_G * 7:
        raise ValueError("brew ratio no longer matches the printed 1:7")


def main() -> None:
    text = recipe()
    check(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
