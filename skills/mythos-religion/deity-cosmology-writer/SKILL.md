---
name: deity-cosmology-writer
description: Define what gods are, design deity ontologies, power tiers, god-death rules, and eliminate plot contrivances around divine non-intervention. Use when the user asks how to write gods in fiction or RPGs, classify divine power levels, decide what happens when a god dies, solve why gods do not fix the plot, or audit a pantheon for narrative flaws.
---
# Deity Cosmology Writer

A cosmology guide to designing the ontological nature of gods, their power limits, death rules, and dramatic function in the story without falling into plot contrivance.

## When to Use

- When the user wants to solve "What exactly are gods in my universe, and how do they work?"
- When fixing the plot contrivance "Why don't the other 700 gods help while the evil wizard destroys the world?"
- When writing rules for gods dying, losing power, or changing with mortal belief
- When a pantheon must be audited for story and game balance

## Steps

### 1. Choose the Deity Ontology

Set the basic model of existence for the gods in your universe (`references/deity-archetypes-and-death.md`):

1. **Originators:** Vast ancient beings who founded the universe or whose bodies became the world. Usually asleep, dead, or too large; their awakening causes cosmic catastrophe.
2. **Cosmic Horror (Eldritch Indifference):** Beings the human mind cannot grasp, who bend the laws of physics. The best case is their indifference; the worst is drawing their attention.
3. **Nature and Animism:** Gods who are the spirits of forests, rivers, and storms and do not center humanity. They answer ruthlessly when humanity crosses the line.
4. **Belief-Sustained / Living Stories (Tinkerbell):** Conceptual beings shaped by mortal belief and perception. If worshippers begin to fear, the god evolves into a terrible form; it cannot leave its domain anchor.
5. **Superhero Gods:** Powerful but cosmically limited, personality-driven gods. Usually balanced by deliberate power restriction (weapon-bound power, exile, divine barrier).

### 2. Set the Power Tier and Story Role

- **Power Tiers:** Demigod / Quasi-Deity -> Lesser Deity (thousands of worshippers) -> Intermediate Deity (the best-balanced tier for play) -> Greater Deity (millions of worshippers, incomprehensible scale) -> Dead Powers (god corpses drifting on the Astral Plane, or the forgotten).
- **Story Role:** Structural support, main antagonist, chess player (manipulator), conditional ally, or distant/hypothetical background.

### 3. Design the Non-Intervention Rule

To prevent plot contrivance, choose why the gods do not solve every problem in one move from `references/non-intervention-playbook.md`:

- **Destructiveness Limit:** Their true forms vaporize the mortal world; they can channel power only in small doses through clerics/champions.
- **Cosmic Barrier / Arbiter:** Another higher being (e.g. a Horizon God) or an ancient pact blocks direct contact.
- **Domain Anchor:** A god can be present only where its city, mountain, or concept is active.
- **Cold War Balance:** One god's direct descent triggers rival gods to descend too, starting the apocalypse.

### 4. Define the God-Death Rule

What happens when a god dies or loses its believers? Choose a clear rule:

- Another god or lower-tier being inherits the title (e.g. the Primus / Modron hierarchy).
- The god is reduced to a fairy, a jinn, or a small spirit driven underground (a historical transformation of mythology).
- The concept it represents is erased from the world or corrupted.
- Its body becomes an island on the Astral Plane with cities built on it.

### 5. Run the Audit Tool

Use `scripts/contrivance_auditor.py` to audit an existing pantheon JSON file for bloat, domain overlap, and non-intervention gaps:
`python3 scripts/contrivance_auditor.py --input path/to/pantheon.json`

## Gotchas

- **Why do millions worship an evil god?** Purely "evil" gods are not worshipped out of mere sadism; add realistic motives such as fear, appeasement (e.g. sailors paying tribute to a storm goddess so as not to sink), or a promise to numb pain.
- **Inconsistent death rules:** Make clear from the start whether gods can die; do not say "they cannot die" and also leave god corpses in the world (unless it is a deliberate cosmic mystery).
