#!/usr/bin/env python3
"""Classic Fantasy Archetype Redesign & Twist Generator.

Applies the 5 proven redesign frameworks (Ecosystem Animal, Essence-Anchored Push,
Three Pillars + Heavy Burden, Selective Breeding, and Lore-Gap Twist) to any
classic fantasy race archetype.
"""

from __future__ import annotations

import argparse
import json

ARCHETYPE_DEFAULTS = {
    "elf": {
        "core_adjectives": ["tall", "forest-bound", "long-lived/immortal", "acute senses", "agile"],
        "visual_anchors": ["elongated ears or ear-motifs", "lithe/distinct silhouette"],
        "lore_gap": "Immortal beings rarely suffer cognitive/memory overflow or literal ecological cost for living forever.",
        "ecosystem_push": "Treat grace and bow-strength as adaptations from flighted ancestors or endurance pack-hunters.",
        "heavy_burden_idea": "Immortality tied to a growing symbiotic plant/tree on their back; memories fade after 200 years.",
        "selective_breeding_role": "Long-endurance wilderness border guards bred to lure intruders deep into the wilds.",
    },
    "dwarf": {
        "core_adjectives": ["short/dense", "bearded", "subterranean", "stone/metal obsessed", "grudge-holding", "alcohol-loving"],
        "visual_anchors": ["prominent beard", "distinctive nose/stocky silhouette"],
        "lore_gap": "Master stone/metal crafters who traditionally lack arcane wizardry even though ~70% of spell components are minerals.",
        "ecosystem_push": "Eusocial tunnel dwellers with pheromone/vibration whisker-beards; alcohol weakens hive-link for temporary free will.",
        "heavy_burden_idea": "Manufactured/interlocking metallic insectoid exoskeleton derived from mythic earth-grub origins.",
        "selective_breeding_role": "Underground mineral harvesters selected for low-light whisker navigation and compact mass.",
    },
    "orc": {
        "core_adjectives": ["tusks", "muscular", "fierce", "tribal/martial"],
        "visual_anchors": ["prominent ever-growing tusks", "broad frame"],
        "lore_gap": "Tusks are usually purely cosmetic instead of driving grooming guilds, sacred carving, and dental theology.",
        "ecosystem_push": "Ever-growing tusks curve toward the skull if unchecked -> tusk-shaper priests and status-geometry.",
        "heavy_burden_idea": "High metabolic burn requires seasonal migration or ritualized caloric feasts that outsiders mistake for raids.",
        "selective_breeding_role": "Heavy shock-laborers or megafauna herders bred for bone density and pain tolerance.",
    },
    "gnome": {
        "core_adjectives": ["tiny", "burrowing", "clever/tinkerer", "red-capped/whimsical"],
        "visual_anchors": ["small stature", "distinctive headgear/crest"],
        "lore_gap": "Often indistinguishable from whimsical dwarves or halflings without a distinct ecological niche.",
        "ecosystem_push": "Wild burrowing prey/pest species with drill-like heads; domesticated into livestock (halflings) and arena fighters (goblins).",
        "heavy_burden_idea": "Extreme r-selection or hormonal surges force constant engineering to survive larger subterranean neighbors.",
        "selective_breeding_role": "Precision tunnel-scouts or pest-control specialists bred for cramped shafts.",
    },
    "goblin": {
        "core_adjectives": ["small", "chaotic", "rapid-breeding", "cavern/scavenger"],
        "visual_anchors": ["sharp facial features", "agile hunched posture"],
        "lore_gap": "Reduced to disposable 'always evil' fodder instead of an ecologically rational opportunistic species.",
        "ecosystem_push": "Escaped feral breed of domesticated tunnel-dwellers thriving in urban sewers and mine-shaft ecosystems.",
        "heavy_burden_idea": "Ultra-short lifespan (15-20 yrs) drives hyper-fast cultural innovation and fearless risk-taking.",
        "selective_breeding_role": "Bred for aggression and calcified skull caps as underground entertainment gladiators.",
    },
}


