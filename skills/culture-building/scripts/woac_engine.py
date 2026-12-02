#!/usr/bin/env python3
"""
WOAC (Want-Obstacle-Action-Consequence) Causality Engine.
Reverse-engineers a random cultural element back to environment/root want
and produces new cultural layers with forward loops.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


def run_forward_woac(
    culture_name: str,
    want: str,
    obstacle: str,
    action: str,
    consequence: str,
    secondary_problem: str = "",
    secondary_action: str = "",
    secondary_consequence: str = "",
) -> Dict[str, Any]:
    cycles: List[Dict[str, Any]] = [
        {
            "cycle": 1,
            "direction": "forward",
            "want": want,
            "obstacle": obstacle,
            "action": action,
            "consequence": consequence,
        }
    ]
    if secondary_problem or secondary_action or secondary_consequence:
        cycles.append(
            {
                "cycle": 2,
                "direction": "forward_deepening",
                "want": f"Protect the gain of the first loop: {consequence}",
                "obstacle": secondary_problem or "A new resource or social cost created by the first solution",
                "action": secondary_action or "Restrict access or set a new rule/ritual",
                "consequence": secondary_consequence or "A new status symbol, hierarchy, or institution is born",
            }
        )
    else:
        cycles.append(
            {
                "cycle": 2,
                "direction": "forward_prompt",
                "question": f"Now that '{consequence}' exists, what new scarcity, cost, or tension does it create?",
                "next_step": "Run this new obstacle as Solution -> New Consequence to derive hierarchy, taboo, or ritual.",
            }
        )

    return {
        "culture": culture_name,
        "mode": "forward",
        "cycles": cycles,
        "connection_check": (
            f"'{action}' is no longer a random aesthetic but the necessary answer to the obstacle '{obstacle}' for the sake of '{want}'."
        ),
    }


def run_reverse_woac(
    culture_name: str,
    arbitrary_trait: str,
    logical_action: str,
    forcing_obstacle: str,
    root_want: str,
    new_problem: str = "",
    resulting_layer: str = "",
) -> Dict[str, Any]:
    result: Dict[str, Any] = {
        "culture": culture_name,
        "mode": "reverse_engineer",
        "starting_arbitrary_trait": arbitrary_trait,
        "reverse_chain": {
            "1_trait_observed": arbitrary_trait,
            "2_action_that_explains_it": logical_action,
            "3_obstacle_forcing_action": forcing_obstacle,
            "4_root_human_want": root_want,
        },
        "forward_deepening": {
            "new_problem_created": new_problem
            or f"What is the material, time, or social cost of keeping up the practice '{arbitrary_trait}'?",
            "emerging_cultural_layer": resulting_layer
            or "Limited access -> status symbol -> hierarchy or honor code",
        },
        "cohesion_rule": (
            "When you tie this chain to the culture's other elements (hierarchy, honor, ritual, economy), everything rests on a single root."
        ),
    }
    return result


def to_markdown(data: Dict[str, Any]) -> str:
    lines = [f"# WOAC Causality Report: {data['culture']}", ""]
    if data["mode"] == "forward":
        for c in data["cycles"]:
            lines.append(f"## Loop {c['cycle']} ({c['direction']})")
            if "want" in c:
                lines.append(f"- **Want:** {c['want']}")
                lines.append(f"- **Obstacle:** {c['obstacle']}")
                lines.append(f"- **Action:** {c['action']}")
                lines.append(f"- **Consequence:** {c['consequence']}")
            else:
                lines.append(f"- **Deepening Question:** {c['question']}")
                lines.append(f"- **Next Step:** {c['next_step']}")
            lines.append("")
        lines.append(f"**Connection Test:** {data['connection_check']}")
    else:
        rc = data["reverse_chain"]
        fd = data["forward_deepening"]
        lines.append(f"## Reverse Engineering: `{data['starting_arbitrary_trait']}`")
        lines.append(f"1. **Observed Element:** {rc['1_trait_observed']}")
        lines.append(f"2. **Action That Necessitates It:** {rc['2_action_that_explains_it']}")
        lines.append(f"3. **Obstacle Forcing the Action:** {rc['3_obstacle_forcing_action']}")
        lines.append(f"4. **Root Want:** {rc['4_root_human_want']}")
        lines.append("")
        lines.append("## Forward Loop (New Layer)")
        lines.append(f"- **New Problem Born:** {fd['new_problem_created']}")
        lines.append(f"- **Emerging Layer:** {fd['emerging_cultural_layer']}")
        lines.append("")
        lines.append(f"**Rule:** {data['cohesion_rule']}")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="WOAC Causality Engine (Forward and Reverse Engineering)")
    sub = p.add_subparsers(dest="mode", required=True)

    pf = sub.add_parser("forward", help="Want -> Obstacle -> Action -> Consequence forward loop")
    pf.add_argument("--culture", required=True, help="Culture name")
    pf.add_argument("--want", required=True, help="Core human want")
    pf.add_argument("--obstacle", required=True, help="Environmental/social obstacle to the want")
    pf.add_argument("--action", required=True, help="Action taken to overcome the obstacle")
    pf.add_argument("--consequence", required=True, help="Cultural consequence of the action")
    pf.add_argument("--next-obstacle", default="", help="New problem born in the second loop")
    pf.add_argument("--next-action", default="", help="Second-loop action")
    pf.add_argument("--next-consequence", default="", help="Second-loop consequence (hierarchy/ritual)")
    pf.add_argument("--format", choices=["json", "markdown"], default="markdown")

    pr = sub.add_parser("reverse", help="Reverse-engineer a random element into causality")
    pr.add_argument("--culture", required=True, help="Culture name")
    pr.add_argument("--trait", required=True, help="Seemingly random cultural element (e.g. red robe)")
    pr.add_argument("--action", required=True, help="Action that makes this element a logical result")
    pr.add_argument("--obstacle", required=True, help="Obstacle that necessitated this action")
    pr.add_argument("--want", required=True, help="Root want (survival, trust, status, etc.)")
    pr.add_argument("--new-problem", default="", help="New problem created by this element")
    pr.add_argument("--new-layer", default="", help="Cultural layer born from the new problem")
    pr.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.mode == "forward":
        data = run_forward_woac(
            args.culture,
            args.want,
            args.obstacle,
            args.action,
            args.consequence,
            args.next_obstacle,
            args.next_action,
            args.next_consequence,
        )
    else:
        data = run_reverse_woac(
            args.culture,
            args.trait,
            args.action,
            args.obstacle,
            args.want,
            args.new_problem,
            args.new_layer,
        )

    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
