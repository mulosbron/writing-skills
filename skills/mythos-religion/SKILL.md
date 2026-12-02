---
name: mythos-religion
description: Designs religions, pantheons, deity cosmology, liturgy, and urban legends for fiction, games, and TTRPG worlds. Use when the user wants gods, a pantheon, a faith, religious law, funerary customs, god death or non-intervention rules, chants, oaths, idioms, cryptids, or local folklore.
---

# Mythos and Religion

Router for five focused sub-skills plus zero-dependency Python CLIs. Read the matching sub-skill before running its tool; CLI paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`pantheon-architect`](pantheon-architect/SKILL.md) | 3-6-9 pyramid, dichotomy + aspects, local kami, domain coverage | `python tools/mythos_cli.py pantheon` |
| [`religion-sociology-builder`](religion-sociology-builder/SKILL.md) | Funerary ecology, virtues/sins to law, theism types, institutions | `python tools/mythos_cli.py religion` |
| [`deity-cosmology-writer`](deity-cosmology-writer/SKILL.md) | What gods are, power tiers, god death, non-intervention, pantheon audit | `python tools/mythos_cli.py audit` |
| [`mythic-liturgy-crafter`](mythic-liturgy-crafter/SKILL.md) | Chants, masks, oaths, idioms, one-page handouts | `python tools/mythos_cli.py liturgy` |
| [`urban-legend-forger`](urban-legend-forger/SKILL.md) | Cryptids, local legends, cultural mutation | `python tools/mythos_cli.py legend` |

## Workflow

1. Build the faith from below (`religion-sociology-builder`) when the culture comes first, or from above (`pantheon-architect`) when the gods come first.
2. Fix what gods can and cannot do (`deity-cosmology-writer`), then audit: `python tools/mythos_cli.py audit --input tools/examples/sample_pantheon.json`.
3. Add table-ready voice (`mythic-liturgy-crafter`) and street-level belief (`urban-legend-forger`).

Schemas: `tools/schemas/`. Samples: `tools/examples/`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Culture that practices the faith: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Magic bound to gods or spirits: [`../magic-systems/SKILL.md`](../magic-systems/SKILL.md)
- Species whose bodies shape belief: [`../species-design/SKILL.md`](../species-design/SKILL.md)
- Recording results in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md) (religion is a `system`, a church is a `faction`)
