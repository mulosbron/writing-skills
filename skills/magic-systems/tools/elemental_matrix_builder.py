#!/usr/bin/env python3
"""Elemental Magic Matrix Builder.

Generates Aristotle's four elements, the Chinese five phases (Wu Xing), or a
custom N-element + aether model, and adds microscale-limit and soul/X-factor
guardrails.
"""

import argparse
from typing import List


def render_aristotelian() -> str:
    return """# Elemental System: Aristotelian 2x2 Model + Aether

| Element | Temperature | Moisture | Humor | Season | Temperament |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Fire | Hot | Dry | Yellow Bile | Summer | Choleric / Ambitious |
| Air | Hot | Wet | Blood | Spring | Sanguine |
| Water | Cold | Wet | Phlegm | Winter | Phlegmatic |
| Earth | Cold | Dry | Black Bile | Autumn | Melancholic |

- **Fifth Essence (Quintessence / Aether):** Spirit, space, or a rare leader's power that fits none of the other 4 boxes.
- **Stopping Rule:** Do not descend to atoms/molecules; apply vibes-based categorization.
- **Soul Barrier (OP Protection):** Living bodies resist outside elemental interference; healing works only through the breach of an open wound."""


def render_wuxing() -> str:
    return """# Elemental System: Chinese Five Phases (Wu Xing)

- **Generating Cycle:** Wood -> Fire -> Earth -> Metal -> Water -> Wood
- **Overcoming Cycle:** Wood -> Earth -> Water -> Fire -> Metal -> Wood

| Phase | Direction | Season | Color | Symbolic Domain |
| :--- | :--- | :--- | :--- | :--- |
| Wood | East | Spring | Green | Growth, Wind, Thunder |
| Fire | South | Summer | Red | Transformation, Passion, Heat |
| Earth | Center | Late Summer | Yellow | Balance, Nourishment, Stability |
| Metal | West | Autumn | White | Sharpness, Order, Purification |
| Water | North | Winter | Black/Blue | Flow, Mystery, Wisdom |

- **Design Tip:** Turn the cycles of interaction and transformation between phases, not physical substance, into combat/ritual mechanics."""


def render_custom(elements: List[str], quintessence: str) -> str:
    n = len(elements)
    lines = [
        f"# Custom Elemental System ({n} Elements + {quintessence})",
        "",
        "## 1. Elements and the Interaction Ring",
        "",
    ]
    for i, elem in enumerate(elements):
        next_elem = elements[(i + 1) % n]
        opp_elem = elements[(i + n // 2) % n] if n >= 2 else elem
        lines.append(f"- **{elem}:** Next feed/flow -> *{next_elem}* | Opposing tension -> *{opp_elem}*")

    lines.extend([
        "",
        f"## 2. Fifth Essence / Wildcard Domain: {quintessence}",
        "",
        f"- **{quintessence}** covers phenomena that fit no other element box (soul, magic resistance, cosmic bond).",
        "",
        "## 3. Guardrails (OSP Principles)",
        "",
        "- **Microscale Stopping Rule:** Do not descend to the periodic table and cell biology; leave combinations as 'emergent fusion.'",
        f"- **{quintessence} Shield:** Prevents direct manipulation of the elements inside living beings (blood, bone, nerve electricity), so every duel does not instantly become a race to shut down a brain or blood.",
        "- **Wound Exception:** Physical damage weakens the shield; healing magic enters through that breach.",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Builds an elemental magic system matrix.")
    parser.add_argument("--model", choices=["aristotelian", "wuxing", "custom"], default="aristotelian", help="Elemental model")
    parser.add_argument("--elements", default="Wind,Water,Fire,Stone,Lightning,Life", help="Comma-separated elements for the custom model")
    parser.add_argument("--quintessence", default="Soul", help="X-factor / aether name for the custom model")
    args = parser.parse_args()

    if args.model == "aristotelian":
        print(render_aristotelian())
    elif args.model == "wuxing":
        print(render_wuxing())
    else:
        elems = [e.strip() for e in args.elements.split(",") if e.strip()]
        if len(elems) < 2:
            print("Error: the custom model needs at least 2 elements.")
            return 1
        print(render_custom(elems, args.quintessence))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
