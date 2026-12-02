#!/usr/bin/env python3
"""
Culinary Culture and Material Life Generator.
Produces a culinary profile from fuel access, Dorian Fuller's pottery-agriculture sequence, staple, and labor/status dynamics.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


FUEL_METHODS = {
    "scarce": "Short high heat (chop fine and fry fast/wok) and heat transfer through water (gentle boiling/steam).",
    "abundant": "Large stone/clay ovens, cauldrons simmering all day, and long baking (poor households still keep efficient methods).",
    "geothermal": "Cooking in hot spring steam, lowering baskets into hot water, or ovens buried in volcanic soil.",
    "freeze_dry": "Freeze-drying by high-altitude night frost + daytime sun that bursts cell walls (long-life storage).",
}

TECH_SEQUENCE = {
    "agriculture_first": {
        "core_techniques": "Grinding, roasting, and baking dominate; pottery joins later for stews, oven dishes, and beer.",
        "signature_texture": "Dry, crusty, baked (bread, pita, flatbread, baked stew).",
        "translation_rule": "Foreign foods are translated into stew, casserole, or baked-dough formats in this culture.",
    },
    "pottery_first": {
        "core_techniques": "Boiling and steaming dominate; even when grain is ground it becomes steamed buns or boiled noodles.",
        "signature_texture": "Soft, moist, soupy, or steamed (porridge, noodles, steamed buns/dumplings).",
        "translation_rule": "Foreign dry/baked foods (e.g. bread) are made softer, moister, and filled in this culture.",
    },
    "simultaneous": {
        "core_techniques": "Grinding and pottery cooking together; a regional mosaic cuisine.",
        "signature_texture": "A combination of porridge, fermented drink/beer, flatbread, and boiled grain.",
        "translation_rule": "Foreign foods are adapted in both boiled and baked variations by class and region.",
    },
}

STATUS_ERA = {
    "pre_industrial": {
        "elite_food": "Refined foods that take excess labor and waste (fine white flour sifted for hours, crustless bread, rare spices).",
        "common_food": "Coarse-ground grains, bread bulked out with legume flour, or cheap local roots/fish.",
    },
    "industrialized": {
        "elite_food": "Status inversion: since mass-produced refined food is ordinary, artisan/crusty/whole-grain foods that look labor-intensive are prestigious.",
        "common_food": "Cheap mass-produced white bread, processed convenience foods.",
    },
}


def generate_culinary_profile(
    culture_name: str,
    staple_crop: str,
    fuel: str,
    tech_order: str,
    era: str,
    mill_owner: str,
) -> Dict[str, Any]:
    seq = TECH_SEQUENCE[tech_order]
    st = STATUS_ERA[era]
    return {
        "culture": culture_name,
        "staple_crop": staple_crop,
        "fuel_environment": fuel,
        "cooking_style": FUEL_METHODS[fuel],
        "fuller_tech_sequence": tech_order,
        "processing_identity": seq["core_techniques"],
        "expected_texture": seq["signature_texture"],
        "culinary_translation_rule": seq["translation_rule"],
        "labor_and_mills": {
            "mill_control": mill_owner,
            "labor_note": (
                f"The mill/processing infrastructure that reduces labor on the staple ({staple_crop}) is controlled by '{mill_owner}'; "
                "at household scale, heavy grinding/preparation labor draws the lines of gender and class."
            ),
        },
        "class_food_divide": st,
    }


def to_markdown(data: Dict[str, Any]) -> str:
    lines = [
        f"# Culinary Culture Profile: {data['culture']}",
        f"- **Staple:** {data['staple_crop']}",
        f"- **Fuel / Environment ({data['fuel_environment']}):** {data['cooking_style']}",
        f"- **Technology Sequence ({data['fuller_tech_sequence']}):** {data['processing_identity']}",
        f"- **Dominant Texture:** {data['expected_texture']}",
        f"- **Culinary Translation Rule:** {data['culinary_translation_rule']}",
        "",
        "## Labor Economy and Status Divide",
        f"- **Mill / Infrastructure Control:** {data['labor_and_mills']['labor_note']}",
        f"- **Upper-Class Status Food:** {data['class_food_divide']['elite_food']}",
        f"- **Lower-Class Daily Food:** {data['class_food_divide']['common_food']}",
    ]
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Culinary Culture and Material Life Generator")
    p.add_argument("--culture", required=True, help="Culture name")
    p.add_argument("--staple", required=True, help="Staple food (e.g. rice, wheat, black bamboo mushroom, potato)")
    p.add_argument("--fuel", choices=list(FUEL_METHODS.keys()), default="scarce")
    p.add_argument("--tech-order", choices=list(TECH_SEQUENCE.keys()), default="agriculture_first")
    p.add_argument("--era", choices=list(STATUS_ERA.keys()), default="pre_industrial")
    p.add_argument("--mill-owner", default="Local lord / guild monopoly", help="Actor controlling the mill and processing infrastructure")
    p.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = generate_culinary_profile(
        args.culture, args.staple, args.fuel, args.tech_order, args.era, args.mill_owner
    )
    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
