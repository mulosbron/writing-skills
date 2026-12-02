#!/usr/bin/env python3
"""Science-Adjacent Religion Builder: Ecology -> Funerary Strategy -> Philosophy -> Law -> Institutions."""

import argparse
import json
from pathlib import Path
from typing import Any, Dict, List


CORPSE_DATA = {
    "destroy": {
        "ritual": "Cremation (Purification by Fire)",
        "afterlife": "The soul parts from the body by fire and leaves the physical realm; return to the body is a curse.",
        "intuitive": "Death is permanent and fire cleanses corruption.",
        "reflective": "The body is a temporary shell; binding the soul to it is treason against the cosmic order.",
        "virtues": ["Purity", "Renunciation", "Vigilance"],
        "sins": ["Necromancy", "Hiding a Corpse", "Condoning Corruption"],
        "laws": [
            "Every dead body must be ritually burned before sunset.",
            "Raising the dead or working magic on a corpse is the gravest capital crime.",
        ],
        "myth": "An elder who refused to burn a loved one's body destroyed the whole village when the corpse rose on the third day.",
    },
    "recycle": {
        "ritual": "Ritual Ancestor Feast / Return to Nature",
        "afterlife": "The soul and virtues of the dead live on in the descendants who consume or feed on them.",
        "intuitive": "No life goes to waste; our ancestors live within us.",
        "reflective": "Every food and plant taken into the body shapes the soul's nature and magical might.",
        "virtues": ["Courage", "Loyalty", "Sharing"],
        "sins": ["Cowardice", "Waste", "Betrayal", "Greed"],
        "laws": [
            "Whoever steals from the community's common feast or sacred stores is excommunicated from the lineage.",
            "The memory and legacy of leaders who died heroically determine a family's right to rule.",
        ],
        "myth": "A wise leader who refused to sell the village to its enemies and fought to the death was honored by the family and became the guardian spirit of the lineage.",
    },
    "preserve": {
        "ritual": "Mummification and Building a Monumental Tomb / Mausoleum",
        "afterlife": "The soul rises to the celestial homeland; when the cosmic Path is complete, all souls will return to their preserved bodies.",
        "intuitive": "Death is a journey and the body is the home the soul will return to.",
        "reflective": "The world and all living things move along a divine Path toward final reunion.",
        "virtues": ["Moderation", "Compassion", "Patience"],
        "sins": ["Gluttony", "Wrath", "Desecration of Graves"],
        "laws": [
            "Damaging tomb chambers or mutilating bodies counts as spiritual murder.",
            "Excess consumption of resources and arbitrary cruelty are punished in religious courts.",
        ],
        "myth": "The first ancestors, driven to earth from a celestial homeland of plenty by gluttony and wrath, were promised that they would return one day by completing the Path.",
    },
}

THEISM_TRENDS = {
    "monotheistic": {
        "behavior_control": "Very High (no alternative god)",
        "tolerance": "Low (strong concept of heresy)",
        "militarization": "High (tendency to conquest and missionary work)",
        "empire_spread": "Very Fast (uniform unifying values)",
        "internal_conflict": "Scripture interpretation and sectarian wars",
    },
    "polytheistic": {
        "behavior_control": "Medium-Low (individual choice of god)",
        "tolerance": "High (diversity is natural)",
        "militarization": "Medium (temple/region focused)",
        "empire_spread": "Slow (hard to keep large empires in one ideology)",
        "internal_conflict": "Competition between temples for political influence and patronage",
    },
    "non-theistic": {
        "behavior_control": "High (self-control and inner discipline)",
        "tolerance": "Very High (peaceful coexistence with other religions)",
        "militarization": "Low (focused on nonviolence)",
        "empire_spread": "Medium-Fast, but may withdraw to isolated regions against militarized religions",
        "internal_conflict": "Splits between philosophical schools and interpretations",
    },
}

