---
name: gunshot-test-validator
description: Stress-test a cast of fantasy races using the Gunshot Test ("Someone fires a gun. Who stays? Who flees? Who fired it?") to verify that behavior, motivation, and plot twists emerge naturally from internal traits and world constraints. Use before drafting chapters or finalizing a story bible.
version: 1.0.0
tags:
  - worldbuilding
  - story-bible
  - continuity
  - editing
  - validation
---

# Gunshot Test Validator

## Purpose
The ultimate diagnostic for fantasy species design is a single, sharp crisis:

> **"Three races. Someone fires a gun. Who stays? Who flees? And who fired it?"**

If you cannot deduce each species' immediate reflex, second-order cultural response, and likely culprit purely from their **internal wiring + maze constraints**, then your races are still shapes and colors on an open grid.

## When to Use This Skill
- Finalizing a species cast before outlining a novel or campaign.
- Reviewing a scene where non-human characters act identically to humans (or act arbitrarily to serve the plot).
- Auditing story-bible continuity across multiple factions.

## Evaluation Protocol

### Step 1: Establish the Situation's Hard Constraints
Name the physical and social walls of the scene (e.g., *"Guns are lethal"*, *"The ceremony relies on illusion of godhood"*, *"The hill warriors are disguised among the shore folk"*).

### Step 2: Evaluate Every Species on Three Questions
For each species in the cast, trace the dominoes from **Internal Trait -> Cultural Conditioning -> Scene Action**:
1. **Who stays?** (e.g., a race whose fear response drives them *toward* danger, tempered by warrior discipline to protect others.)
2. **Who flees?** (e.g., a race that perceives itself as small and powerless—or a fraudulent "god" race whose fragile disguise collapses when threatened.)
3. **Who fired it?** (Which species had both the cognitive/perceptual capacity, the motive, and the physical/cultural constraint that pushed them to pull the trigger?)

### Step 3: Check for Behavioral Divergence
A passing cast satisfies **three criteria**:
- **Zero Interchangeability**: Swapping two species' labels breaks the scene's logic.
- **Constraint-Driven Surprise**: At least one reaction feels surprising at first glance yet inevitable once you know the internal trait (e.g., charging *toward* a gunshot because fear triggers a "smother the fire" reflex).
- **Narrative Gravity**: The incident immediately generates the next scene without authorial forcing.

### Step 4: Run the Automated Simulator & Generate Report
```bash
node scripts/cli.js gunshot-test <path-to-cast.json> --trigger "Someone fires a gun"
```
Document the final verdict using `templates/gunshot-scenario-report.md`.
