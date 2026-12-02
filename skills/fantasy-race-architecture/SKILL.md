---
name: fantasy-race-architecture
description: Designs casts of fantasy or sci-fi races from internal wiring (perception, imagination, fear, time) instead of costumes, balances them across shared axes, grounds them in environment, and stress-tests them with the Gunshot Test. Use when races feel like humans in costumes, when building 3-5 contrasting species, or when validating a species cast before drafting.
---

# Fantasy Race Architecture

Router for four focused sub-skills plus a zero-dependency Node.js 18+ CLI. Read the matching sub-skill first; CLI paths are relative to this folder.

| Order | Sub-skill | Use it for | CLI |
|---|---|---|---|
| 1 | [`internal-first-race-designer`](internal-first-race-designer/SKILL.md) | Non-transferable inner traits before looks | `node scripts/cli.js audit-costume <cast.json>` |
| 2 | [`balance-pattern-architect`](balance-pattern-architect/SKILL.md) | Odd-numbered casts on shared axes | `node scripts/cli.js balance --races 3 --mode cross-mixed` |
| 3 | [`congruent-evolution-loop`](congruent-evolution-loop/SKILL.md) | Environment, inner traits, body, culture | `node scripts/cli.js check-loop <cast.json>` |
| 4 | [`gunshot-test-validator`](gunshot-test-validator/SKILL.md) | Who stays, who flees, who fired | `node scripts/cli.js gunshot-test <cast.json>` |

Sample cast: `congruent-evolution-loop/examples/shore-hill-mountain-case-study.json`. Schema: `schemas/species-cast.schema.json`. Export: `node scripts/cli.js export-bible <cast.json> [output.md]`. Check the bundle with `npm test` and `npm run validate`. Overview: [`SKILLSET-README.md`](SKILLSET-README.md).

## Handoffs

- Biology, ecology, evolution, and redesigning a known race: [`../species-design/SKILL.md`](../species-design/SKILL.md)
- Full cultures: [`../culture-building/SKILL.md`](../culture-building/SKILL.md)
- Individual characters of a race: [`../character-management/SKILL.md`](../character-management/SKILL.md)