WORSHIP_DESC = {
    "theocratic": "The religious institution is the state itself; legal and spiritual authority are one (high tension of abuse of power).",
    "formal": "An organized 'fourth power' independent of the state but rich, lobbying, and with its own orders.",
    "informal": "No central church; scattered shamans, oracles, and local folk belief evolving over centuries prevail.",
}

INVOLVEMENT_DESC = {
    "direct": "Gods can appear physically in the field; clear restrictions are needed to protect the characters' struggle.",
    "indirect": "Miracles, prophecies, and clerical powers are felt, but the gods do not descend physically.",
    "subtle": "Divine voices have gone silent or cannot be proven; themes of real faith and doubt are in the foreground.",
}


def build_religion(
    name: str,
    environment: str,
    corpse: str,
    theism: str,
    worship: str,
    involvement: str,
) -> Dict[str, Any]:
    c = CORPSE_DATA[corpse]
    return {
        "name": name,
        "environment": environment,
        "corpse_strategy": corpse,
        "funerary_ritual": c["ritual"],
        "afterlife_belief": c["afterlife"],
        "theism": theism,
        "worship_structure": worship,
        "worship_detail": WORSHIP_DESC[worship],
        "involvement": involvement,
        "involvement_detail": INVOLVEMENT_DESC[involvement],
        "intuitive_philosophy": c["intuitive"],
        "reflective_philosophy": c["reflective"],
        "virtues": c["virtues"],
        "sins": c["sins"],
        "codified_laws": c["laws"],
        "sociological_trends": THEISM_TRENDS[theism],
        "founding_myth_seed": f"(In the {environment} ecosystem) {c['myth']}",
    }


def render_markdown(data: Dict[str, Any]) -> str:
    t = data["sociological_trends"]
    lines: List[str] = [
        f"# {data['name']} - Religion Sociology Dossier",
        "",
        f"- **Ecosystem / Geography:** {data['environment']}",
        f"- **Corpse Strategy:** `{data['corpse_strategy']}` ({data['funerary_ritual']})",
        f"- **Type of Theism:** `{data['theism']}`",
        f"- **Institutional Structure:** `{data['worship_structure']}` - {data['worship_detail']}",
        f"- **Divine Involvement:** `{data['involvement']}` - {data['involvement_detail']}",
        "",
        "## Philosophy and Founding Myth",
        "",
        f"- **Intuitive Core:** {data['intuitive_philosophy']}",
        f"- **Reflective Doctrine:** {data['reflective_philosophy']}",
        f"- **Afterlife Belief:** {data['afterlife_belief']}",
        f"- **Founding Myth Seed:** {data['founding_myth_seed']}",
        "",
        "## Virtues, Sins, and Law",
        "",
        f"- **Virtues:** {', '.join(data['virtues'])}",
        f"- **Sins:** {', '.join(data['sins'])}",
        "- **Reflection in Law:**",
    ]
    for law in data["codified_laws"]:
        lines.append(f"  - {law}")
    lines.extend([
        "",
        "## Sociological Tendencies",
        "",
        f"- **Behavior Control:** {t['behavior_control']}",
        f"- **Tolerance:** {t['tolerance']}",
        f"- **Militarization:** {t['militarization']}",
        f"- **Spread Dynamic:** {t['empire_spread']}",
        f"- **Type of Internal Conflict:** {t['internal_conflict']}",
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Science-adjacent fictional religion sociology generator")
    parser.add_argument("--name", default="Toranism")
    parser.add_argument("--environment", default="rainforest", help="Ecosystem (e.g. rainforest, subarctic, desert, coastal)")
    parser.add_argument("--corpse", choices=["destroy", "recycle", "preserve"], default="destroy")
    parser.add_argument("--theism", choices=["monotheistic", "polytheistic", "non-theistic"], default="polytheistic")
    parser.add_argument("--worship", choices=["theocratic", "formal", "informal"], default="formal")
    parser.add_argument("--involvement", choices=["direct", "indirect", "subtle"], default="indirect")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    parser.add_argument("--output", help="Output file path")
    args = parser.parse_args()

    result = build_religion(args.name, args.environment, args.corpse, args.theism, args.worship, args.involvement)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(result)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
