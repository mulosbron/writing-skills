---
name: balance-pattern-architect
description: Construct cohesive multi-race casts using the Balance Pattern technique—assigning opposing extremes and a middle baseline across shared internal axes (perception, imagination, fear response, scale). Use when designing 3, 5, or more interacting species so their differences naturally generate narrative contrast and tension.
version: 1.0.0
tags:
  - worldbuilding
  - species-design
  - narrative-contrast
  - storytelling
---

# Balance Pattern Architect

## Purpose
Inventing one race in isolation is hard; inventing three races without a unifying framework produces arbitrary lists of disconnected quirks. The **Balance Pattern** establishes fast, high-leverage constraints across an entire cast by dividing core internal characteristics into opposing poles around a central baseline.

## When to Use This Skill
- Designing a pantheon/cast of 3, 5, or 7 sentient species for a shared setting.
- Establishing why humans (or a baseline protagonist species) sit meaningfully between extremes.
- Rebalancing an existing cast where two species feel redundant or lack dramatic friction.

## Core Rules of the Balance Pattern

### 1. Prefer Odd Numbers (3 or 5 Species)
An odd number guarantees a **middle / baseline** position.
- Typically, assign **mankind (or your POV baseline species)** the average/middle traits for poetic resonance and reader anchoring.
- Place extremes on either side of the middle.

### 2. Choose 2 to 4 Shared Internal Axes
Pull axes from `references/spectrum-axes-library.md`. Classic examples:
- **Visual Brightness Perception**: Sees everything visibly brighter <-> Sees the real world <-> Sees everything as dark.
- **Imagination**: Concrete, externally manifest imagination <-> Normal human imagination <-> Complete lack of imagination.
- **Fear Response**: Charges toward danger (smother the fire) <-> Situational / balanced <-> Flees danger immediately.
- **Spatial Self-Perception**: Perceives self as small / below <-> Balanced middle state <-> Perceives self as tall / above all.

### 3. Choose Aligned vs. Cross-Mixed Layering
- **Aligned Extremes**: One species holds all High poles, one holds all Middle baselines, one holds all Low poles (clean mythic contrast—e.g., the race seeing the darkest world also lacks imagination).
- **Cross-Mixed Extremes**: Mix poles across species so no single race is a flat caricature (e.g., the species with concrete imagination has normal visual perception, while the dark-seeing species has normal imagination).

### 4. Generate & Validate the Matrix
Use `templates/balance-matrix-template.json` or run the bundled generator tool:
```bash
node scripts/cli.js balance --races 3 --mode cross-mixed --axes visual_brightness,imagination,fear_response
```

## Handoff
Once the Balance Pattern matrix is locked, pass the cast to `congruent-evolution-loop` to ground each species' internal poles in a physical environment, body plan, and culture—then test the cast with `gunshot-test-validator`.