def generate_redesign(archetype: str, method: str) -> dict[str, object]:
    key = archetype.lower().strip()
    base = ARCHETYPE_DEFAULTS.get(
        key,
        {
            "core_adjectives": ["iconic trait 1", "iconic trait 2", "iconic habitat"],
            "visual_anchors": ["1-2 unmistakable silhouette markers"],
            "lore_gap": f"Identify a traditional rule or missing domain in classic {archetype} lore.",
            "ecosystem_push": f"Treat classic {archetype} adjectives as literal evolutionary survival adaptations.",
            "heavy_burden_idea": f"Attach a permanent physical or cognitive burden to the {archetype}'s greatest gift.",
            "selective_breeding_role": f"Reframe {archetype} as a specialized caste bred by ancient gods or empires.",
        },
    )

    methods_map = {
        "ecosystem": {
            "title": "1. Ecosystem Animal Technique (Speculative Biology Push)",
            "prompt": base["ecosystem_push"],
            "questions": [
                "What do they eat, what hunts them, and how do they raise young?",
                "Which classic 'cultural quirk' becomes a literal sensory or anatomical function?",
            ],
        },
        "essence": {
            "title": "2. Essence-Anchored Radical Push",
            "prompt": f"Lock visual anchors ({', '.join(base['visual_anchors'])}), then push anatomy/origin to a radical extreme.",
            "questions": [
                "Which archaic folklore/creation myth detail can you take literally?",
                "What 1-paragraph market/tavern sensory encounter reveals their true personality?",
            ],
        },
        "pillars": {
            "title": "3. Three Pillars + Heavy Burden + Silhouette",
            "prompt": base["heavy_burden_idea"],
            "questions": [
                "Which 3 classic pillars do you love most and want to keep?",
                "What painful cost balances their primary gift?",
                "What silhouette detail makes them recognizable from 100 meters away?",
            ],
        },
        "breeding": {
            "title": "4. Selective Breeding / Artificial Evolution",
            "prompt": base["selective_breeding_role"],
            "questions": [
                "Who bred them (tyrannical gods, precursors, empires) and for what task?",
                "What unexpected emergent trait appeared after they escaped or outlived their masters?",
            ],
        },
        "lore_gap": {
            "title": "5. Lore-Gap Twist (Build On, Don't Retcon)",
            "prompt": base["lore_gap"],
            "questions": [
                "How does this single twist explain 3+ existing tropes without erasing what fans love?",
                "What campaign-level mystery or villain motivation does this twist unlock?",
            ],
        },
    }

    selected = methods_map if method == "all" else {method: methods_map[method]}
    return {
        "archetype": archetype,
        "core_adjectives": base["core_adjectives"],
        "visual_anchors": base["visual_anchors"],
        "naming_rule": (
            "Keep the classic name ONLY if core reader expectations remain recognizable; "
            "rename the species if defining traits were removed."
        ),
        "frameworks": selected,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate classic fantasy race redesign frameworks.")
    parser.add_argument("--archetype", required=True, help="Classic race name (e.g., dwarf, elf, orc, gnome, goblin, or custom)")
    parser.add_argument(
        "--method",
        choices=["all", "ecosystem", "essence", "pillars", "breeding", "lore_gap"],
        default="all",
        help="Redesign technique to apply",
    )
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    result = generate_redesign(args.archetype, args.method)
    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    print(f"# Classic Race Redesign Brief: {result['archetype'].title()}\n")
    print(f"- **Classic Shorthand Adjectives:** {', '.join(result['core_adjectives'])}")
    print(f"- **Visual Anchors to Preserve (if keeping name):** {', '.join(result['visual_anchors'])}")
    print(f"- **Naming Rule:** {result['naming_rule']}\n")
    for fw in result["frameworks"].values():
        print(f"## {fw['title']}")
        print(f"- **Core Twist Prompt:** {fw['prompt']}")
        for q in fw["questions"]:
            print(f"  - {q}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
