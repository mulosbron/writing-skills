#!/usr/bin/env python3
"""
5-Era City Placement, Fall Line, City-State, and Momentum Scorer.
Evaluates candidate sites in the Ancient, Pre-Industrial, Industrial, Post-Industrial, and Future eras.
"""

from __future__ import annotations

import argparse
import json
from typing import Any, Dict, List


def score_site_across_eras(site: Dict[str, Any]) -> Dict[str, Any]:
    """Scores a candidate city site on 5 eras + city-state + momentum criteria (0-100)."""
    f = site.get("features", {})

    # 1. Ancient: fertile soil + fresh water + large flat area + religious importance
    ancient = (
        f.get("fertile_soil", 0) * 3.0
        + f.get("fresh_water", 0) * 3.0
        + f.get("flat_arable_space", 0) * 2.5
        + f.get("religious_significance", 0) * 1.5
    )

    # 2. Pre-Industrial: water/trade access, fall line, defensibility, rare resource, central position
    fall_line_bonus = 12.0 if f.get("is_fall_line", False) else 0.0
    pre_industrial = min(
        100.0,
        f.get("water_trade_access", 0) * 3.0
        + f.get("trade_junction", 0) * 2.2
        + f.get("defensibility", 0) * 1.5
        + f.get("luxury_or_ore_resources", 0) * 1.5
        + f.get("imperial_centrality", 0) * 1.0
        + fall_line_bonus,
    )

    # 3. Industrial: energy/coal/ore reserves, turbine hydropower, railway/transport node
    industrial = (
        f.get("industrial_fuel_or_ore", 0) * 3.5
        + f.get("hydropower_or_energy_source", 0) * 2.5
        + f.get("rail_or_transit_hub", 0) * 2.5
        + f.get("existing_momentum", 0) * 1.5
    )

    # 4. Post-Industrial: law/finance infrastructure, technology, suburban space, bureaucratic capacity
    post_industrial = (
        f.get("institutional_trust_finance", 0) * 3.5
        + f.get("tech_infrastructure", 0) * 3.0
        + f.get("existing_momentum", 0) * 2.0
        + f.get("suburban_expansion_space", 0) * 1.5
    )

    # 5. Future: critical rare resource + basic survival (water/aquifer) + virtual/network connection
    future = (
        f.get("strategic_rare_resource", 0) * 3.5
        + f.get("fresh_water", 0) * 2.5  # Arrakeen rule: never forget the basic need
        + f.get("tech_infrastructure", 0) * 2.5
        + f.get("existing_momentum", 0) * 1.5
    )

    # City-state viability (3 conditions: defense + trade + isolation from empires)
    city_state_score = (
        f.get("defensibility", 0) * 3.5
        + f.get("water_trade_access", 0) * 3.5
        + f.get("isolation_from_empires", 0) * 3.0
    )

    era_scores = {
        "ancient": round(min(100.0, ancient), 1),
        "pre_industrial": round(min(100.0, pre_industrial), 1),
        "industrial": round(min(100.0, industrial), 1),
        "post_industrial": round(min(100.0, post_industrial), 1),
        "future": round(min(100.0, future), 1),
    }

    peak_era = max(era_scores.items(), key=lambda kv: kv[1])
    momentum = f.get("existing_momentum", 0)
    ghost_risk = "HIGH" if (industrial >= 65 and post_industrial < 40 and momentum < 5) else "LOW"

    roles = []
    if f.get("is_fall_line", False):
        roles.append("Fall Line Transfer & Turbine City")
    if city_state_score >= 70:
        roles.append("Independent City-State Candidate")
    if ancient >= 75 and post_industrial < 50:
        roles.append("Historic Ruin / Declining Old Capital Candidate")
    if momentum >= 7:
        roles.append("High-Momentum Adaptable Metropolis")
    if ghost_risk == "HIGH":
        roles.append("Ghost Town Risk When the Resource Runs Out")

    return {
        "site_name": site.get("name", "Unnamed Site"),
        "era_scores": era_scores,
        "peak_era": peak_era[0],
        "peak_score": peak_era[1],
        "city_state_viability": round(min(100.0, city_state_score), 1),
        "ghost_town_risk": ghost_risk,
        "recommended_roles": roles or ["Regional Town / Support Settlement"],
    }


def evaluate_world_sites(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    sites = data.get("candidate_cities", [])
    return [score_site_across_eras(s) for s in sites]


def main() -> None:
    parser = argparse.ArgumentParser(description="5-era city placement and momentum scorer.")
    parser.add_argument("--input", required=True, help="Path to a JSON file with candidate cities")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    results = evaluate_world_sites(data)
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        print("=== MULTI-ERA CITY PLACEMENT REPORT ===")
        for r in results:
            print(f"\n[{r['site_name']}] -> Peak Era: {r['peak_era']} ({r['peak_score']}/100)")
            sc = r["era_scores"]
            print(
                f"  Ancient: {sc['ancient']} | Pre-Industrial: {sc['pre_industrial']} | "
                f"Industrial: {sc['industrial']} | Post-Industrial: {sc['post_industrial']} | Future: {sc['future']}"
            )
            print(f"  City-State Viability: {r['city_state_viability']}/100 | Ghost Town Risk: {r['ghost_town_risk']}")
            print(f"  Roles: {', '.join(r['recommended_roles'])}")


if __name__ == "__main__":
    main()
