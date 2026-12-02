#!/usr/bin/env python3
"""
7-Step Invention and Institution Loop Builder.
Derives an invention and a new political institution from a problem, or puts an existing invention through the decoration test.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


BUYER_INSTITUTION_MAP = {
    "single_patron": "Patron and Workshop Model: The invention stays the monopoly of one rich lord/merchant; patronage politics strengthens.",
    "collective_community": "Board / Committee Model (Polder Model): Since everyone pays jointly, everyone has a say; an assembly and negotiation culture is born.",
    "guild_trade": "Master Guild Model: Knowledge is protected by apprenticeship; over time the guild becomes a legal monopoly and a political pressure group.",
    "state_military": "State / Army Monopoly: Financed by central taxes and bureaucracy; leaking it outside the state counts as treason.",
}


def build_invention_loop(
    invention_name: str,
    problem: str,
    local_abundant_resource: str,
    rejected_candidates: List[str],
    clumsy_first_version: str,
    supply_chain: str,
    buyer_type: str,
    knowledge_carrier: str,
    displaced_group: str,
    new_problem_created: str,
) -> Dict[str, Any]:
    institution = BUYER_INSTITUTION_MAP[buyer_type]
    return {
        "invention_name": invention_name,
        "steps": {
            "1_problem": problem,
            "2_candidates_and_rejected": {
                "winning_local_resource": local_abundant_resource,
                "rejected_alternatives_for_lore": rejected_candidates
                or ["A half-finished old infrastructure attempt", "An imported solution that never paid for itself"],
            },
            "3_clumsy_first_prototype": clumsy_first_version,
            "4_spread_and_institution": {
                "supply_chain": supply_chain,
                "buyer_model": buyer_type,
                "emerging_institution": institution,
            },
            "5_knowledge_carrier_and_route": knowledge_carrier,
            "6_friction_where_it_sticks": {
                "displaced_livelihood": displaced_group,
                "expected_reaction": (
                    f"The group '{displaced_group}' uses sabotage, religious/moral bans, tax pressure, or a supply "
                    "embargo to protect its old order. The solution is not in the machine but in a new legal/political agreement."
                ),
            },
            "7_what_changes_next_loop": {
                "new_problem": new_problem_created,
                "cultural_mindset_shift": (
                    f"Society now takes the new institution built around '{invention_name}' as normal, "
                    "and the next technological/magical leap is born directly from this new problem."
                ),
            },
        },
    }


def to_markdown(data: Dict[str, Any]) -> str:
    s = data["steps"]
    lines = [f"# 7-Step Invention Loop: {data['invention_name']}", ""]
    lines.append(f"## 1. Problem\n{s['1_problem']}\n")
    lines.append("## 2. Candidates and Local Resource")
    lines.append(f"- **Winning Local Resource:** {s['2_candidates_and_rejected']['winning_local_resource']}")
    lines.append(
        "- **Rejected Candidates (for Historical Lore):** "
        + ", ".join(s["2_candidates_and_rejected"]["rejected_alternatives_for_lore"])
    )
    lines.append("")
    lines.append(f"## 3. First Clumsy Version\n{s['3_clumsy_first_prototype']}\n")
    lines.append("## 4. Spread and the Institution Born")
    lines.append(f"- **Supply Chain:** {s['4_spread_and_institution']['supply_chain']}")
    lines.append(f"- **Institution Born:** {s['4_spread_and_institution']['emerging_institution']}\n")
    lines.append(f"## 5. Knowledge Carrier and Route\n{s['5_knowledge_carrier_and_route']}\n")
    lines.append("## 6. Friction (Where It Sticks)")
    lines.append(f"- **Displaced Group:** {s['6_friction_where_it_sticks']['displaced_livelihood']}")
    lines.append(f"- **Expected Conflict:** {s['6_friction_where_it_sticks']['expected_reaction']}\n")
    lines.append("## 7. What Changes? (Start of the New Loop)")
    lines.append(f"- **New Problem Born:** {s['7_what_changes_next_loop']['new_problem']}")
    lines.append(f"- **Mindset Shift:** {s['7_what_changes_next_loop']['cultural_mindset_shift']}\n")
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="7-Step Invention and Institution Loop Builder")
    p.add_argument("--name", required=True, help="Name of the invention or magical practice")
    p.add_argument("--problem", required=True, help="The concrete problem that was going wrong before the invention")
    p.add_argument("--resource", required=True, help="The resource that is abundant/cheap in the region")
    p.add_argument("--rejected", nargs="*", default=[], help="Rejected alternative solutions")
    p.add_argument("--prototype", required=True, help="The first clumsy, local, limited version")
    p.add_argument("--supply-chain", required=True, help="Material and expertise needed for the second version")
    p.add_argument(
        "--buyer",
        choices=list(BUYER_INSTITUTION_MAP.keys()),
        default="collective_community",
        help="The structure that finances the invention",
    )
    p.add_argument("--carrier", required=True, help="The person who carries the knowledge elsewhere, and why")
    p.add_argument("--displaced", required=True, help="The group that loses its livelihood because of this invention")
    p.add_argument("--new-problem", required=True, help="The new problem created by the invention's solution")
    p.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = build_invention_loop(
        args.name,
        args.problem,
        args.resource,
        args.rejected,
        args.prototype,
        args.supply_chain,
        args.buyer,
        args.carrier,
        args.displaced,
        args.new_problem,
    )
    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
