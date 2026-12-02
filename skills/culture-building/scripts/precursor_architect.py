#!/usr/bin/env python3
"""
Deep History, Early Civilization Migration, and Precursor Architect.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


PRECURSOR_FATES = {
    "unknown": {
        "label": "Nobody Knows (Open-Ended Mystery)",
        "worldbuilding_cost": "Low",
        "tone": "Melancholy, archaeological mystery, or cosmic horror",
        "artifacts_role": "Unreadable inscriptions, mysterious ruins, optionally 1-2 isolated survivors.",
        "narrative_hook": "The function of the ruins can be inferred only from their design and remains.",
    },
    "still_around": {
        "label": "They Are Still Here and They Are a Problem",
        "worldbuilding_cost": "Medium",
        "tone": "High tension, cosmic threat, or ancient enemy",
        "artifacts_role": "Ruins, advanced technology, and sealed main enemies come in the same package.",
        "narrative_hook": "Define a structural weakness or awakening constraint so they are not too strong to beat.",
    },
    "ascended": {
        "label": "They Ascended / Left (Ascension)",
        "worldbuilding_cost": "Low-Medium",
        "tone": "Science fiction mystery, non-interference law, the idea of linear civilization",
        "artifacts_role": "Extremely advanced technology whose basic functions modern people can only use blindly.",
        "narrative_hook": "If the current civilization follows their path, can it reach the same threshold, and at what cost?",
    },
    "slow_fade": {
        "label": "They Slowly Faded / Transformed (Realistic History)",
        "worldbuilding_cost": "Medium",
        "tone": "Historical realism, deep time, and forgotten continuity",
        "artifacts_role": "Cities abandoned through climate/environment change; descendants have lost the link to the past but are still in the world.",
        "narrative_hook": "The discovery that ruins thought sacred or foreign actually belonged to ordinary ancestors.",
    },
    "hubris_calamity": {
        "label": "Calamity and Hubris (Atlantis / Númenor Archetype)",
        "worldbuilding_cost": "High",
        "tone": "Tragic legacy, learning from history, existential threat",
        "artifacts_role": "Golden age remains + a runaway outlasting threat + the last heirs of the dynasty.",
        "narrative_hook": "Instead of reviving the old empire, a NEW order must be built that does not repeat the same moral/practical mistake.",
    },
}


def build_precursor(
    name: str,
    fate: str,
    justification_tech: str,
    outlasting_problem: str,
    migration_trigger: str,
    modern_scar: str,
) -> Dict[str, Any]:
    f = PRECURSOR_FATES[fate]
    return {
        "precursor_name": name,
        "fate_key": fate,
        "fate_profile": f,
        "worldbuilding_justification": justification_tech,
        "modern_world_scar": modern_scar,
        "outlasting_problem": outlasting_problem
        or (
            "The threat the precursors made and that destroyed them is still active; the heroes must stop it."
            if fate == "hubris_calamity"
            else "No directly active calamity; the remains are a matter of political and technological rivalry."
        ),
        "early_migration_link": migration_trigger,
        "heir_dilemma": (
            "Why is bringing back the old glory dangerous? Did the collapse come from bad luck or from a hubris that must not be repeated?"
            if fate == "hubris_calamity"
            else "How do modern peoples distort this past for their own political legitimacy?"
        ),
    }


def to_markdown(data: Dict[str, Any]) -> str:
    fp = data["fate_profile"]
    lines = [
        f"# Precursor and Deep History Profile: {data['precursor_name']}",
        f"- **Fate:** {fp['label']} (Worldbuilding Cost: {fp['worldbuilding_cost']})",
        f"- **Tone:** {fp['tone']}",
        f"- **Element It Justifies (Tech/Magic):** {data['worldbuilding_justification']}",
        f"- **Physical Trace / Ruin in the Modern World:** {data['modern_world_scar']}",
        f"- **Early Migration / Displacement Link:** {data['early_migration_link']}",
        "",
        "## Remains and Narrative Hook",
        f"- **Role of the Remains:** {fp['artifacts_role']}",
        f"- **Outlasting Problem:** {data['outlasting_problem']}",
        f"- **Heir / History Dilemma:** {data['heir_dilemma']}",
        f"- **Narrative Hook:** {fp['narrative_hook']}",
    ]
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Precursor and Deep History Designer")
    p.add_argument("--name", required=True, help="Name of the precursor civilization")
    p.add_argument("--fate", choices=list(PRECURSOR_FATES.keys()), default="hubris_calamity")
    p.add_argument(
        "--justifies",
        default="Ancient magic/technology infrastructure modern peoples cannot reproduce",
        help="Which advanced element in the world does this precursor explain?",
    )
    p.add_argument(
        "--outlasting-problem",
        default="",
        help="The threat/weapon/problem that ended the precursors and remains in the world",
    )
    p.add_argument(
        "--migration",
        default="Mass migration to the northwest through rival species' expansion and climate/coast change",
        help="Migration and displacement trigger of the early peoples",
    )
    p.add_argument(
        "--modern-scar",
        default="A ruined red brick city and black stone monuments",
        help="The physical trace still visible in the modern age",
    )
    p.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = build_precursor(
        args.name, args.fate, args.justifies, args.outlasting_problem, args.migration, args.modern_scar
    )
    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
