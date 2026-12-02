---
name: magic-systems
description: Designs, audits, and dramatizes magic systems for fantasy and science fiction. Use for Sanderson's Laws, hard/soft/hybrid magic, limitations and costs, elemental magic (Aristotelian, Wu Xing, custom), anthropological magic without mana-bar cliches, magic system critique, Hollow Iceberg world planning, scene grounding, or POV/tense choice for magic exposition.
---

# Magic Systems

Router for six focused sub-skills plus zero-dependency Python CLIs. Read the matching sub-skill before running its tool; CLI paths are relative to this folder.

| Sub-skill | Use it for | CLI |
|---|---|---|
| [`magic-system-architect`](magic-system-architect/SKILL.md) | New systems: four laws, spectrum, flaws/limitations/weaknesses/costs | - |
| [`magic-system-auditor`](magic-system-auditor/SKILL.md) | 6 mistakes, Triangle of Story, world-logic stress tests | `python tools/magic_system_auditor.py --input examples/sample_magic_spec.json` |
| [`historical-anthropological-magic`](historical-anthropological-magic/SKILL.md) | Mundane, distributed, relational, socially judged magic | - |
| [`elemental-magic-designer`](elemental-magic-designer/SKILL.md) | Element models, edge cases, soul barrier | `python tools/elemental_matrix_builder.py --model wuxing` |
| [`worldbuilding-iceberg-architect`](worldbuilding-iceberg-architect/SKILL.md) | Scope control, Hollow Iceberg, Recovery | `python tools/hollow_iceberg_planner.py --input examples/sample_world_config.json` |
| [`scene-grounding-pov-craft`](scene-grounding-pov-craft/SKILL.md) | Concrete anchors, naming, POV/tense, no info-dumps | `python tools/pov_tense_advisor.py`, `python tools/fantasy_name_generator.py` |

## Workflow

1. Architect the system, with elemental or anthropological sub-skills as needed.
2. Audit it and fix findings before drafting.
3. Plan only 2-3 deep world pillars, then ground the rules in scenes.

Scaffold a project with `scripts/init_world_project.py`; verify this bundle with `python scripts/validate_skillset.py`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Social and economic consequences of magic: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Gods, spirits, and cults: [`../mythos-religion/SKILL.md`](../mythos-religion/SKILL.md)
- Magic embodied in a species: [`../species-design/SKILL.md`](../species-design/SKILL.md)
- Recording results in a Story Bible: [`../worldbuilding/SKILL.md`](../worldbuilding/SKILL.md) (a magic system is a `system`)
