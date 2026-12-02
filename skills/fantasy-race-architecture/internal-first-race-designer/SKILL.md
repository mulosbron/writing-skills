---
name: internal-first-race-designer
description: Design original fantasy or sci-fi races by starting from unseen internal characteristics (sensory perception, imagination, time/lifespan, fear response, instincts) rather than superficial visual checkboxes ("people in costumes"). Use when a writer wants to create memorable non-human species, avoid Tolkien cloning, or deepen flat species concepts for a story bible.
version: 1.0.0
tags:
  - worldbuilding
  - storytelling
  - creative-writing
  - story-bible
  - species-design
---

# Internal-First Race Designer

## Purpose
Prevent the **"People in Costumes"** trap. Adding pointy ears, wings, horns, or blue skin differentiates species on sight, but visual checkboxes are finite and quickly collapse into audience shortcuts (pointy ears = elves, horns = Zabrak, blue skin = Na'vi). Worse, external appearance tells a reader nothing about motivation or behavior under pressure.

True fantasy races feel alien yet relatable when **being alive means something fundamentally different** for them—something a human could never become simply by putting on a costume or adopting a culture.

## When to Use This Skill
- Creating a brand-new sentient species for a novel, tabletop RPG, or game narrative.
- Auditing an existing species draft that feels like "humans with funny hats" or reskinned elves/dwarves/orcs.
- Translating abstract internal traits into physical posture, movement cadence, and story-bible entries.

## Core Workflow

### Step 1: Audit for Superficial Borrowing & Visual Checkboxes
Before inventing new traits, inspect the user's draft against `references/anti-costume-checklist.md`.
- Identify traits that are purely cosmetic (skin color, ear shape, hair color, extra appendages) with no internal or ecological cause.
- Check the **Uncanny Valley Balance**: readers still want to recognize consciousness and sentience. Avoid checking *every* visual box at once until nothing relatable remains; anchor familiarity in recognizable emotions or goals while making the *internal mechanism* alien.
- If borrowing from mythic or Tolkien templates, read `references/tolkien-standardization-notes.md` to borrow *structural depth* rather than surface clichés.

### Step 2: Define Non-Transferable Internal Characteristics
Select 3 to 5 unseen internal variables from `references/internal-traits-taxonomy.md` that a human cannot replicate even by living in the same culture:
1. **Sensory Perception**: e.g., seeing further down the color spectrum, perceiving brightness/darkness asymmetrically, or sensing vibration/pressure differently.
2. **Imagination & Mind-Eye Link**: e.g., lacking abstract imagination completely, or projecting imagination as concrete perceived objects around them.
3. **Time, Lifespan & Patience**: e.g., immortal stillness vs. urgent short-lived metabolism.
4. **Instinctive Fear Response**: e.g., fleeing danger, freezing to blend in, or reflexively charging *toward* danger like smothering a fire with a blanket.
5. **Embedded Self-Perception / Moral Framing**: e.g., innate spatial humility vs. elevated detachment vs. acute moral self-awareness.

### Step 3: Derive Posture, Movement, and Physicality from the Internal
Ask: *"How does experiencing the world this way manifest in how they stand, move, and speak?"*
- Elves aren't recognizable only by pointy ears; they are recognizable by **posture and manner of movement**—the outward shadow of their patience, perception, and lifespan.
- Every physical trait must trace back to either an **internal trait** or an **environmental constraint**.

### Step 4: Output a Story-Bible Entry & Run Automated Audit
1. Format the finalized species using `templates/species-bible-entry.md`.
2. If working in a repository with the `writing-skills` JS tools, run the costume risk detector:
   ```bash
   node scripts/cli.js audit-costume <path-to-cast.json>
   ```
   Target a **Costume Risk Score below 35/100** (high internal-to-external causality ratio).

## Guardrails
- **Never** answer "What makes this race unique?" with only a culture (e.g., "they are fire-eaters") or a costume (e.g., "red hair and tails").
- **Always** state at least one thing a human *could never do or feel* even if raised by this species from birth.
- Hand off multi-race casts to `balance-pattern-architect` and environment-to-culture derivation to `congruent-evolution-loop`.
