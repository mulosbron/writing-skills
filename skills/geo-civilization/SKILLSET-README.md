# Geo-Civilization Skillset

Skills, tools, scripts, data, and templates for modeling, analyzing, and simulating how geography shapes civilizations, mountain systems, city placement, imperial borders, and modern urban fabric. Geography sets constraints; the determinism critic keeps human agency in the picture.

| Folder | Content |
| :--- | :--- |
| Six sub-skill folders | `SKILL.md` + reference tables |
| `scripts/` | 6 Python 3 CLIs (standard library only) |
| `tools/` | `tool_definitions.json` + `interactive_empire_sim.html` browser simulator |
| `data/` | Biome matrix, terrain travel costs, urban map palette, sample world |
| `templates/` | Civilization dossier, 5-era city evolution sheet, mountain campaign brief |

## CLI Quick Start

```bash
# 1. Empire & trade network simulation on a sample world (with evolutionary specialization)
python3 scripts/geo_civ_cli.py simulate --generations 20 --trade-weight 0.5 --water-discount 0.4

# 2. Multi-era city placement and momentum scoring
python3 scripts/geo_civ_cli.py score-city --input data/sample_world.json

# 3. Modern city block population and public services (schools/hospitals/barracks)
python3 scripts/geo_civ_cli.py urban-math --blocks 400 --density medium --avg-floors 4

# 4. Mountain region, microclimate, war logistics, and mythology profile
python3 scripts/geo_civ_cli.py mountain-profile --formation subduction --latitude tropical --arid false

# 5. Geographic determinism and human agency (chicken-and-egg) audit
python3 scripts/geo_civ_cli.py audit-determinism --input data/sample_world.json
```

Open `tools/interactive_empire_sim.html` in any modern browser to try travel cost, shallow-water fisheries, trade connections, water discount, agriculture/trade weight, and evolutionary mutation (+10% / -10%) visually.

## Sources

1. Geography and the rise of civilizations (`https://www.youtube.com/watch?v=pqpWr9k6Mno`)
2. Mountains: tectonics, climate, economy, culture, war, and religion (`https://www.youtube.com/watch?v=gr7h-QdGINk`)
3. City placement across 5 eras and momentum (`https://www.youtube.com/watch?v=8sn_6xKotUU`)
4. Empire simulator based on travel speed and trade networks (`https://www.youtube.com/watch?v=LeuAK_7jACM`)
5. 10 practical rules for drawing a coherent modern city map (`https://www.youtube.com/watch?v=N4a_1P1yfZw`)
