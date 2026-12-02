#!/usr/bin/env python3
"""
Unified Worldbuilding Skillset CLI.

Run all 6 domain scripts from one entry point or run an end-to-end demo
combining Map/Cartography, Koppen Climate/Biome, Economy/Trade, Harbor Scoring,
Conlang Word Generation, and Diachronic Sound Evolution.
"""

from __future__ import annotations
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import koppen_biome_classifier as climate
import map_tectonics_and_cartography as carto
import economy_and_trade_sim as econ
import harbor_viability_scorer as harbor
import conlang_wordgen as wordgen
import conlang_diachronic_evolver as evolver


def run_full_demo() -> dict:
    return {
        "1_cartography": carto.generate_cartography_brief(
            "Kyon", "religious_narrative", ["convergent", "transform"]
        ),
        "2_climate_and_biome": climate.classify_climate_and_biome(
            climate.ClimateQuery(latitude=18, coastal_current="warm", wind_direction="onshore", large_30deg_monsoon_coast=True)
        ),
        "3_economy_onion": econ.build_onion_profile(
            "Shatar", "Fertile plains farming and spice trade", "hybrid", "feudal_hierarchical", "Serve as a trade hub and feed the imperial army"
        ),
        "4_currency_conversion": econ.convert_currency(2, "sari", "banu"),
        "5_harbor_score": harbor.score_harbor(
            harbor.HarborInput(name="Byzantium-Like Strait", harbor_type="strait", deep=9, open_space=8, safe_from_rocks=8, sheltered=9, trade_route_access=10, is_choke_point=True)
        ),
        "6_conlang_roots": wordgen.generate_words("CVC(A)", count=6, seed=42),
        "7_conlang_evolution": evolver.run_demo(),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Worldbuilding Skillset Unified CLI")
    parser.add_argument("--demo", action="store_true", help="Run an end-to-end demo covering all 5 domains")
    args = parser.parse_args()
    if args.demo or len(sys.argv) == 1:
        print(json.dumps(run_full_demo(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
