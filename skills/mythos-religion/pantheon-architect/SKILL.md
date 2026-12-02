---
name: pantheon-architect
description: Design balanced, playable, and non-bloated fantasy pantheons, divine hierarchies, and deity aspects for TTRPGs and fiction. Use when the user asks to create a pantheon, design gods for a D&D or RPG setting, map cleric domains, structure divine tiers, avoid pantheon bloat, or build multi-faceted deities interpreted differently by cultures.
---
# Pantheon Architect

A structured architectural guide to designing consistent fantasy pantheons that avoid bloat, are playable at the table, and can generate cultural conflict.

## When to Use

- When the user wants to build a pantheon from scratch for a fantasy world or D&D/TTRPG campaign
- When an existing pantheon suffers from "too many gods, players cannot keep track"
- When a single pantheon must be interpreted differently by different races or sects
- When all RPG cleric domains must be covered in a balanced way with few gods

## Steps

### 1. Choose the Structural Model (Anti-Bloat Decision)

Choose one of four proven architectures by world scale. See `references/architecture-models.md` for a detailed comparison.

1. **3-6-9 Pyramid Model (Layered Light-to-Dark Gradient):**
   - **3 High Gods (Luminary / S-Tier):** Main cosmic domains such as Nature, Spirit/Mystery, and Mind/Civilization.
   - **6 Demigods / Saints (Gray Zone):** 2 saints tied to each high god; they represent the emotions and drives of humans/sapient beings (opposing masculine/feminine archetype pairs).
   - **9 Demons / Shadows (Shroud):** 3 demons tied to each high god; they represent corruption (sickness of body, madness of mind, rot of soul) and dark drives.
2. **Few Gods + High Power (Dichotomy + Aspects):**
   - Design 2, at most 3, cosmic gods (e.g. Sun/Creation vs. Moon/Change).
   - Give each god 3 **aspects (epithets)** to cover all 14 RPG domains with thematic unity (e.g. Sunrise, Zenith, Sunset / Crescent, Full Moon, Waning Moon).
3. **Many Gods + Low Power (Animist Kami Model):**
   - Instead of gods of abstract concepts, build local spirits/gods of a particular tree, mountain, village, or sword.
   - Local gods' power is limited to their own domain; it is natural that they cannot intervene in distant crises, and they can interact directly with players.
4. **One God (Monotheist Variations):**
   - Give a single creator god a distinct focus/eccentricity, or make it a founder who rose from mortality to godhood (ascended mortal), or the sole god of that region only among the gods of other lands.

### 2. Add the Diamond Facet (Multi-Faceted Perception) Mechanic

Instead of producing 50 separate gods for different races, design the same high god like a **diamond** seen from different angles.

- Assign each high god 4 worshippable faces (aspects): 2 humanoid/cultural faces (given different social traits), 1 giant monstrous/cosmic face, 1 genderless and bodiless **symbol/cipher** face.
- Different cultures or sects take different faces of the same god as "real," producing natural religious conflict.

### 3. Verify Domains and Gaps

- For RPGs, use the `references/domain-coverage-matrix.md` table to check that domains such as life, light, nature, order, war, grave, death, arcana, knowledge, tempest, trickery, and twilight are distributed without overlap.
- Give each tier a distinct title and an atmospheric epithet.

### 4. Use the Template and Generator

- For a quick draft and JSON/Markdown output, run `scripts/pantheon_generator.py`:
  `python3 scripts/pantheon_generator.py --model pyramid-369 --format markdown`
- For manual editing, fill in the `assets/pantheon-template.md` template.

## Gotchas

- **Do not produce twin gods with the same domain:** Adding more than one sea, night, or sun god creates player confusion and lore bloat.
- **Do not build race-based copy pantheons:** Instead of separate full pantheons for elves and dwarves, use different cultural interpretations of the same cosmic beings.
- **Do not leave only a list of names and domains:** Give each god 1-2 oaths/idioms people use in everyday speech (e.g. "Saints be damned", "By the Nine Shadows") and a limit on intervention.
