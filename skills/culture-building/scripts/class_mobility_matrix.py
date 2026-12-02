#!/usr/bin/env python3
"""
Weber Stratification (Wealth / Power / Status) & Dynamic Mobility (5 Up / 5 Down) Engine.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


PATHS_UP = {
    "skill": {
        "name": "Skill and Function",
        "mechanism": "Technical, political, or military mastery the powerful cannot do without.",
        "requirement": "Gives access but not respect; a patron or a door of opportunity is needed to be noticed.",
        "irreversible_cost": "Alienation from the old class with every step up, and constant pressure to stay useful.",
    },
    "wealth": {
        "name": "Wealth",
        "mechanism": "Buying title/influence through trade, finance, or a debt network.",
        "requirement": "Overcoming the contempt of old nobles or using it as a weapon.",
        "irreversible_cost": "The title is won, but real acceptance and affection are lost ('new money' stigma).",
    },
    "marriage": {
        "name": "Strategic Marriage",
        "mechanism": "An exchange of status, lineage, and wealth between two families.",
        "requirement": "Family approval and a balance of status/wealth to offer the other side.",
        "irreversible_cost": "Love, personal freedom, or the old identity is left behind entirely.",
    },
    "service": {
        "name": "Service and Loyalty",
        "mechanism": "Rising through blood/loyalty in war, crisis, or dangerous missions.",
        "requirement": "High physical risk and devotion to a powerful lord.",
        "irreversible_cost": "Conditional; one mistake erases every gain and forces a constant search for a new deal.",
    },
    "knowledge": {
        "name": "Knowledge and Secrets",
        "mechanism": "Building indispensable intelligence, secret learning, or a knowledge monopoly.",
        "requirement": "The ONLY path that needs no permission from above; secrecy and an information network.",
        "irreversible_cost": "Always being a target, loss of any sense of trust, and elite suppression of knowledge.",
    },
}

FALLS_DOWN = {
    "disgrace": {
        "name": "Disgrace / Loss of Honor",
        "mechanism": "Oath-breaking, cowardice, or betrayal.",
        "impact": "Even if title and wealth remain, social status and legitimacy collapse.",
    },
    "bankruptcy": {
        "name": "Bankruptcy (and Broken Perception)",
        "mechanism": "Loss of wealth or of the social perception of being rich.",
        "impact": "The moment perception collapses, credit, access, and political influence are cut off.",
    },
    "exile": {
        "name": "Exile or Prison",
        "mechanism": "Physical removal from the center of power.",
        "impact": "Even if prestige lasts, actual power cannot be exercised.",
    },
    "patron_loss": {
        "name": "Loss of Patron",
        "mechanism": "The protector dies, falls, or withdraws support.",
        "impact": "Borrowed power evaporates instantly; old enemies attack.",
    },
    "scandal": {
        "name": "Scandal / Exposure",
        "mechanism": "A hidden secret (lineage, illegality, betrayal) comes to light.",
        "impact": "Triggers the structural weakness of the class system; a whole lineage's legitimacy can be shaken.",
    },
}


def analyze_weber(class_name: str, wealth: int, power: int, status: int, is_caste: bool) -> Dict[str, Any]:
    scores = {"wealth": wealth, "power": power, "status": status}
    spread = max(scores.values()) - min(scores.values())
    tensions: List[str] = []

    if wealth >= 7 and status <= 4:
        tensions.append("New Money Tension: High wealth but low cultural acceptance from old elites.")
    if status >= 7 and power <= 4:
        tensions.append("Symbolic Elite Tension: High prestige but eroded actual political power.")
    if status >= 7 and wealth <= 4:
        tensions.append("Honorable Poverty / Meritocracy Tension: High prestige but a fragile material base.")
    if wealth >= 7 and power <= 3 and status <= 3:
        tensions.append("Realism Warning: Holding all the wealth with no power or status is unstable; this class will try to buy power.")
    if power >= 7 and status <= 4:
        tensions.append("Legitimacy Deficit: High coercive power but low social respect (risk of coup/revolt).")
    if not tensions:
        tensions.append("Balanced Stratum: Wealth, power, and status are aligned; change needs an outside economic/political shock.")

    return {
        "class_name": class_name,
        "system_type": "Caste / Dominated by Unchangeable Traits" if is_caste else "Class / Partly Mobile",
        "weber_scores_1_to_10": scores,
        "sync_gap": spread,
        "structural_tensions": tensions,
        "micro_culture_prompts": [
            "What is this class's Veblen good (a luxury that gives status as its price rises) or legally monopolized (sumptuary law) symbol?",
            "Where does this class's own moral priority diverge from the other classes?",
            "Which words and phrases mark this class's way of speaking / sociolect?",
        ],
    }


def generate_mobility_arc(
    character_role: str, path_up: str, fall_down: str
) -> Dict[str, Any]:
    up = PATHS_UP[path_up]
    down = FALLS_DOWN[fall_down]
    return {
        "character_role": character_role,
        "ascent_path": up,
        "descent_risk": down,
        "dramatic_hook": (
            f"The character '{character_role}' rises by '{up['name']}' and pays this cost: '{up['irreversible_cost']}' "
            f"Their greatest structural vulnerability is the threat of '{down['name']}' ({down['mechanism']})."
        ),
    }


def to_markdown(data: Dict[str, Any]) -> str:
    if "weber_scores_1_to_10" in data:
        sc = data["weber_scores_1_to_10"]
        lines = [
            f"# Weber Class Analysis: {data['class_name']}",
            f"- **System Type:** {data['system_type']}",
            f"- **Scores (1-10):** Wealth={sc['wealth']}, Power={sc['power']}, Status={sc['status']} (Sync Gap: {data['sync_gap']})",
            "",
            "## Structural Tensions",
        ]
        for t in data["structural_tensions"]:
            lines.append(f"- {t}")
        lines.append("")
        lines.append("## Class Micro-Culture Questions")
        for q in data["micro_culture_prompts"]:
            lines.append(f"- {q}")
        return "\n".join(lines) + "\n"
    else:
        up = data["ascent_path"]
        dn = data["descent_risk"]
        lines = [
            f"# Social Mobility Arc: {data['character_role']}",
            "",
            f"## Path Up: {up['name']}",
            f"- **Mechanism:** {up['mechanism']}",
            f"- **Constraint:** {up['requirement']}",
            f"- **Irreversible Cost:** {up['irreversible_cost']}",
            "",
            f"## Fall Risk: {dn['name']}",
            f"- **Trigger:** {dn['mechanism']}",
            f"- **Structural Result:** {dn['impact']}",
            "",
            f"**Dramatic Hook:** {data['dramatic_hook']}",
        ]
        return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Weber Stratification and Social Mobility Tool")
    sub = p.add_subparsers(dest="cmd", required=True)

    pw = sub.add_parser("weber", help="Analyze a social class's Wealth/Power/Status balance")
    pw.add_argument("--name", required=True, help="Class or caste name")
    pw.add_argument("--wealth", type=int, required=True, choices=range(1, 11))
    pw.add_argument("--power", type=int, required=True, choices=range(1, 11))
    pw.add_argument("--status", type=int, required=True, choices=range(1, 11))
    pw.add_argument("--caste", action="store_true", help="Contains an unchangeable caste trait")
    pw.add_argument("--format", choices=["json", "markdown"], default="markdown")

    pm = sub.add_parser("mobility", help="Produce an arc of path up, fall risk, and dramatic cost")
    pm.add_argument("--role", required=True, help="Character or archetype role")
    pm.add_argument("--up", required=True, choices=list(PATHS_UP.keys()))
    pm.add_argument("--down", required=True, choices=list(FALLS_DOWN.keys()))
    pm.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "weber":
        data = analyze_weber(args.name, args.wealth, args.power, args.status, args.caste)
    else:
        data = generate_mobility_arc(args.role, args.up, args.down)

    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
