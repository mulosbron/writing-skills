#!/usr/bin/env python3
"""
Geographic Determinism and Human Agency (Chicken-and-Egg) Auditor.
Audits a civilization design against geographic determinism traps.
"""

from __future__ import annotations

import argparse
import json
from typing import Any, Dict, List


def audit_civilization(civ: Dict[str, Any]) -> Dict[str, Any]:
    score = 100
    findings: List[Dict[str, str]] = []

    name = civ.get("name", "Unnamed Civilization")
    geo_factors = civ.get("geography_factors", [])
    tech_enablers = civ.get("technology_enablers", [])
    institutions = civ.get("institutions", [])
    ideologies = civ.get("ideologies_or_religions", [])
    historical_contingencies = civ.get("historical_contingencies", [])
    neighbors = civ.get("external_interactions", [])

    # 1. Chicken-and-egg test: does technology/value exist to use the geographic opportunity?
    if geo_factors and not tech_enablers:
        score -= 25
        findings.append({
            "check": "Chicken-and-Egg Test",
            "severity": "HIGH",
            "message": "Geographic advantages are defined but the technology or economic value system that makes them usable is missing (El Dorado trap).",
        })

    # 2. Institutional agency test
    if not institutions:
        score -= 25
        findings.append({
            "check": "Institutional Agency",
            "severity": "HIGH",
            "message": "No political, legal, or military institutions given. As with Carthage vs Rome, geography alone does not decide the outcome.",
        })

    # 3. Ideology / culture layer
    if not ideologies:
        score -= 15
        findings.append({
            "check": "Ideology and Legitimacy",
            "severity": "MEDIUM",
            "message": "The society's motivation for expansion, cooperation, or authority is missing.",
        })

    # 4. Historical contingency / turning point
    if not historical_contingencies:
        score -= 15
        findings.append({
            "check": "Historical Contingency",
            "severity": "MEDIUM",
            "message": "No contingent turning points such as epidemics, leadership changes, migrations, or unexpected alliances.",
        })

    # 5. Interconnectivity (neighbor / nomad interaction)
    if not neighbors:
        score -= 15
        findings.append({
            "check": "Interconnectivity",
            "severity": "MEDIUM",
            "message": "No foreign trade, neighboring state, or nomadic tribe interaction defined; risk of an isolated closed box.",
        })

    # 6. Geographic determinism ratio check
    human_count = len(tech_enablers) + len(institutions) + len(ideologies) + len(historical_contingencies)
    if len(geo_factors) > 0 and human_count < len(geo_factors):
        score -= 10
        findings.append({
            "check": "Push-Pull Balance",
            "severity": "LOW",
            "message": f"Geographic factor count ({len(geo_factors)}) exceeds total human/institutional factors ({human_count}). Strengthen human agency.",
        })

    score = max(0, score)
    verdict = (
        "BALANCED (Fits the Push-Pull Dance)"
        if score >= 80
        else ("MEDIUM RISK (Drifting Toward Determinism)" if score >= 55 else "OVERLY DETERMINISTIC (Revision Needed)")
    )

    return {
        "civilization": name,
        "realism_balance_score": score,
        "verdict": verdict,
        "factor_counts": {
            "geography": len(geo_factors),
            "technology": len(tech_enablers),
            "institutions": len(institutions),
            "ideologies": len(ideologies),
            "contingencies": len(historical_contingencies),
            "external_interactions": len(neighbors),
        },
        "findings": findings or [
            {
                "check": "General Audit",
                "severity": "OK",
                "message": "Geography, technology, institutions, ideology, and contingency are in balance.",
            }
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Geographic determinism and human agency auditor.")
    parser.add_argument("--input", required=True, help="JSON file with civilizations")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    civs = data.get("civilizations", [data] if "name" in data else [])
    reports = [audit_civilization(c) for c in civs]

    if args.json:
        print(json.dumps(reports, ensure_ascii=False, indent=2))
    else:
        print("=== GEOGRAPHIC DETERMINISM AUDIT REPORT ===")
        for r in reports:
            print(f"\n[{r['civilization']}] Score: {r['realism_balance_score']}/100 -> {r['verdict']}")
            for f in r["findings"]:
                print(f"  [{f['severity']}] {f['check']}: {f['message']}")


if __name__ == "__main__":
    main()
