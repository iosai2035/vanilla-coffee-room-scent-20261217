#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short English recipe to /output/entry.txt (override with the
ENTRY_OUTPUT environment variable for local testing). The recipe is built
from a small data structure, assembled, validated, then written.
"""

import os
from pathlib import Path

TITLE = "Velvet Vanilla-Coffee Room Scent"

INGREDIENTS = [
    "950 ml water",
    "2 tbsp lightly crushed coffee beans",
    "1 tbsp cocoa nibs",
    "1 split vanilla bean",
    "1 tsp vanilla extract",
    "1 wide orange-zest strip",
    "3 cracked cardamom pods",
    "1 tsp brown sugar",
    "pinch of fine salt",
]

METHOD = (
    "Add all but the extract to a small pan. Bring to a bare simmer "
    "(never boil), cover 5 minutes, then uncover and simmer on lowest "
    "heat 30-45 minutes, topping up with hot water as needed. Stir in "
    "extract for the last 10 minutes; rest 5 minutes off heat."
)

SCENT = (
    "Roasted coffee softened by creamy vanilla, dry cocoa depth, bright "
    "orange lift and soft cardamom spice: balanced, cosy, quietly "
    "luxurious, with no note shouting."
)

SAFETY = (
    "Room scent only: do not drink or apply to skin; never let it boil "
    "dry or leave unattended."
)

REQUIRED = (
    "vanilla",
    "coffee",
    "950 ml",
    "2 tbsp",
    "1 tsp vanilla extract",
    "simmer",
    "30-45 minutes",
    "Room scent only",
    "do not drink",
)


def build_recipe() -> str:
    ingredients = "; ".join(INGREDIENTS)
    parts = [
        TITLE,
        f"Ingredients: {ingredients}.",
        f"Method: {METHOD}",
        f"Scent: {SCENT}",
        SAFETY,
    ]
    return "\n\n".join(parts)


def validate(text: str) -> None:
    assert 1 <= len(text) <= 800, f"recipe must be 1-800 chars, got {len(text)}"
    lowered = text.lower()
    for needle in REQUIRED:
        assert needle.lower() in lowered, f"missing required element: {needle}"
    text.encode("utf-8")  # must be valid UTF-8


def main() -> None:
    recipe = build_recipe()
    validate(recipe)
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(recipe, encoding="utf-8")
    print(recipe)
    print(f"\n[{len(recipe)} characters written to {output}]")


if __name__ == "__main__":
    main()
