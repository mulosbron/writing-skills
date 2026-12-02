# Culture Building Skillset

AI agent skills, zero-dependency Python 3 CLI scripts, LLM tool schemas (OpenAI & MCP), prompt chains, and fillable templates for culture, society, politics, invention, cuisine, and history, extracted from 12 worldbuilding lessons (source ids in `manifest.json`).

| Folder | Content |
| :--- | :--- |
| Six sub-skill folders | `SKILL.md` + reference tables |
| `scripts/` | 8 Python CLI tools behind `wb_cli.py` |
| `tools/` | `openai_tools.json`, `mcp_tool_definitions.json`, `prompt_chains.md` |
| `templates/` | 4 Markdown worksheets + `world_schema.json` |
| `examples/` | `example_world.json` |

## CLI Quick Start

```bash
python3 scripts/wb_cli.py --help

# 1. WOAC reverse engineering
python3 scripts/wb_cli.py woac reverse --culture "Red Nomads" --trait "Red robe" \
  --action "Show unity and deter enemies" --obstacle "Rival clan raids" --want "Survival"

# 2. Environmental pressure -> 6 culture layers
python3 scripts/wb_cli.py env --name "River Valley People" --movement-cost low --visibility open \
  --predictability high --survival-stress low --resource-cycling storable --resource-profile fertile_abundance \
  --threat-type random_undefensible

# 3. Weber class balance and mobility arc
python3 scripts/wb_cli.py class weber --name "Newly Rich Merchants" --wealth 9 --power 4 --status 3
python3 scripts/wb_cli.py class mobility --role "Smuggler Captain" --up skill --down patron_loss

# 4. 7-step invention and institution loop
python3 scripts/wb_cli.py invention --name "Drainage Mill" --problem "Sinking peat soil stays under water" \
  --resource "Uninterrupted wind" --prototype "Clumsy scoop-wheel mill lifting water 1.5 m" \
  --supply-chain "Imported timber and a millwright guild" --buyer collective_community \
  --carrier "Hired engineers" --displaced "Fen fishers and reed cutters" \
  --new-problem "Drained land sinks faster, a staircase of 3-4 mills is needed"

# 5. Cuisine, 6. precursor, 7. world validation
python3 scripts/wb_cli.py culinary --culture "Steppe Clan" --staple "Millet and dairy" \
  --fuel scarce --tech-order pottery_first --era pre_industrial
python3 scripts/wb_cli.py precursor --name "The Ash Empire" --fate hubris_calamity
python3 scripts/wb_cli.py validate examples/example_world.json
```
