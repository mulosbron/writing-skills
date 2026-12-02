#!/usr/bin/env python3
"""
World and Culture Coherence Validator.
Checks a JSON world file against the core worldbuilding principles of the 12 source lessons:
- WOAC causality links (decoration check)
- Environmental pressure -> 6 culture layers completeness
- Non-monolith rule (internal disagreements and subcultures)
- Farming/livelihood realism
- Official authority vs real power split
- Weber class consistency and mobility costs
- Presence of problem + friction + new problem in the invention loop
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Any, List


def validate_world_data(world: Dict[str, Any]) -> Dict[str, Any]:
    errors: List[str] = []
    warnings: List[str] = []
    passed: List[str] = []

    if not world.get("world_name"):
        errors.append("Missing field: 'world_name' must be defined.")

    if not world.get("medium_goal"):
        warnings.append("'medium_goal' (thought_experiment | linear_narrative | interactive_game) is not specified.")
    else:
        passed.append(f"Medium goal defined: {world['medium_goal']}")

    # 1. Culture checks
    cultures = world.get("cultures", [])
    if not cultures:
        errors.append("At least 1 culture ('cultures') must be defined.")

    for idx, c in enumerate(cultures, 1):
        cname = c.get("name", f"Culture #{idx}")
        # WOAC check
        woac = c.get("woac_chains", [])
        if not woac:
            errors.append(f"[{cname}] WOAC causality chain ('woac_chains') is missing; cultural elements may stay random/decorative.")
        else:
            for w_idx, w in enumerate(woac, 1):
                missing_w = [k for k in ("want", "obstacle", "action", "consequence") if not w.get(k)]
                if missing_w:
                    errors.append(f"[{cname}] WOAC #{w_idx} missing fields: {', '.join(missing_w)}")
                else:
                    passed.append(f"[{cname}] WOAC #{w_idx} full chain verified.")

        # 6 culture layers check
        layers = c.get("six_layers", {})
        expected_layers = [
            "survival_material",
            "social_organization",
            "value_systems",
            "worldview_temporal",
            "symbolic_expression",
            "daily_reflexes",
        ]
        missing_layers = [l for l in expected_layers if not layers.get(l)]
        if missing_layers:
            warnings.append(f"[{cname}] Missing culture layers: {', '.join(missing_layers)}")
        else:
            passed.append(f"[{cname}] All 6 culture layers present.")

        # Non-monolith check
        disagreements = c.get("internal_disagreements", [])
        if not disagreements:
            errors.append(f"[{cname}] Monolith warning: 'internal_disagreements' is empty; living cultures need internal disagreement/subcultures.")
        else:
            passed.append(f"[{cname}] Internal disagreements defined ({len(disagreements)}).")

        # Livelihood and farming realism
        livelihood = c.get("everyday_livelihood", {})
        if not livelihood.get("food_producers") or not livelihood.get("common_jobs"):
            warnings.append(f"[{cname}] Everyday livelihood ('everyday_livelihood.food_producers' and 'common_jobs') is missing; how people eat/earn is unclear.")
        else:
            passed.append(f"[{cname}] Everyday livelihood and food production defined.")

        # What the culture gets wrong (paradigm depth)
        if not c.get("what_culture_is_wrong_about"):
            warnings.append(f"[{cname}] 'what_culture_is_wrong_about' is empty; what a culture gets wrong adds depth.")

    # 2. Class and mobility checks
    classes = world.get("social_classes", [])
    for sc in classes:
        sc_name = sc.get("name", "Unnamed Class")
        w, p, s = sc.get("wealth", 0), sc.get("power", 0), sc.get("status", 0)
        if w >= 8 and p <= 2 and s <= 2:
            warnings.append(
                f"[Class: {sc_name}] Weber warning: very high wealth ({w}) with near-zero power ({p}) and status ({s}) is unsustainable; justify it."
            )
        if not sc.get("mobility_paths_up") or not sc.get("mobility_cost"):
            warnings.append(f"[Class: {sc_name}] Path up or irreversible cost ('mobility_cost') is not specified.")
        else:
            passed.append(f"[Class: {sc_name}] Mobility and cost defined.")

    # 3. Politics and institutions checks
    politics = world.get("politics_and_institutions", {})
    if politics:
        if not politics.get("official_authority") or not politics.get("real_power_holder"):
            errors.append("[Politics] The 'official_authority' and 'real_power_holder' split must be defined.")
        else:
            passed.append("[Politics] Official authority vs real power split defined.")
        if not politics.get("institutional_failure_scenario"):
            warnings.append("[Politics] 'institutional_failure_scenario' is missing; define the people's reaction when an institution collapses.")
        if not politics.get("pre_existing_tensions"):
            warnings.append("[Politics] 'pre_existing_tensions' is empty; add political tension simmering before the story starts.")
    else:
        warnings.append("The 'politics_and_institutions' section is not defined.")

    # 4. Invention loop checks
    inventions = world.get("inventions", [])
    for inv in inventions:
        iname = inv.get("name", "Unnamed Invention")
        required_inv = ["problem", "clumsy_first_version", "emerging_institution", "friction_displaced_group", "new_problem_created"]
        missing_inv = [k for k in required_inv if not inv.get(k)]
        if missing_inv:
            errors.append(f"[Invention: {iname}] Decoration warning! Missing loop steps: {', '.join(missing_inv)}")
        else:
            passed.append(f"[Invention: {iname}] Core fields of the 7-step invention loop complete.")

    score = max(0, 100 - len(errors) * 15 - len(warnings) * 5)
    return {
        "world_name": world.get("world_name", "Unknown World"),
        "valid": len(errors) == 0,
        "coherence_score": score,
        "summary": {
            "passed": len(passed),
            "warnings": len(warnings),
            "errors": len(errors),
        },
        "errors": errors,
        "warnings": warnings,
        "passed_checks": passed,
    }


def main(argv: List[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="World and Culture JSON Coherence Validator")
    p.add_argument("json_file", help="Path of the world JSON file to check")
    p.add_argument("--format", choices=["json", "markdown"], default="markdown")
    args = p.parse_args(argv)

    path = Path(args.json_file)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 2

    with path.open("r", encoding="utf-8") as f:
        world = json.load(f)

    report = validate_world_data(world)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        status = "PASSED" if report["valid"] else "HAS ERRORS"
        print(f"# World Coherence Report: {report['world_name']} ({status} | Score: {report['coherence_score']}/100)\n")
        print(f"- Passed Checks: {report['summary']['passed']}")
        print(f"- Warnings: {report['summary']['warnings']}")
        print(f"- Critical Errors: {report['summary']['errors']}\n")
        if report["errors"]:
            print("## Critical Errors")
            for e in report["errors"]:
                print(f"- [ERROR] {e}")
            print()
        if report["warnings"]:
            print("## Improvement Warnings")
            for w in report["warnings"]:
                print(f"- [WARNING] {w}")
            print()
        print("## Verified Checks")
        for ok in report["passed_checks"]:
            print(f"- [OK] {ok}")
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
