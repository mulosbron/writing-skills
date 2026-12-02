---
name: congruent-evolution-loop
description: Apply the Maze Metaphor (constraints that drive cause-and-effect) and the 4-stage Congruent Evolution Loop (Environment -> Internal -> External/Culture -> Environment) to turn abstract species traits into believable, interlocking worlds. Use when grounding species in geography, deriving anatomy/culture from psychology, or fixing arbitrary worldbuilding.
version: 1.0.0
tags:
  - worldbuilding
  - storytelling
  - ecology
  - culture-design
---

# Congruent Evolution Loop

## Purpose
Worldbuilding is like building a **maze**. You do not build a perfect maze by drawing the solution path—you build it by placing **walls (constraints)** until only one path naturally solves it.

On an open grid, the author has to invent every question and every answer arbitrarily, so the world feels fake. When you establish constraints—*guns are dangerous*, *soft sand demands heavy purposeful movement*, *living on a mountain makes everything below look small*—the dominoes fall on their own and **cause drives effect**.

## When to Use This Skill
- Turning a Balance Pattern matrix into concrete biomes, physical bodies, and cultures.
- Resolving "Why do they look/act like this?" gaps in a story bible.
- Building interlocking inter-species politics (e.g., oppression, protection, ritual disguise) from geography + psychology.

## The 4-Stage Congruent Loop ("Around and Around")

Traits never exist independently. If you already have a vivid visual or cultural hook, you may start there—otherwise, always run this loop:

1. **Environment First (Place Shapes Perception)**
   - Place each species in a distinct physical zone (e.g., soft sandy shore, firm wooded hills, rocky high mountains).
   - Ask how the horizon, footing, elevation, and resources alter *how one perceives the world* before even adding magic or biology.
2. **Environment -> Internal Traits**
   - Toy with internal traits and see how they interact with the location (e.g., shore dwellers looking up at hills and mountains embed a sense of being "small" into their DNA; hill dwellers between valley and peak develop acute moral self-awareness; mountain dwellers feel godlike and detached).
3. **Internal + Environment -> External Anatomy & Culture**
   - Derive physical form and cultural adaptation from the friction between internal wiring and terrain:
     - *Counter-intuitive congruence*: Shore dwellers feel small, yet moving through loose sand requires massive strength -> physically the largest race.
     - *Resource congruence*: Hill dwellers live among abundant low-hanging huge trees -> no need for long arms -> physically the smallest, yet their fear-charge instinct + moral choice makes them disciplined warrior-protectors.
     - *Compensatory culture*: Mountain dwellers pretend to be gods to claim harvests -> they wear stilts/extensions, godly masks, long silk trains, and pound booming drums to disguise their true height.
4. **Loop Back to Environment & Inter-Species Friction**
   - Re-tweak the map and movement corridors based on the cultures you just created (e.g., mountain parades march down to the sea but stick to the valleys to avoid the stubborn hill-top protectors).

## Worked Example & Automated Check
- Inspect `examples/shore-hill-mountain-case-study.json` for the complete canonical worked example.
- Consult `references/maze-constraints-guide.md` for constraint-building patterns.
- Validate causal links programmatically:
  ```bash
  node scripts/cli.js check-loop <path-to-cast.json>
  ```
