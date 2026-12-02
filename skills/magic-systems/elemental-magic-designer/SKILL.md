---
name: elemental-magic-designer
description: Designs consistent elemental magic systems using Aristotle's four elements (hot/cold + dry/wet and the four humors), the Chinese five phases (Wu Xing generating/overcoming cycles), a fifth element (aether/quintessence), and vibes-based categorization. Avoids the microscale chemistry trap and adds a soul/X-factor barrier. Use when the user wants to build elemental magic or resolve edge cases (ice, lightning, plants, blood).
---
# elemental-magic-designer

A guide to building consistent elemental magic systems by combining historical models of natural philosophy with narrative guardrails, without sinking into periodic-table clutter.

## When to Use

- When building a magic system on four elements (Fire, Water, Earth, Air), five phases (Wu Xing), or an original element list
- When deciding which category holds edge concepts such as ice, lightning, plants, shadow, light, sound, or poison
- When solving overpowered (OP) problems such as "Couldn't a plant or water mage just manipulate the blood/cells in an opponent's body and end the fight in one second?"
- When generating an element matrix and interaction cycles with `tools/elemental_matrix_builder.py`

## Steps

### 1. Choose the Base Model (Ground-Up vs. Layered)

First decide whether the elemental system is the physical building block of the universe or a layer of magic placed on top of reality as we know it (details in `references/elemental-models-and-guardrails.md`):

- **Ground-Up:** The universe really is made of these elements and their fusions. Emergent properties born from combining elements replace the periodic table.
- **Layered:** The world runs roughly on real physics/chemistry; elemental magic is a discipline that calls on particular forces of nature.

### 2. Set the Category Architecture

- **Aristotelian 2x2 Model:** Build 4 elements on two axes, Hot/Cold and Dry/Wet (Fire: Hot+Dry, Air: Hot+Wet, Water: Cold+Wet, Earth: Cold+Dry). Optionally map them to seasons, temperaments (the four humors), and medical theory.
- **Chinese Five Phases (Wu Xing) Model:** Turn the **Generating** and **Overcoming** cycles among Fire, Water, Wood, Metal, and Earth into tactical and symbolic relationships.
- **Original Elements + Aether (Quintessence):** Choose elements that carry the story's theme (e.g. Wind, Water, Fire, Stone, Lightning, Life). Add an "Aether / Fifth Essence" (Quintessence) wildcard for spirit, space, energy, or a lead character's special power that fits no existing box.

### 3. Lock Edge Cases by Vibes

- Do not descend into real chemistry (proton counts, molecules, cell walls). A thing's element is set by its "looks like and feels like" category (vibes-based taxonomy).
- Is ice separate from water? Is lightning part of fire or of the storm? Do plants sit between earth and water, or in a "Life" domain of their own? Fix these boundaries from page one and never break them arbitrarily later.

### 4. Set the Microscale Stopping Rule (Know When to Stop)

- Forbid going down to molecular chemistry or subatomic particles.
- When two elements combine into something entirely different, gracefully wave it through as "new properties of the combination" (compare sodium + chlorine = salt). This is microscale handwaving.

### 5. Add a Soul / X-Factor Barrier Against Overpowered Uses

Living bodies contain water, minerals, heat, and electricity. Add a structural shield so that every mage duel does not become a race to "shut down the other person's brain/blood in one second":

- **Soul Barrier (Soul Resistance):** The bodies of complex beings with souls resist outside elemental interference; mages have to throw an honest fireball.
- **Exception / Healing Mechanism:** A wound opens a temporary breach in the soul shield. Healing magic can therefore work, but a ruthless enemy can slip in through the same breach.

## Gotchas

- **The Alchemist's Rabbit Hole:** Trying to apply real chemistry and vibes-based elements strictly at the same time collapses the system. Announce up front where you stop.
- **Name Collision:** Saying "Earth" on another planet can confuse readers; use "Stone" or a local term when needed.
