---
name: world-foundations
description: Lays the foundations of a fictional world with diegetic cartography, Koppen climate, biomes, economy and currency, harbors and port cities, and conlangs with simulated sound change, backed by zero-dependency CLIs. Use for in-world maps, plausible climate and biomes, trade and money systems, port cities, constructed languages, dialects, loanwords, or writing systems.
---

# World Foundations

Router for five focused sub-skills plus zero-dependency Python CLIs. Read the matching sub-skill before running its tool; `scripts/` and `tools/` paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`cartography-and-maps`](cartography-and-maps/SKILL.md) | Tectonics, continent drafting, in-world map styles | `scripts/map_tectonics_and_cartography.py` |
| [`climate-and-koppen`](climate-and-koppen/SKILL.md) | Koppen zones, monsoons, tidally locked moons | `scripts/koppen_biome_classifier.py` |
| [`biomes-and-ecosystems`](biomes-and-ecosystems/SKILL.md) | 16+ biomes, altitude biomes, consistency check | `scripts/koppen_biome_classifier.py` |
| [`economy-trade-and-ports`](economy-trade-and-ports/SKILL.md) | Onion model, money, trade, harbors | `scripts/economy_and_trade_sim.py`, `scripts/harbor_viability_scorer.py` |
| [`conlang-and-linguistics`](conlang-and-linguistics/SKILL.md) | Phonology, sound change, dialects, scripts, fonts | `scripts/conlang_wordgen.py`, `scripts/conlang_diachronic_evolver.py` |

Demo of all domains: `python scripts/worldbuilding_cli.py --demo`. Tests: `python -m unittest scripts/tests/test_all_scripts.py`. Worksheets: `tools/templates/`. JSON Schemas: `tools/schemas/`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Civilizations, cities, and empires on this geography: [`../geo-civilization/SKILL.md`](../geo-civilization/SKILL.md)
- Customs and institutions: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Recording locations, routes, and glossary terms in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md)
