#!/usr/bin/env python3
"""Pantheon Generator: 3-6-9 Pyramid, Dual-God Dichotomy (14 RPG domains), or Animistic Kami."""

import argparse
import json
import random
from pathlib import Path
from typing import Any, Dict, List


ALL_14_DOMAINS = [
    "Life", "Light", "Nature", "Order", "Peace", "Grave", "War",
    "Twilight", "Arcana", "Knowledge", "Forge", "Tempest", "Trickery", "Death",
]


def build_pyramid_369(name: str, seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    s_tiers = [
        {
            "name": "Izaj (Pillar of Nature)",
            "tier": "Luminary (S-Tier)",
            "sphere": "Nature, the Four Elements, and the Biosphere",
            "domains": ["Nature", "Tempest", "Life", "Light"],
            "aspects": [
                {"type": "Humanoid Face A (Masculine Archetype)", "title": "The Green Warden"},
                {"type": "Humanoid Face B (Feminine Archetype)", "title": "Mother of the Harvest"},
                {"type": "Monstrous Face", "title": "The Giant Whose Roots Reach the Ocean"},
                {"type": "Symbol / Cipher", "title": "Nested Three-Leaf Spiral"},
            ],
            "anchor": "Living ecosystems and elemental flows",
            "worship_motivation": "Fertility, protection from storms, and the balance of nature",
            "corruption_purview": "Sickness of Body / Plague",
        },
        {
            "name": "Umbriel (Pillar of Spirit and Mystery)",
            "tier": "Luminary (S-Tier)",
            "sphere": "Time, Magic, Death, and the Unknown",
            "domains": ["Arcana", "Death", "Grave", "Twilight"],
            "aspects": [
                {"type": "Humanoid Face A (Masculine Archetype)", "title": "The Silent Clockmaker"},
                {"type": "Humanoid Face B (Feminine Archetype)", "title": "The Veil Weaver"},
                {"type": "Monstrous Face", "title": "The Star-Swallowing Shadow Leviathan"},
                {"type": "Symbol / Cipher", "title": "Broken Hourglass and Eye"},
            ],
            "anchor": "Passages, borders, magical nodes, and graveyards",
            "worship_motivation": "Secret knowledge, peace for the dead, and understanding fate",
            "corruption_purview": "Sickness of Soul / Corruption",
        },
        {
            "name": "Atheron (Pillar of Sapient Life)",
            "tier": "Luminary (S-Tier)",
            "sphere": "Language, Intelligence, Art, Philosophy, and Emotion",
            "domains": ["Knowledge", "Order", "Forge", "Peace", "War", "Trickery"],
            "aspects": [
                {"type": "Humanoid Face A (Masculine Archetype)", "title": "The Master Builder"},
                {"type": "Humanoid Face B (Feminine Archetype)", "title": "The Bard of Inspiration"},
                {"type": "Monstrous Face", "title": "The Choir of a Hundred Masks"},
                {"type": "Symbol / Cipher", "title": "Golden Scales and Pen"},
            ],
            "anchor": "Cities, libraries, workshops, and treaties",
            "worship_motivation": "Craft, justice, art, and social order",
            "corruption_purview": "Sickness of Mind / Madness",
        },
    ]

    saints = [
        {"name": "Saint Silvan (Izaj)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "The Hunt and Survival", "domains": ["Nature"], "worship_motivation": "Hunting and finding the way in the wild"},
        {"name": "Saint Flora (Izaj)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "Healing and Mercy", "domains": ["Life"], "worship_motivation": "Recovery from illness"},
        {"name": "Saint Celestion (Umbriel)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "Prophecy and Intuition", "domains": ["Twilight"], "worship_motivation": "Making the unknown foreseeable"},
        {"name": "Saint Vespera (Umbriel)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "Mourning and Consolation", "domains": ["Grave"], "worship_motivation": "Seeing off the lost"},
        {"name": "Saint Kael (Atheron)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "Honor and Oath", "domains": ["Order"], "worship_motivation": "Seeking contracts and justice"},
        {"name": "Saint Lyra (Atheron)", "tier": "Silver / Sinner Saint (Gray Zone)", "sphere": "Passion and Art", "domains": ["Trickery"], "worship_motivation": "Inspiration and bold ventures"},
    ]

    shroud_sins = [
        ("Pride", "Atheron"), ("Greed", "Atheron"), ("Envy", "Atheron"),
        ("Gluttony", "Izaj"), ("Sloth", "Izaj"), ("Plague", "Izaj"),
        ("Wrath", "Umbriel"), ("Lust", "Umbriel"), ("Despair", "Umbriel"),
    ]
    rng.shuffle(shroud_sins)
    demons = [
        {
            "name": f"Shadow-{i+1}: Demon of {sin}",
            "tier": "Shroud (9 Demons / Darkness)",
            "sphere": f"{sin} and the corruption of {patron}'s domain",
            "domains": ["Death" if patron == "Umbriel" else "Trickery"],
            "worship_motivation": "Fear, appeasement, or desperate bargaining",
        }
        for i, (sin, patron) in enumerate(shroud_sins)
    ]

    return {
        "name": name,
        "model": "pyramid-369",
        "non_intervention_rule": "The high gods are like many-faceted diamonds; their direct descent shatters the mortal mind, so they act only through the 6 Saints and clerics.",
        "idioms": [
            "Saints be damned!",
            "I swear on the Gray.",
            "Which of the Nine Shadows is this?",
            "You're looking at another face of the diamond.",
        ],
        "deities": s_tiers + saints + demons,
    }


def build_dual_dichotomy(name: str) -> Dict[str, Any]:
    deities = [
        {
            "name": "Solaria (Sun Goddess - Creation)",
            "tier": "Greater Cosmic Dichotomy",
            "sphere": "Creation, Action, and the Outer World",
            "domains": ["Life", "Light", "Nature", "Order", "Peace", "Grave", "War"],
            "aspects": [
                {
                    "name": "Sunrise (Beginning)",
                    "domains": ["Life", "Light", "Nature"],
                    "worshippers": "Farmers, druids, parents, teachers, artists",
                },
                {
                    "name": "Zenith (Maintenance and Routine)",
                    "domains": ["Order", "Peace", "Life", "Light"],
                    "worshippers": "Healers, doctors, politicians, envoys",
                },
                {
                    "name": "Sunset (Ending and Termination)",
                    "domains": ["Grave", "Peace", "War"],
                    "worshippers": "Undertakers, soldiers, generals, those who wish for oppression to end",
                },
            ],
            "anchor": "The daytime sky and places of production",
            "worship_motivation": "Creating, keeping order, and ending pain/war",
        },
        {
            "name": "Lunaris (Moon God - Change)",
            "tier": "Greater Cosmic Dichotomy",
            "sphere": "Change, Transformation, and the Inner World",
            "domains": ["Twilight", "Order", "Grave", "Arcana", "Knowledge", "Forge", "Tempest", "Trickery", "Death"],
            "aspects": [
                {
                    "name": "Crescent / Waxing Moon (Transition and Psychopomp)",
                    "domains": ["Twilight", "Order", "Grave"],
                    "worshippers": "Death priests, entrepreneurs, adventurers setting out anew",
                },
                {
                    "name": "Full Moon (Active Transformation)",
                    "domains": ["Arcana", "Knowledge", "Forge", "Tempest"],
                    "worshippers": "Wizards, academics, blacksmiths, sailors",
                },
                {
                    "name": "Waning Moon (End of Change and Darkness)",
                    "domains": ["Trickery", "Death"],
                    "worshippers": "Spies, necromancers, innkeepers, night workers",
                },
            ],
            "anchor": "The night sky, dreams, tides, and moments of inner transformation",
            "worship_motivation": "Knowledge, magic, craft, rites of passage, and secrecy",
        },
    ]
    return {
        "name": name,
        "model": "dual-dichotomy",
        "non_intervention_rule": "The Horizon God (the Third, Silent Arbiter) binds Sun and Moon to the firmament; they can touch the world only through champions and clerics.",
        "idioms": [
            "Clear as sunrise.",
            "Iron is forged at full moon.",
            "May sunset end this quarrel.",
            "May the Waning Moon keep your secret.",
        ],
        "deities": deities,
    }


def build_kami_local(name: str, count: int, seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    anchors = [
        ("the Red Plane Tree", ["Nature", "Life"], "If the tree is cut it dies or becomes a vengeful spirit."),
        ("the Misty Steppe Pass", ["Twilight", "Tempest"], "Controls storm and mist only within the pass."),
        ("the Old Smithy Hearth", ["Forge", "Light"], "Sleeps when the fire is out; grows strong when a sword is forged."),
        ("the West Harbor Breakwater", ["Tempest", "Order"], "Cannot help sailors outside the harbor limits."),
        ("the Forgotten War Bridge", ["War", "Grave"], "Holds the oaths of those who cross the bridge."),
        ("the Village Well and Cistern", ["Life", "Peace"], "Weakens and brings drought if the water is fouled."),
        ("the North Tower Bell", ["Knowledge", "Order"], "Effective only in the valley the bell's sound reaches."),
        ("the Dark Cellar Lantern", ["Trickery", "Twilight"], "Shows the way through the city's hidden passages."),
    ]
    rng.shuffle(anchors)
    chosen = anchors[: max(2, min(count, len(anchors)))]
    deities = []
    for idx, (place, domains, limit) in enumerate(chosen, start=1):
        deities.append({
            "name": f"Kami of {place} (#{idx})",
            "tier": "Local Kami (Low Power / High Interaction)",
            "sphere": f"Guardianship of {place}",
            "domains": domains,
            "anchor": place,
            "worship_motivation": f"Those living near {place} seek everyday protection and fertility",
            "local_limit": limit,
        })
    return {
        "name": name,
        "model": "kami-local",
        "non_intervention_rule": "Each Kami is strong only within its own physical place/object (anchor); intervening in distant crises is physically impossible.",
        "idioms": [
            "May the hearth's spirit not go out.",
            "Let the village tree be witness.",
            "Don't set out without leaving bread for the Kami of the pass.",
        ],
        "deities": deities,
    }


def render_markdown(data: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"# {data['name']}",
        "",
        f"- **Model:** `{data['model']}`",
        f"- **Non-Intervention Rule:** {data['non_intervention_rule']}",
        "",
        "## Everyday Idioms and Oaths",
        "",
    ]
    for idiom in data.get("idioms", []):
        lines.append(f"- \"{idiom}\"")
    lines.extend(["", "## Gods and Tiers", ""])
    for d in data["deities"]:
        lines.append(f"### {d['name']} ({d['tier']})")
        lines.append(f"- **Sphere:** {d.get('sphere', '-')}")
        lines.append(f"- **RPG Domains:** {', '.join(d.get('domains', []))}")
        if d.get("anchor"):
            lines.append(f"- **Anchor:** {d['anchor']}")
        if d.get("worship_motivation"):
            lines.append(f"- **Worship Motivation:** {d['worship_motivation']}")
        if d.get("aspects"):
            lines.append("- **Aspects / Diamond Faces:**")
            for a in d["aspects"]:
                label = a.get("name") or a.get("type")
                detail = a.get("title") or f"{', '.join(a.get('domains', []))} ({a.get('worshippers', '')})"
                lines.append(f"  - **{label}:** {detail}")
        lines.append("")
    return "\n".join(lines).strip() + "\n"


def generate_pantheon(model: str, name: str, count: int = 6, seed: int = 42) -> Dict[str, Any]:
    if model == "pyramid-369":
        return build_pyramid_369(name, seed)
    if model == "dual-dichotomy":
        return build_dual_dichotomy(name)
    if model == "kami-local":
        return build_kami_local(name, count, seed)
    raise ValueError(f"Unsupported model: {model}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Fantasy pantheon architecture generator (3-6-9, Dichotomy, Kami)")
    parser.add_argument("--model", choices=["pyramid-369", "dual-dichotomy", "kami-local"], default="dual-dichotomy")
    parser.add_argument("--name", default="Pantheon of Aethelgard")
    parser.add_argument("--count", type=int, default=6, help="Number of local gods for the kami-local model")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    parser.add_argument("--output", help="Output file path (stdout if omitted)")
    args = parser.parse_args()

    result = generate_pantheon(args.model, args.name, args.count, args.seed)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(result)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
