#!/usr/bin/env python3
"""
Fantasy Economy, Supply-Demand Pricing & Multi-Currency Trade Simulator.

Implements:
- Supply & Demand market valuation (Utility + Scarcity + Demand)
- Multi-currency conversion across Commodity, Representative, and Fiat currencies
  (includes default Locus benchmark currencies from Worldbuilding Corner:
   Copper, Silver, Gold, Banu, Sari, Topfar-Dark, Topfar-Light, Crass, Aurum)
- 7-Layer Onion Model (Core 3 Layers) summary generator.
"""

from __future__ import annotations
import argparse
import json

# Base unit = 1 Silver Coin (benchmark from transcript)
DEFAULT_CURRENCIES = {
    "copper": {"silver_value": 0.1, "type": "commodity", "unit": "1 coin"},
    "silver": {"silver_value": 1.0, "type": "commodity", "unit": "1 coin"},
    "gold": {"silver_value": 10.0, "type": "commodity", "unit": "1 coin"},
    "topfar_dark": {"silver_value": 4.0, "type": "commodity", "unit": "1 pelt"},
    "topfar_light": {"silver_value": 6.0, "type": "commodity", "unit": "1 pelt"},
    "banu": {"silver_value": 8.0, "type": "commodity", "unit": "1 sq meter fabric"},
    "crass_100g": {"silver_value": 14.0, "type": "commodity", "unit": "100g spice"},
    "aurum_100g": {"silver_value": 35.0, "type": "commodity", "unit": "100g psychedelic spice"},
    "sari": {"silver_value": 40.0, "type": "commodity", "unit": "1 sq meter glowing fabric"},
    "clay_tablet_gold": {"silver_value": 10.0, "type": "representative", "unit": "1 tablet = 1 gold"},
}


def compute_market_price(base_price: float, supply: int, demand: int, utility: int = 5) -> dict:
    """
    supply: 1 (extremely scarce) to 10 (abundant)
    demand: 1 (very low) to 10 (intense)
    utility: 1 (luxury/ornamental) to 10 (essential survival/strategic)
    """
    supply = max(1, min(10, supply))
    demand = max(1, min(10, demand))
    utility = max(1, min(10, utility))

    scarcity = 11 - supply
    multiplier = round((demand / supply) * (0.7 + 0.06 * utility), 3)
    market_price = round(base_price * multiplier, 2)
    value_score = round((utility + scarcity + demand) / 3.0, 2)

    if multiplier >= 2.0:
        state = "High Scarcity / Speculative Spike (Smuggling or invasion risk)"
    elif multiplier >= 1.2:
        state = "Seller's Market (High profit margin)"
    elif multiplier >= 0.8:
        state = "Balanced Market"
    else:
        state = "Oversupply (Falling prices / export incentive)"

    return {
        "base_price_silver": base_price,
        "supply_1_10": supply,
        "scarcity_1_10": scarcity,
        "demand_1_10": demand,
        "utility_1_10": utility,
        "value_index_1_10": value_score,
        "price_multiplier": multiplier,
        "final_price_silver": market_price,
        "market_state": state,
    }


def convert_currency(amount: float, from_curr: str, to_curr: str, rates: dict | None = None) -> dict:
    table = rates or DEFAULT_CURRENCIES
    if from_curr not in table or to_curr not in table:
        raise ValueError(f"Bilinmeyen para birimi. Gecerliler: {', '.join(table.keys())}")
    silver_equiv = amount * table[from_curr]["silver_value"]
    converted = silver_equiv / table[to_curr]["silver_value"]
    return {
        "input": f"{amount} {from_curr}",
        "silver_equivalent": round(silver_equiv, 4),
        "output": f"{round(converted, 4)} {to_curr}",
        "from_type": table[from_curr]["type"],
        "to_type": table[to_curr]["type"],
    }


def build_onion_profile(civ: str, wealth: str, steering: str, disposal: str, objective: str) -> dict:
    return {
        "civilization": civ,
        "layer_1_core_wealth": {
            "primary_wealth": wealth,
            "principle": "Money is not wealth; it is only a counter. Real wealth comes from utility + scarcity + demand.",
        },
        "layer_2_steering_and_disposal": {
            "steering_model": steering,
            "disposal_rights": disposal,
        },
        "layer_3_economic_objective": {
            "primary_objective": objective,
            "dynamic_note": "War, famine, religious revival, or magical drought changes this objective and disposal rights over time.",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Fantasy Economy and Trade Simulator")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_price = sub.add_parser("price", help="Compute a supply-demand price")
    p_price.add_argument("--base", type=float, required=True)
    p_price.add_argument("--supply", type=int, required=True)
    p_price.add_argument("--demand", type=int, required=True)
    p_price.add_argument("--utility", type=int, default=5)

    p_conv = sub.add_parser("convert", help="Convert currency/commodity units")
    p_conv.add_argument("--amount", type=float, required=True)
    p_conv.add_argument("--from-curr", required=True, choices=list(DEFAULT_CURRENCIES.keys()))
    p_conv.add_argument("--to-curr", required=True, choices=list(DEFAULT_CURRENCIES.keys()))

    p_onion = sub.add_parser("onion", help="Build a 7-Layer Onion Model profile (core 3 layers)")
    p_onion.add_argument("--civ", required=True)
    p_onion.add_argument("--wealth", required=True)
    p_onion.add_argument("--steering", default="hybrid")
    p_onion.add_argument("--disposal", default="feudal_hierarchical")
    p_onion.add_argument("--objective", required=True)

    args = parser.parse_args()
    if args.cmd == "price":
        out = compute_market_price(args.base, args.supply, args.demand, args.utility)
    elif args.cmd == "convert":
        out = convert_currency(args.amount, args.from_curr, args.to_curr)
    else:
        out = build_onion_profile(args.civ, args.wealth, args.steering, args.disposal, args.objective)
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
