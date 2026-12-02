---
name: species-design
description: Designs non-human species and speculative biology for fantasy and science fiction. Use for alien biospheres, planetary habitability, evolution of sapience, life stages and lifespans, biology-to-culture derivation, classic race redesign (elves, dwarves, orcs), hybrids and multi-species demographics, or species and faction visual design briefs.
---

# Species Design and Speculative Biology

Router for six focused sub-skills plus zero-dependency Python CLIs. Read the matching sub-skill before running its tool; CLI paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`speculative-biosphere-evolution`](speculative-biosphere-evolution/SKILL.md) | Planet, biochemistry, phyla, sapience | `python tools/skillset_cli.py planet --input examples/planet_sample.json` |
| [`non-human-ecology-and-life-stages`](non-human-ecology-and-life-stages/SKILL.md) | Ecological archetypes, lifespan, reproduction, needs | `python tools/skillset_cli.py lifespan` |
| [`biology-to-culture-engine`](biology-to-culture-engine/SKILL.md) | Body-as-environment, WOAC culture, anti-Planet-of-Hats | `python tools/skillset_cli.py woac --input examples/veth_sample.json` |
| [`classic-race-redesign-and-twist`](classic-race-redesign-and-twist/SKILL.md) | Redesigning elves, dwarves, gnomes, goblins, orcs | `python tools/skillset_cli.py redesign --archetype dwarf --method all` |
| [`interspecies-politics-and-demographics`](interspecies-politics-and-demographics/SKILL.md) | Multi-species cities, hybrids, endlings | `python tools/skillset_cli.py interspecies --input examples/interspecies_sample.json` |
| [`visual-design-language-and-factions`](visual-design-language-and-factions/SKILL.md) | Shape language, motifs, art briefs | - |

Before finalizing a species file, run `python tools/skillset_cli.py validate --input examples/veth_sample.json` on it. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Designing a *cast* of races from inner wiring and stress-testing it: [`../fantasy-race-architecture/SKILL.md`](../fantasy-race-architecture/SKILL.md). Use this skill for biology and ecology; use that one for perception, instinct, and contrast between races.
- Full society, class, and politics: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Belief and gods: [`../mythos-religion/SKILL.md`](../mythos-religion/SKILL.md)
- Recording results in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md)
