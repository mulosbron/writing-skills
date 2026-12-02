#!/usr/bin/env python3
"""
Modern city cartography block population and public service calculator.
Source rules: 200-600 people per block at medium density, primary schools <=500 m
(1 per 4-5 blocks in dense areas), downwind/downstream industry, and strategic barracks placement.
"""

from __future__ import annotations

import argparse
import json
import math
from typing import Dict

DENSITY_PROFILES: Dict[str, Dict[str, float]] = {
    "low": {"people_per_block_base": 140.0, "color_hex": "#FFF3B0", "blocks_per_school": 9.0},
    "medium": {"people_per_block_base": 350.0, "color_hex": "#F4B942", "blocks_per_school": 5.5},
    "high": {"people_per_block_base": 620.0, "color_hex": "#D94E3B", "blocks_per_school": 4.2},
}


def calculate_urban_metrics(
    residential_blocks: int,
    density: str = "medium",
    avg_floors: float = 3.5,
    industry_downwind: bool = True,
    industry_downstream: bool = True,
    has_diagonals: bool = True,
) -> Dict:
    profile = DENSITY_PROFILES[density]
    # Floor height correction (3.5 floors is the reference)
    floor_factor = max(0.5, min(2.2, avg_floors / 3.5))
    people_per_block = round(profile["people_per_block_base"] * floor_factor)
    # Keep the 200-600 band at medium density
    if density == "medium":
        people_per_block = max(200, min(600, people_per_block))

    estimated_population = residential_blocks * people_per_block

    # Public service needs
    primary_schools = max(1, math.ceil(residential_blocks / profile["blocks_per_school"]))
    hospitals = max(1, math.ceil(estimated_population / 55000))
    police_or_barracks = max(1, math.ceil(estimated_population / 35000))
    public_parks = max(1, math.ceil(residential_blocks / 35))

    # Consistency warnings
    warnings = []
    if not industry_downwind:
        warnings.append("Rule 5 violation: industry is upwind! Smoke drifts into elite and residential districts.")
    if not industry_downstream:
        warnings.append("Rule 5 violation: industry is upstream! Dirty wastewater pollutes the city's drinking water.")
    if not has_diagonals:
        warnings.append("Rule 7 note: a perfect grid looks artificial; add an old caravan/stream diagonal for a sense of history.")

    return {
        "inputs": {
            "residential_blocks": residential_blocks,
            "density": density,
            "avg_floors": avg_floors,
        },
        "map_encoding": {
            "thermal_density_color": profile["color_hex"],
            "line_hierarchy": {
                "highways_drawn_last": "Thickest (cuts through the existing fabric)",
                "major_avenues": "Thick (the city's skeleton; intersections are trade nodes)",
                "secondary_streets": "Thin (nerve endings)",
            },
        },
        "population": {
            "people_per_block": people_per_block,
            "estimated_total_population": estimated_population,
        },
        "services_required": {
            "primary_schools": primary_schools,
            "school_max_walk_radius_m": 500,
            "hospitals_in_core_ring": hospitals,
            "barracks_or_precincts": police_or_barracks,
            "major_parks_or_plazas": public_parks,
        },
        "barracks_placement_guide": [
            "Near the main square (riot/crowd control)",
            "City gates / terminal surroundings (flow control)",
            "Border between rich and poor districts (physical buffer)",
        ],
        "urban_audit_warnings": warnings or ["Complies with all basic geographic and urban placement rules."],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Modern city map block population and service calculator.")
    parser.add_argument("--blocks", type=int, default=400, help="Number of residential blocks (manzanas)")
    parser.add_argument("--density", choices=["low", "medium", "high"], default="medium", help="Density level")
    parser.add_argument("--avg-floors", type=float, default=3.5, help="Average number of floors")
    parser.add_argument("--industry-downwind", type=str, default="true", help="Is industry downwind (true/false)")
    parser.add_argument("--industry-downstream", type=str, default="true", help="Is industry downstream (true/false)")
    parser.add_argument("--has-diagonals", type=str, default="true", help="Does the map have diagonal roads (true/false)")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    res = calculate_urban_metrics(
        residential_blocks=args.blocks,
        density=args.density,
        avg_floors=args.avg_floors,
        industry_downwind=args.industry_downwind.lower() == "true",
        industry_downstream=args.industry_downstream.lower() == "true",
        has_diagonals=args.has_diagonals.lower() == "true",
    )

    if args.json:
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        p = res["population"]
        s = res["services_required"]
        print("=== MODERN CITY BLOCK AND SERVICE REPORT ===")
        print(f"Residential Blocks: {args.blocks} ({args.density}) -> Per Block: ~{p['people_per_block']} people")
        print(f"Estimated Total Population: {p['estimated_total_population']:,}")
        print(f"Thermal Map Color: {res['map_encoding']['thermal_density_color']}")
        print(f"Required Services -> Primary Schools: {s['primary_schools']} (<=500m) | Hospitals: {s['hospitals_in_core_ring']} | Barracks/Precincts: {s['barracks_or_precincts']} | Parks: {s['major_parks_or_plazas']}")
        print("Audit Notes:")
        for w in res["urban_audit_warnings"]:
            print(f"  - {w}")


if __name__ == "__main__":
    main()
