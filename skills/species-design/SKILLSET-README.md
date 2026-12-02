# Fantasy & Alien Species Creation, Redesign, and Speculative Biology Skillset

Sub-skills and Python 3 standard-library tools for fantasy race design, reinterpreting classic archetypes, speculative biology, evolutionary species building, interspecies politics/demographics, and visual design language.

| Need / Scenario | Sub-skill | Script / Tool |
| :--- | :--- | :--- |
| Derive culture, religion, politics, and art from biological traits | `biology-to-culture-engine` | `woac_culture_engine.py` |
| Build star, planet, abiogenesis, LUCA, phyla, and sapience evolution | `speculative-biosphere-evolution` | `planet_biosphere_calc.py` |
| Design animal ecology, lifespan, aging, reproduction, shelter/diet | `non-human-ecology-and-life-stages` | `lifespan_demographics_sim.py` |
| Rescue classic races such as elf, dwarf, orc, gnome from cliche | `classic-race-redesign-and-twist` | `trope_subversion_generator.py` |
| City demographics, hybrid models, diplomacy, endlings | `interspecies-politics-and-demographics` | `interspecies_matrix_tool.py` |
| Visual design language, shape semiotics, concept brief | `visual-design-language-and-factions` | `visual_design_brief_template.md` |
| Test a species file for cliche and consistency | Whole skillset | `tools/species_bible_validator.py` |

```bash
python3 tools/skillset_cli.py --help
python3 tools/skillset_cli.py woac --input examples/veth_sample.json
python3 tools/skillset_cli.py planet --input examples/planet_sample.json
python3 tools/skillset_cli.py lifespan --max-age 500 --adult-age 40 --infant-mortality 0.05 --birth-interval 30 --strategy K
python3 tools/skillset_cli.py redesign --archetype dwarf --method all
python3 tools/skillset_cli.py interspecies --input examples/interspecies_sample.json
python3 tools/skillset_cli.py validate --input examples/veth_sample.json
```
