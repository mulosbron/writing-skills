#!/usr/bin/env python3
"""
Tectonics, Continent Workflow & Diegetic Cartography Brief Generator.

Generates tectonic landmark rules, step-by-step continent drafting plans,
and culturally grounded diegetic map design briefs.
"""

from __future__ import annotations
import argparse
import json

TECTONIC_RULES = {
    "convergent": {
        "mechanism": "Two plates collide; the oceanic plate subducts beneath the continental plate.",
        "landmarks": ["Sharp mountain ranges", "Volcanic arcs", "High plateaus", "Barriers that create rain shadows"],
    },
    "divergent": {
        "mechanism": "Plates move apart; magma rises to the surface.",
        "landmarks": ["Thin-crust rift valleys", "Inland seas", "Mid-ocean ridges"],
    },
    "transform": {
        "mechanism": "Plates grind past each other sideways.",
        "landmarks": ["Major fault lines", "Earthquake belts", "Offset riverbeds"],
    },
}

DIEGETIC_STYLES = {
    "navigation": {
        "historical_refs": ["Marshall Islands wave stick charts", "Inuit carved wooden coast maps", "Mercator (post-chronometer)"],
        "priority": "Route, current, wave refraction, and coastal safety.",
        "recommended_orientation": "North if there is a Pole Star/compass; may also follow ocean current/wind axes.",
    },
    "schematic_roads": {
        "historical_refs": ["Roman Tabula Peutingeriana", "London Tube Map"],
        "priority": "Settlements, road networks, and distances between stops (geographic shape is deliberately distorted).",
        "recommended_orientation": "Horizontal stretch along the main trade or imperial road.",
    },
    "religious_narrative": {
        "historical_refs": ["Hereford Mappa Mundi", "T-and-O Map", "Tabula Rogeriana (Mecca-centered)"],
        "priority": "Put the sacred place at the center; teach the mythic/religious story and cosmic order.",
        "recommended_orientation": "East (sunrise / Paradise) at the top, or the holy city at the exact center.",
    },
    "political_territorial": {
        "historical_refs": ["Babylonian/Chinese land survey maps", "French Cassini triangulation map", "Gall-Peters vs Mercator"],
        "priority": "Border claims, taxation, scientific superiority, or area/power propaganda.",
        "recommended_orientation": "A projection that shows the capital large and central; biased drawing on disputed borders.",
    },
    "river_centric": {
        "historical_refs": ["Ancient Egypt (direction of the Nile's flow)", "Ursula K. Le Guin - Always Coming Home (sacred springs)"],
        "priority": "Water sources, sacred springs, and the flow of the main river.",
        "recommended_orientation": "South at the top (river source up, delta down).",
    },
}

CONTINENT_WORKFLOW = [
    "1. Coastline: draw the working border; iterate at least twice with slightly skewed puzzle-piece continents and arc-shaped island groups.",
    "2. Graticule: add the latitude (equator) and longitude grid.",
    "3. Tectonics & Mountains: place ranges on convergent boundaries; do not seal off the middle of the continent, leave passes for interaction.",
    "4. Forests: set aside wild, explorable, resource-rich regions.",
    "5. Plains: found the main empires and trade centers here because farming and transport are easy.",
    "6. Rivers: always draw them flowing from high (mountains) to low (sea); place settlements on riverbanks and river mouths.",
    "7. Pencil Sketch: place narrative focal points (dragon, ruin, trade bridge) in the periphery as well as the center.",
    "8. Inking Rule: WRITE NAMES RIGHT AFTER the coastline (later there is no room), then add detail and Easter eggs.",
]


def generate_cartography_brief(world_name: str, style: str, boundaries: list[str]) -> dict:
    style_info = DIEGETIC_STYLES.get(style, DIEGETIC_STYLES["navigation"])
    tectonic_summary = {b: TECTONIC_RULES[b] for b in boundaries if b in TECTONIC_RULES}
    return {
        "world_name": world_name,
        "diegetic_style": style,
        "cartography_design": style_info,
        "tectonic_boundaries": tectonic_summary,
        "dual_map_tip": "For the same world, produce both an objective geographic map and this culture's distorted diegetic map full of unknowns.",
        "continent_workflow": CONTINENT_WORKFLOW,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Tectonic and Diegetic Cartography Design Tool")
    parser.add_argument("--world", default="Aethelgard", help="World or continent name")
    parser.add_argument("--style", choices=list(DIEGETIC_STYLES.keys()), default="religious_narrative")
    parser.add_argument("--boundaries", nargs="+", choices=list(TECTONIC_RULES.keys()), default=["convergent", "divergent", "transform"])
    args = parser.parse_args()
    print(json.dumps(generate_cartography_brief(args.world, args.style, args.boundaries), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
