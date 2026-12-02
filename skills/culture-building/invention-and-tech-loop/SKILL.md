---
name: invention-and-tech-loop
description: Designs social, political, and economic transformations with the 7-Step Invention and Institution Loop, which keeps inventions, technologies, and practical magic in fictional worlds from being mere ornament. Use when the user introduces a technology or magical tool and wants its consequences, or wants to test whether an invention is decoration.
---

# 7-Step Invention and Institution Loop (Invention & Tech Loop)

Every invention that lasted in history (heavy iron plow, stirrup, printing press, Dutch drainage windmill) passes through a causality loop and transforms society from within. Run this skill **forward** (deriving an invention from a problem) or **backward** (testing whether an existing invention is decoration); case studies: `references/seven-step-loop.md`.

## The 7-Step Loop

### Step 1: The Problem
- Invention starts with a problem. *What exactly was going wrong* before it?
- If you already have an invention, walk backward; if you cannot find a concrete problem, that invention is only **decoration**. Build the problem first.

### Step 2: The Candidates
- List every possible solution, including the boring ones.
- Ask which resource each candidate needs *on the spot* (soil, tide, human/horse power, uninterrupted wind, local magic).
- The world chooses the solution whose **cost the geography where the problem lives can pay**.
- *World Enrichment*: Solutions not chosen remain in history as half-finished dikes or legends of "the year a thousand horses were imported."

### Step 3: The First One That Works
- The first working prototype is born where the problem and the cheapest/most abundant resource meet.
- It must be **clumsy, local, and flawed** (e.g. the first mill that lifts only 1.5 meters of water and stops when the wind stops; or local magic that can be applied to only 20 plowshares a year).
- A first invention that is flawless and works everywhere is not believable.

### Step 4: Spread and Birth of an Institution (What It Takes to Spread)
Making the first is one thing, building a second somewhere else is another. 3 things are needed:
1. **Supply Chain**: Where does the material come from at a reasonable price? (Timber from Norway/the Baltic to treeless Holland.)
2. **Masters / Training**: Who besides the inventor knows how to make/teach it? (Millwright guild, blacksmiths vs hedge witches.)
3. **Buyer / Financier -> NEW INSTITUTION**:
   - If one rich person can pay -> the **Patron and Workshop** model is born.
   - If everyone must pay together -> a **Board / Committee** is born (e.g. Dutch *Waterschap* / Water Board -> 600 years of negotiation -> *Polder Model* political culture).
   - **Critical Output**: The invention produces a society's political/institutional form by itself.

### Step 5: Who Carries the Knowledge
- Knowledge does not fly on its own; someone who already has a reason to travel carries it (a transferred engineer, an expelled craftsman, a spy, an apprentice who marries into another valley, a scholar who writes a book).
- When this step breaks, an invention stays stuck in one place for centuries. The carrier's reason for leaving is a **story**; the path they take is the **diffusion route** on the map.

### Step 6: Friction (Where It Sticks)
- Take the invention to a neighboring culture and ask: **"Who makes a living from the old order this invention replaces?"**
- Causes of friction: material that was cheap at home is expensive there, established expertise, interest groups profiting from the old order (e.g. fen dwellers burning mills in England; the iron town declaring the enchanted plow "sin/fraud" and imposing an embargo).
- **Solution**: Usually it is not the machine but the **political/legal agreement around the machine** that gets fixed (parliamentary law, tax, guild monopoly, war, smuggling, reform).

### Step 7: What Changes (-> New Loop)
- Every invention creates a **new problem** while solving one (drained peat sinks faster -> a staircase of 3-4 mills is needed -> peat is dug for fuel -> giant lakes form -> a steam pump is needed; or the enchanted plow puts blacksmiths out of work -> no one is left in the village to mend a cart wheel -> the iron town turns to weapons).
- How did the invention change how people think? (E.g. maintaining a tool by magic instead of paying to replace it.)
- **Magic Rule**: Magic that removes a constraint entirely is boring; magic that *shifts the constraint onto another group's back* produces story and culture.

## Related Tools and Scripts
- `scripts/invention_loop_builder.py`: Produces a forward or reverse 7-step invention loop and extracts friction/institution outputs.
- `templates/invention_worksheet.md`: Blank worksheet.
