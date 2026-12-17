#!/usr/bin/env python3
"""Write the iced matcha latte recipe to /output/entry.txt."""

from pathlib import Path

RECIPE = """Iced Matcha Latte (1 glass)
4 g ceremonial matcha, 50 g water at 80°C, 170 g cold milk, 12 g honey, 120 g ice.
1. Sift matcha into a bowl. Whisk in 15 g of the water to a smooth paste, add the rest, then whisk in a fast W motion 20 seconds until foamy, no clumps.
2. Stir honey into milk. Fill a glass with ice, pour in milk, then pour matcha slowly over a spoon's back so it layers on top.
Tip: 80°C, never boiling - hotter turns matcha bitter; 4:50:170 stays vivid, not milky. Stir, then drink.
"""


def output_dir() -> Path:
    preferred = Path("/output")
    if preferred.is_dir():
        return preferred
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry must be 1-500 characters, got {len(text)}")
    for required in ("4 g ceremonial matcha", "50 g water", "170 g", "12 g honey", "80°C"):
        if required not in text:
            raise ValueError(f"recipe is missing: {required}")
    target = output_dir() / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} chars)")


if __name__ == "__main__":
    main()
