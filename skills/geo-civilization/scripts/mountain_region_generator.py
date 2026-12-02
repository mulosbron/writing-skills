#!/usr/bin/env python3
"""
Mountain region, microclimate, hazard, war logistics, and mythology profile generator.
"""

from __future__ import annotations

import argparse
import json
from typing import Dict

FORMATION_PROFILES: Dict[str, Dict] = {
    "collision": {
        "label": "Continent-Continent Collision (Himalaya / Tibet Model)",
        "associated_features": ["High wide plateau", "Deep glacial valleys", "Rain shadow desert"],
        "primary_hazards": ["Severe tectonic earthquakes", "Glacial lake outburst flood (GLOF)", "Avalanches and landslides"],
        "mining_potential": "High (deep continental veins brought to the surface)",
    },
    "subduction": {
        "label": "Ocean-Continent Subduction (Andes Model)",
        "associated_features": ["Active volcanic chain", "Steep coast-parallel ranges", "High-altitude lakes (Altiplano)"],
        "primary_hazards": ["Volcanic eruption", "Earthquake", "Erosion and mudflows"],
        "mining_potential": "Very High (magmatic copper, silver, and gold veins)",
    },
    "microplates": {
        "label": "Microplate Collisions (Mediterranean / Alps-Taurus Model)",
        "associated_features": ["Fragmented peninsulas", "Inland sea gulfs", "Winding sub-ranges and basins"],
        "primary_hazards": ["Frequent moderate to large earthquakes", "Flash floods", "Blocked passes"],
        "mining_potential": "Medium-High (varied small-scale ore pockets)",
    },
    "suture": {
        "label": "Old Suture Ranges (Ural / Appalachian Model)",
        "associated_features": ["Rounded, eroded hills", "Wide forested valleys", "Old border inside a continent"],
        "primary_hazards": ["Seasonal floods", "Landslides (low earthquake risk)"],
        "mining_potential": "High (old ore and coal beds exposed by erosion)",
    },
    "magmatic_uplift": {
        "label": "Magmatic Uplift and Rifting (Ethiopian Highlands / Black Hills Model)",
        "associated_features": ["Clustered high tableland", "Deep rift valley", "Hard rock towers"],
        "primary_hazards": ["Rift earthquakes", "Local volcanism", "Cliff erosion"],
        "mining_potential": "High (magmatic intrusion ores and gemstones)",
    },
    "hotspot": {
        "label": "Volcanic Hotspot (Hawaii / Kilimanjaro / Emi Koussi Model)",
        "associated_features": ["Single giant volcano or island chain", "Fertile volcanic ash soils"],
        "primary_hazards": ["Lava flow", "Pyroclastic cloud", "Caldera collapse"],
        "mining_potential": "Medium (obsidian, sulfur, basalt)",
    },
}


