#!/usr/bin/env python3
"""New World and Magic Project Scaffolder.

Prepares a Hollow Iceberg world guide, magic system JSON definition, POV/tense
plan, and scene grounding files for a fantasy fiction project.
"""

import argparse
import json
from pathlib import Path


def scaffold_project(name: str, out_dir: Path) -> Path:
    slug = name.strip().lower().replace(" ", "-")
    project_dir = out_dir / slug
    project_dir.mkdir(parents=True, exist_ok=True)

    magic_spec = {
        "name": f"{name} Magic System",
        "hardness": "hard",
        "solves_major_climax": True,
        "rules_foreshadowed_in_text": True,
        "limitation_types": ["resource_dependence", "cultural_legal", "binding_agreement"],
        "costs": ["Rare ink/salt consumption", "Spirit contract debt"],
        "unrelated_power_branches": 1,
        "creative_applications": [
            "Sealing commercial contracts in the marketplace",
            "Finding direction in a closed room by refracting light",
        ],
        "triangle_of_story": {
            "hard_choice": "Breaking the forbidden temple seal to save a sibling",
            "character_growth": "From insecure apprentice to a master who takes responsibility",
            "interpersonal_conflict": "A jurisdiction war between temple scribes and street midwives",
            "societal_impact": "Access to sealed talismans determines guild status",
            "unique_set_pieces": "A pursuit through a flooded underground archive behind a salt barrier",
        },
        "level_10_mentor_or_antagonist_shown": True,
        "world_countermeasures": ["Waterproof beeswax coating", "Oath-breaking iron bells"],
        "anthropological_pillars": {
            "mundane_use": True,
            "distributed_expertise": True,
            "relational_power": True,
            "social_morality": True,
        },
    }

    world_config = {
        "world_name": name,
        "story_genre": "Epic Fantasy",
        "worldbuilding_deadline_days": 10,
        "deep_pillars": [
            "Magic economy and distributed craft guilds",
            "3 rival sects split from the same root",
            "Seasonal monsoon and salt-trade geography",
        ],
        "hollow_iceberg_hooks": [
            "The forgotten language of the sunken northern empire",
            "The tide legend of the second moon seen once a year",
        ],
        "recovery_primary_world_seed": "Salt, the smell of rain, and market haggling",
    }

    (project_dir / "magic_spec.json").write_text(
        json.dumps(magic_spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (project_dir / "world_config.json").write_text(
        json.dumps(world_config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (project_dir / "scene_anchors.md").write_text(
        f"# {name} - Scene Grounding and Anchors\n\n"
        "## Dan Wells One-High-Detail Notes\n"
        "- Location 1: `[1-3 sharp sensory details]`\n\n"
        "## Pyramid of Abstraction Check\n"
        "- [ ] Does the scene opening use at least 2 senses (other than sight)?\n"
        "- [ ] Is the magic rule dissolved into action/tension?\n",
        encoding="utf-8",
    )

    return project_dir


def main() -> int:
    parser = argparse.ArgumentParser(description="Creates a new world and magic project scaffold.")
    parser.add_argument("--name", required=True, help="Project / world name")
    parser.add_argument("--out", default="./projects", help="Parent output folder")
    args = parser.parse_args()

    created = scaffold_project(args.name, Path(args.out))
    print(f"Project scaffold created: {created}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
