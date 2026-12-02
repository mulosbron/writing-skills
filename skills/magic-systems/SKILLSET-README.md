# Magic Systems and Worldbuilding Skillset

6 modular skills, 5 Python CLI tools, 3 automation/validation scripts, and sample configurations on magic system design, worldbuilding, anthropological magic, elemental systems, scene grounding, and POV & tense. Python 3.8+, standard library only.

```bash
# Validate all sub-skills and tools
python3 scripts/validate_skillset.py

# Run demo output for every CLI tool
bash scripts/run_all_demos.sh

# Scaffold a new world and magic project
python3 scripts/init_world_project.py --name "ash-empire" --out ./my-projects

# Elemental matrix (aristotelian | wuxing | custom)
python3 tools/elemental_matrix_builder.py --model custom --elements "Wind,Water,Fire,Stone,Lightning,Life" --quintessence "Soul"

# POV and tense advisor
python3 tools/pov_tense_advisor.py --cast-size 4 --genre adult-fantasy --infodump-heavy --unreliable

# Fantasy names
python3 tools/fantasy_name_generator.py --mode symmetric --count 10
python3 tools/fantasy_name_generator.py --mode phonotactic --style polynesian --count 10
```

## Source Lectures and Analyses

1. Brandon Sanderson - *Worldbuilding Week 1: Sanderson's Laws of Magic* (`ATNvOk5rIJA`)
2. Brandon Sanderson - *Worldbuilding Week 2 & Viewpoint / Tense* (`mGgGBZutVVg`)
3. Brandon Sanderson - *Sanderfact: Why No Elves or Dwarves?* (`PfzTRMFTX-s`)
4. *Hard Magic Systems: Predictability, Limitations, Weaknesses, Costs, Style* (`iMJQb5bGu_g`)
5. Religion for Breakfast - *4 Things Fantasy Magic Gets Wrong (Anthropology & Archaeology)* (`1XN9QaX2plk`)
6. Jed Herne - *6 Magic System Mistakes* (`rrHtoux9zzQ`)
7. *Hard vs. Soft vs. Hybrid Magic Systems* (`uswew80PA60`)
8. Tale Foundry - *Disenchantment, Re-enchantment & Tolkien's Escape and Recovery* (`vcXtQz_p_GU`)
9. Overly Sarcastic Productions - *Trope Talk: Elemental Magic* (`uScf3xbmedE`)
10. A Critical Dragon - *Hard Magic vs. Soft Magic: Spectrum, RPG Origins & Narrative Integration* (`g6uQvZEFyjU`)
