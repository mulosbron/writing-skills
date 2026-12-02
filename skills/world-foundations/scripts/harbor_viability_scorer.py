#!/usr/bin/env python3
"""
Harbor & Port City Viability Scorer.

Evaluates a fantasy port against physical harbor requirements (deep, open,
safe, sheltered), strategic location (choke points, ice-free winter, tidal range),
and generates port infrastructure, defense, and cultural hooks.
"""

from __future__ import annotations
import argparse
import json
from dataclasses import dataclass, asdict


@dataclass
class HarborInput:
    name: str
    harbor_type: str              # fjord, estuary, ria, coastal_lagoon, strait, bay, river_port, artificial
    deep: int = 7                 # 0-10
    open_space: int = 7           # 0-10
    safe_from_rocks: int = 7      # 0-10
    sheltered: int = 7            # 0-10
    trade_route_access: int = 7   # 0-10
    is_choke_point: bool = False
    ice_free_winter: bool = True
    low_tidal_range: bool = True
    livable_hinterland: bool = True


def score_harbor(h: HarborInput) -> dict:
    # Core 4 physical requirements: 40 pts
    physical = h.deep + h.open_space + h.safe_from_rocks + h.sheltered
    # Trade access: 25 pts
    trade_pts = h.trade_route_access * 2.5
    # Strategic bonuses: 35 pts
    bonus = 0
    if h.is_choke_point:
        bonus += 15
    if h.ice_free_winter:
        bonus += 8
    if h.low_tidal_range:
        bonus += 6
    if h.livable_hinterland:
        bonus += 6

    total = round(min(100.0, physical + trade_pts + bonus), 1)

    if total >= 82:
        tier = "S-Tier Imperial Trade Hub (Byzantium / Malacca / New York caliber)"
    elif total >= 65:
        tier = "A-Tier Strong Regional Port City (Venice / Alexandria / Zanzibar)"
    elif total >= 45:
        tier = "B-Tier Developing Port or Port Needing Engineering"
    else:
        tier = "C-Tier Weak / Local Fishing Cove Only"

    remedies = []
    if h.deep < 6:
        remedies.append("Seabed dredging is required.")
    if h.safe_from_rocks < 6:
        remedies.append("Reefs and underwater rocks must be cleared / buoys placed.")
    if h.sheltered < 6:
        remedies.append("A breakwater must be built.")
    if not h.low_tidal_range:
        remedies.append("High tidal range: ship arrivals and departures need a tight schedule.")
    if not h.ice_free_winter:
        remedies.append("Winter freezing risk: competition for a warm-water port arises for year-round trade.")

    culture_traits = [
        "High risk-reward balance: maritime insurance, trade guilds, and contract institutions develop.",
        "Cosmopolitan population and commercial tolerance (doing business across cultures is profitable).",
        "High epidemic risk makes quarantine and customs checks critical.",
        "Tendency toward political autonomy from the surrounding farmland or an independent city-state.",
    ]
    if h.is_choke_point:
        culture_traits.append("Strait control brings a constant threat of siege/blockade: harbor chain, entry towers, and a strong navy are essential.")

    return {
        "port_name": h.name,
        "harbor_type": h.harbor_type,
        "score_100": total,
        "tier": tier,
        "engineering_notes": remedies or ["Natural conditions are directly suitable for building a large port."],
        "expected_infrastructure": ["Quay/pier", "Ox-powered cranes", "Weighing scales", "Customs office", "Warehouses", "Lighthouse", "Pilot rowboats"],
        "cultural_and_political_hooks": culture_traits,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Port and Maritime Trade Hub Scorer")
    parser.add_argument("--name", required=True)
    parser.add_argument("--type", dest="harbor_type", default="bay",
                        choices=["fjord", "estuary", "ria", "coastal_lagoon", "strait", "bay", "river_port", "artificial"])
    parser.add_argument("--deep", type=int, default=7)
    parser.add_argument("--open", dest="open_space", type=int, default=7)
    parser.add_argument("--safe", dest="safe_from_rocks", type=int, default=7)
    parser.add_argument("--sheltered", type=int, default=7)
    parser.add_argument("--trade", dest="trade_route_access", type=int, default=7)
    parser.add_argument("--choke-point", action="store_true")
    parser.add_argument("--freezes", action="store_true", help="Set if the port freezes in winter")
    parser.add_argument("--high-tides", action="store_true", help="Set if the tidal range is very high")
    parser.add_argument("--poor-hinterland", action="store_true")
    args = parser.parse_args()

    h = HarborInput(
        name=args.name,
        harbor_type=args.harbor_type,
        deep=args.deep,
        open_space=args.open_space,
        safe_from_rocks=args.safe_from_rocks,
        sheltered=args.sheltered,
        trade_route_access=args.trade_route_access,
        is_choke_point=args.choke_point,
        ice_free_winter=not args.freezes,
        low_tidal_range=not args.high_tides,
        livable_hinterland=not args.poor_hinterland,
    )
    print(json.dumps({"input": asdict(h), "assessment": score_harbor(h)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
