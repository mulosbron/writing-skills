#!/usr/bin/env python3
"""Interspecies Politics, Resource Competition & Interbreeding Analyzer.

Evaluates resource overlap (conflict vs. symbiosis), biological communication
misattribution risk, historical urban cosmopolitanism plausibility, and
5-generation interbreeding outcomes for a pair of species.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def analyze_interspecies(data: dict[str, Any]) -> dict[str, Any]:
    sp_a = data["species_a"]
    sp_b = data["species_b"]
    interbreeding = str(data.get("interbreeding_model", "incompatible")).lower()
    era = str(data.get("setting_era", "medieval")).lower()
    medium = str(data.get("medium", "novel")).lower()

    needs_a = set(map(str.lower, sp_a.get("core_resources", [])))
    needs_b = set(map(str.lower, sp_b.get("core_resources", [])))
    overlap = sorted(needs_a & needs_b)
    unique_a = sorted(needs_a - needs_b)
    unique_b = sorted(needs_b - needs_a)

    if len(overlap) >= 2:
        eco_relation = "HIGH CONFLICT / ZERO-SUM RISK: Direct competition for multiple scarce resources; risks territorial war or extinction."
    elif len(overlap) == 1:
        eco_relation = f"CONTESTED BORDER ({overlap[0]}): Friction around shared resource, but trade in unique resources can stabilize peace."
    else:
        eco_relation = "SYMBIOSIS / COEXISTENCE VIABLE: Divergent basic needs allow peaceful cohabitation and high-value trade."

    comm_a = set(map(str.lower, sp_a.get("communication_channels", [])))
    comm_b = set(map(str.lower, sp_b.get("communication_channels", [])))
    shared_comm = sorted(comm_a & comm_b)
    if not shared_comm:
        comm_risk = (
            "CRITICAL MISATTRIBUTION RISK: Zero shared sensory communication channels. "
            "Neutral habits will be misread as hostility -> requires a pidgin system and broker/translator class."
        )
    else:
        comm_risk = f"MODERATE/LOW FRICTION: Shared channel(s) ({', '.join(shared_comm)}) reduce first-contact hostility."

    # 5-generation hybrid model projection
    pop_a = max(1, int(sp_a.get("population", 100000)))
    pop_b = max(1, int(sp_b.get("population", 100000)))
    ratio = round(max(pop_a, pop_b) / min(pop_a, pop_b), 2)
    minority = sp_a["name"] if pop_a < pop_b else sp_b["name"]

    if interbreeding == "incompatible":
        hybrid_outcome = "Permanent biological separation. No dynastic intermarriage treaties possible."
    elif interbreeding == "metaphysical_choice":
        hybrid_outcome = "Offspring must choose one parent lineage. Prevents blending; generates generational resentment."
    elif interbreeding == "asymmetric_trait":
        hybrid_outcome = (
            "Visually blended hybrids inherit the shorter/harsher defining trait (e.g., shorter lifespan). "
            "Unions remain emotionally costly and statistically rare."
        )
    else:  # full_blending
        if ratio >= 5.0:
            hybrid_outcome = (
                f"50/50 Blending with {ratio}:1 population imbalance -> high risk of {minority} "
                "genetic assimilation within 5-10 generations unless geographic/social barriers exist."
            )
        else:
            hybrid_outcome = (
                "50/50 Blending with balanced populations -> long-term 'cosmic blender' homogenization "
                "into a single hybrid lineage in joint settlements."
            )

    cosmopolitan_note = (
        "Pre-modern historical benchmark (Rome/Baghdad/Paris): Expect ~90%+ cultural homogeneity in free urban "
        "populations and ~99% in villages unless explained by slavery, conquest, university/trade quarters, or joint settlements."
        if era in ("ancient", "medieval", "pre-modern")
        else "Modern/Sci-Fi mobility allows higher urban mixing if transit and shared life-support permit."
    )

    balance_note = (
        "Participatory Game Medium: Enforce individual mechanical parity between both species."
        if medium in ("game", "ttrpg", "rpg")
        else f"Observational Narrative Medium: Individual power asymmetry is acceptable if balanced by macro factors (current pop ratio {ratio}:1)."
    )

    return {
        "pair": f"{sp_a['name']} <-> {sp_b['name']}",
        "resource_overlap": overlap,
        "trade_complementarity": {"from_a": unique_a, "from_b": unique_b},
        "ecological_dynamic": eco_relation,
        "communication_dynamic": comm_risk,
        "interbreeding_model": interbreeding,
        "five_generation_projection": hybrid_outcome,
        "cosmopolitanism_benchmark": cosmopolitan_note,
        "medium_balance_guidance": balance_note,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze interspecies politics, resources, and hybrids.")
    parser.add_argument("--input", required=True, help="Path to interspecies JSON file")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    res = analyze_interspecies(data)

    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    print(f"# Interspecies Dynamics Report: {res['pair']}\n")
    print(f"- **Shared Contested Resources:** {', '.join(res['resource_overlap']) or 'None'}")
    print(f"- **Ecological Dynamic:** {res['ecological_dynamic']}")
    print(f"- **Communication & Misattribution:** {res['communication_dynamic']}")
    print(f"- **Interbreeding Model ({res['interbreeding_model']}):** {res['five_generation_projection']}")
    print(f"- **Cosmopolitanism Benchmark:** {res['cosmopolitanism_benchmark']}")
    print(f"- **Medium Balance Rule:** {res['medium_balance_guidance']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
