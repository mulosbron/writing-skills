---
name: culture-building
description: Builds causally grounded cultures, class systems, politics, inventions, cuisines, and deep history for fictional worlds. Use for WOAC causality, environment-to-culture derivation, Weber class analysis and social mobility, institutions and law, technology consequences, food culture, precursor civilizations, or checking a world JSON for coherence.
---

# Culture Building

Router for six focused sub-skills plus zero-dependency Python CLIs (Python 3.10+). Read the matching sub-skill before running its tool; CLI paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`culture-causality-engine`](culture-causality-engine/SKILL.md) | WOAC loops, 4 pressures to 6 culture layers, quick culture template | `python scripts/wb_cli.py woac` / `env` |
| [`society-class-and-mobility`](society-class-and-mobility/SKILL.md) | Wealth/power/status, 5 rises and 5 falls, caste, sociolects | `python scripts/wb_cli.py class` |
| [`politics-and-institutions`](politics-and-institutions/SKILL.md) | Official vs real power, law, non-state actors, collapse | `python scripts/wb_cli.py validate` |
| [`invention-and-tech-loop`](invention-and-tech-loop/SKILL.md) | 7-step invention loop, friction, new institutions | `python scripts/wb_cli.py invention` |
| [`culinary-and-material-life`](culinary-and-material-life/SKILL.md) | Fuel, pottery-agriculture sequence, status foods | `python scripts/wb_cli.py culinary` |
| [`deep-history-and-precursors`](deep-history-and-precursors/SKILL.md) | Migration, early civilizations, 5 precursor fates | `python scripts/wb_cli.py precursor` |

## Workflow

1. Derive a culture from its environment, then deepen striking customs with WOAC.
2. Add class, institutions, food, and one disruptive invention; add deep history only where it feeds the present.
3. Break the monolith (subcultures, what the culture gets wrong), then run `python scripts/wb_cli.py validate examples/example_world.json` on your own world file.

Worksheets and JSON Schema: `templates/`. LLM tool schemas and prompt chains: `tools/`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Civilization shaped by terrain, cities, and empires: [`../geo-civilization/SKILL.md`](../geo-civilization/SKILL.md)
- Economy, ports, climate, and conlangs: [`../world-foundations/SKILL.md`](../world-foundations/SKILL.md)
- Non-human cultures derived from bodies: [`../species-design/SKILL.md`](../species-design/SKILL.md)
- Religion in depth: [`../mythos-religion/SKILL.md`](../mythos-religion/SKILL.md)
- Lived-in detail at scene scale: [`../world-texture/SKILL.md`](../world-texture/SKILL.md)
- Recording results in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md)
