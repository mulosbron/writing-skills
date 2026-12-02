# World Foundations Skillset (Maps, Climate, Biomes, Economy & Conlangs)

Five agent skills, JSON data and schemas, fillable worksheets, and Python scripts distilled from worldbuilding lessons.

| Folder | Content |
| :--- | :--- |
| `cartography-and-maps/` | Tectonics, continent building, diegetic cartography |
| `climate-and-koppen/` | Koppen Hadley-cell rules, wind, currents, tidally locked moons |
| `biomes-and-ecosystems/` | 16+ biomes, vertical mountain biomes, consistency check |
| `economy-trade-and-ports/` | Onion model layers 1-3, barter to money, port and strait cities |
| `conlang-and-linguistics/` | 5-step conlang + diachronic sound change, dialects, loanwords, fonts |
| `scripts/` | 7 Python CLIs + tests (standard library only) |
| `tools/` | `data/` (JSON), `schemas/` (JSON Schema), `templates/` (Markdown worksheets) |

## CLI Quick Start

```bash
# 1. End-to-end demo of all 5 domains
python3 scripts/worldbuilding_cli.py --demo

# 2. Koppen climate and biome classification
python3 scripts/koppen_biome_classifier.py --lat 18 --current warm --wind onshore --monsoon-coast

# 3. Diegetic map and tectonic design brief
python3 scripts/map_tectonics_and_cartography.py --world Kyon --style religious_narrative

# 4. Economy: supply-demand price & multi-currency/commodity conversion
python3 scripts/economy_and_trade_sim.py price --base 14 --supply 2 --demand 9 --utility 8
python3 scripts/economy_and_trade_sim.py convert --amount 2 --from-curr sari --to-curr banu

# 5. Port city scoring
python3 scripts/harbor_viability_scorer.py --name "Golden Horn" --type strait --deep 9 --sheltered 9 --trade 10 --choke-point

# 6. Conlang word generation and diachronic sound evolution
python3 scripts/conlang_wordgen.py --pattern "CVC(A)" --count 10 --seed 42
python3 scripts/conlang_diachronic_evolver.py --demo

# 7. Run all tests
python3 -m unittest scripts/tests/test_all_scripts.py -v
```

## Sources

1. Koppen Climate Classification (Artifexian): https://www.youtube.com/watch?v=5lCbxMZJ4zA
2. Fantasy Cartography & Diegetic Maps: https://www.youtube.com/watch?v=TtgpJL080VE
3. Biomes, Wind, Coriolis & Non-Earth Moons: https://www.youtube.com/watch?v=Nr5nc3KH0Dk
4. Worldbuilding a Whole Continent: https://www.youtube.com/watch?v=r6njLk-me-A
5. Realistic World Map Workflow (Tectonics to Biomes): https://www.youtube.com/watch?v=AkMeBpTw1Rc
6. Trade & Currency Evolution (Worldbuilding Corner): https://www.youtube.com/watch?v=PvmXJ_oe870
7. Harbors & Port Cities: https://www.youtube.com/watch?v=JB_3yQH7Qvc
8. Seven-Layer Onion Model of Fantasy Economics (Layers 1-3): https://www.youtube.com/watch?v=uM5sDP5iF1o
9. Fictional Languages & Fonts Master Guide: https://www.youtube.com/watch?v=pdyfO5NCIlY
10. Diachronic Conlanging & Simulated History: https://www.youtube.com/watch?v=um9Y-BT19ZM
