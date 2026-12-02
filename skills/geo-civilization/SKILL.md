---
name: geo-civilization
description: Derives civilizations, cities, empires, and mountain cultures from geography while keeping human agency, with scoring and simulation CLIs. Use for biome-to-civilization design, multi-era city placement, imperial border and trade simulation, mountain regions and campaigns, modern city maps, or checking a design for geographic determinism.
---

# Geo-Civilization

Router for six focused sub-skills plus zero-dependency Python CLIs. Read the matching sub-skill before running its tool; `scripts/`, `data/`, `tools/`, and `templates/` paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`geo-civilization-architect`](geo-civilization-architect/SKILL.md) | Problems, opportunities, interconnectivity across 7 biomes | - |
| [`mountain-worldbuilder`](mountain-worldbuilder/SKILL.md) | Mountain systems, cultures, warfare, sacred peaks | `scripts/geo_civ_cli.py mountain-profile` |
| [`multi-era-city-placer`](multi-era-city-placer/SKILL.md) | Cities across 5 eras, momentum, ghost towns | `scripts/geo_civ_cli.py score-city` |
| [`empire-border-simulator`](empire-border-simulator/SKILL.md) | Borders, trade networks, straits | `scripts/geo_civ_cli.py simulate` |
| [`modern-urban-cartographer`](modern-urban-cartographer/SKILL.md) | City maps, density, block population | `scripts/geo_civ_cli.py urban-math` |
| [`determinism-critic`](determinism-critic/SKILL.md) | Agency, institutions, contingency audit | `scripts/geo_civ_cli.py audit-determinism` |

## Workflow

1. Fill `templates/civilization_dossier_template.md` with the architect sub-skill.
2. Place cities and borders; add mountains or an urban map where the story needs them.
3. Always finish with `determinism-critic`: `python scripts/geo_civ_cli.py audit-determinism --input data/sample_world.json` on your own world file.

Browser simulator: `tools/interactive_empire_sim.html`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Customs, class, and institutions in depth: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Economy, ports, climate, maps, and languages: [`../world-foundations/SKILL.md`](../world-foundations/SKILL.md)
- Recording results in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md)