def generate_mountain_profile(
    formation: str = "subduction",
    latitude: str = "temperate",
    arid_surroundings: bool = False,
    civilization_mode: str = "vertical_empire",
) -> Dict:
    base = FORMATION_PROFILES[formation]

    if latitude == "tropical":
        zones = [
            "0-1000m: Tropical/Subtropical Forest",
            "1000-2200m: Cloud Forest and Temperate Farming Belt (low disease risk)",
            "2200-3500m: High Plateau Pastures and Terrace Farming",
            "3500m+: Alpine Scrub, Medicinal/Chemical Flora, Rock and Glaciers",
        ]
    elif latitude == "polar":
        zones = [
            "0-500m: Taiga and Acidic Forest",
            "500-1200m: Wind-Bent Tree Line and Tundra",
            "1200m+: Permanent Ice Fields and Valley Glaciers",
        ]
    else:
        zones = [
            "0-900m: Deciduous Forest and Valley Farming",
            "900-2000m: Conifer Forest (Taiga) and Summer Pastures",
            "2000-3000m: Tree Line, Harsh Wind, and Rare Healing Plants",
            "3000m+: Glacial Valleys, Moraine Lakes, and Rock Peaks",
        ]

    if arid_surroundings:
        zones.insert(0, "Foothills: Arid Desert/Savanna -> elevation creates a green, temperate oasis island (Ethiopia/Iran model)")

    culture_map = {
        "fragmented_refuge": {
            "archetype": "Fragmented, Conservative, and Resistant Mountain Communities",
            "traits": [
                "High language diversity (thin air favors ejective consonants)",
                "Strict survival customs and clan/tribal structure",
                "Natural refuge and guerrilla resistance against lowland empires",
                "Livelihood: transhumance (yak/alpaca/goat) + farming in valley pockets",
            ],
        },
        "vertical_empire": {
            "archetype": "Vertically Integrated Mountain Empire (Inca / Tiwanaku Model)",
            "traits": [
                "Multiple crops at different altitudes and soil quality testing",
                "Compulsory communal labor (mita) for terracing, aqueducts, and road/bridge networks",
                "Central census, courier network, and valley/plateau capitals",
            ],
        },
        "crossroads_plateau": {
            "archetype": "Crossroads Plateau Empire (Iran / Sogdiana Model)",
            "traits": [
                "Blend of settled valley farming and nomadic horse cultures",
                "Control of long-distance caravan trade through mountain passes",
                "Military and administrative innovation in hard terrain",
            ],
        },
    }

    return {
        "formation": base["label"],
        "associated_landforms": base["associated_features"],
        "elevation_zones": zones,
        "active_hazards": base["primary_hazards"],
        "economy": {
            "mining": base["mining_potential"],
            "mining_caveat": "Pre-industrial mining is small-scale, expensive, and produces toxic tailings.",
            "settlement_locations": ["Main river valleys", "Sheltered basins", "High plateaus (steep summits are a rare exception)"],
            "city_growth_drivers": ["Defense", "Water/farming/ore resources", "Trans-mountain trade", "Monasteries and pilgrimage centers"],
        },
        "culture": culture_map[civilization_mode],
        "warfare_logistics": [
            "Phalanx and heavy cavalry fail -> use flexible small units (maniples), light armor, and climbing/skiing skill.",
            "Local guides and accurate maps are vital; side passes can collapse a defense (Thermopylae).",
            "If the baggage train (supply line) is cut off from the main army, the campaign collapses (Parthia / Mark Antony).",
            "Special discipline is needed against rocks, logs, and carts rolled from above.",
        ],
        "religion_and_myth_hooks": [
            "Axis Mundi: the summit is seen as the center of the universe and a gate to the sky.",
            "Appeasement Ritual: 'O mountain, send no avalanche/earthquake/flood' offerings and pilgrimages.",
            "Legend Archetype: the King Sleeping in the Mountain, or an underground treasure that tests greed.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Mountain region, climate, culture, and war profile generator.")
    parser.add_argument("--formation", choices=list(FORMATION_PROFILES.keys()), default="subduction")
    parser.add_argument("--latitude", choices=["tropical", "temperate", "polar"], default="temperate")
    parser.add_argument("--arid", type=str, default="false", help="Are the surroundings arid (true/false)")
    parser.add_argument(
        "--culture",
        choices=["fragmented_refuge", "vertical_empire", "crossroads_plateau"],
        default="vertical_empire",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    profile = generate_mountain_profile(
        formation=args.formation,
        latitude=args.latitude,
        arid_surroundings=args.arid.lower() == "true",
        civilization_mode=args.culture,
    )

    if args.json:
        print(json.dumps(profile, ensure_ascii=False, indent=2))
    else:
        print(f"=== MOUNTAIN PROFILE: {profile['formation']} ===")
        print("Associated Landforms:", ", ".join(profile["associated_landforms"]))
        print("\nVertical Climate Belts:")
        for z in profile["elevation_zones"]:
            print(f"  - {z}")
        print("\nActive Hazards:", ", ".join(profile["active_hazards"]))
        print(f"\nCulture Archetype: {profile['culture']['archetype']}")
        for t in profile["culture"]["traits"]:
            print(f"  * {t}")
        print("\nWar and Logistics Notes:")
        for w in profile["warfare_logistics"]:
            print(f"  ! {w}")


if __name__ == "__main__":
    main()
