---
name: scene-grounding-pov-craft
description: Weaves worldbuilding into scenes without info-dumps using the Pyramid of Abstraction, Dan Wells's one-high-detail rule, a 3-method naming system, and a POV & Tense matrix. Use when the user wants to ground a scene, generate names, choose POV/tense, or build an unreliable narrator.
---
# scene-grounding-pov-craft

A craft guide to conveying worldbuilding and magic rules through concrete sensory scenes, consistent naming, and the right choice of point of view and tense, without turning them into encyclopedia entries.

## When to Use

- When a scene falls into "white room syndrome" (placeless dialogue or interior monologue)
- When info-dumping becomes a problem while explaining magic or history
- When generating culturally and phonetically consistent names for characters, cities, countries, or magic terms
- When choosing first person, second person, third limited, true omniscient, or storyteller omniscient POV and past/present tense for a story

## Steps

### 1. Ground the Scene on the Pyramid of Abstraction

In fantasy the universe itself is already abstract; when navel-gazing or magic theory is added on top, the reader drops out of the scene (see `references/naming-and-grounding-guide.md`):

- **Drop a Concrete Anchor:** "Dog" is abstract (everyone pictures a different dog); "a small wet poodle shivering and whimpering in a narrow street in the rain" is concrete.
- **Use Multiple Senses:** Not only sight; nail the scene down with sensory details such as sand between the teeth, heat burning the skin, the glitter of spice in the air.
- **Earn Your Abstraction:** First bring the reader into the place with a concrete scene anchor, then climb to the character's thought or the magic rule; anchor long dialogue at the beginning, with small action beats in the middle, and again in the scene at the end.
- **Metaphor Warning:** Be careful with metaphors such as "she flew across the room" in the opening of a fantasy novel; the reader may think the character can actually fly.

### 2. Apply Dan Wells's One-High-Detail Rule

Do not describe a room or city as a 10-sentence inventory. Give 1-3 razor-sharp details (e.g. bullet holes in the windshield, a flickering fluorescent, a broken ceiling fan); the reader's mind will fill in the dust, the creaking door, and the poverty of the neighborhood on its own.

### 3. Build a Naming System with One of Three Methods

- **Method 1 - Atlas and a Specific Cultural Reference:** Instead of forcing a whole continent into one mold, choose a particular historical period or region (e.g. a specific dynasty rather than generic "Asia"). Respect cultural sensitivities and always search the words you create to check whether they are slang/insults in another language.
- **Method 2 - A Basic Linguistic Rule:** Restrict a language's sound inventory or choose a distinctive feature (e.g. the logic of Hawaiian, which produces long words because it has few vowels/consonants).
- **Method 3 - Linguistic Trick:** Use symmetric/palindromic sacred names, repeated initial consonants, or particular suffixes. (For automatic generation use `tools/fantasy_name_generator.py`.)

### 4. Choose Point of View (POV) and Tense

Choose the fitting technique with the `references/pov-tense-matrix.md` table and the `tools/pov_tense_advisor.py` tool:

- **Third Limited + Past Tense:** The standard for adult fantasy/SF and large casts (3+ POVs). Blends different character voices under one harmonious narrative.
- **Intimate First + Present/Past Tense:** In stories with 1-2 POVs (especially YA) it gives high intimacy and an **info-dump cheat code** (a humorous/distinctive narrator voice makes the info-dump entertaining).
- **After-the-Fact First or Epistolary:** Gives away that the character survives to the end of the story; but excellent for building an **unreliable narrator**.
- **True Omniscient:** Built on suspense rather than mystery; critical information is not withheld from the reader (e.g. Dune).
- **Storyteller Omniscient:** There is a distinct voice that gathers and tells the story afterward (e.g. The Hobbit, Tress).
- **Second Person or Future Tense:** Experimental; use only with a deliberate stylistic or structural purpose (e.g. The Fifth Season).

### 5. Overlap Scenes to Avoid the Info-Dump

Encyclopedia entry < Explanation by dialogue < Training scene < **High-tension action + training combined** (e.g. learning magic not in a classroom but as a "baptism by fire" during a heist patrolled by guards).

## Gotchas

- **The Cheat Feeling in Third Limited:** While inside a character's head, hiding the plan they know ("I can't think about that now, I have to focus") can feel like cheating; signal an unreliable narrator with a contradiction between words and deeds (e.g. Mat Cauthon).
- **Multiple First-Person Confusion:** With more than 2 first-person POVs everyone is "I," so the reader loses track of whose head they are in.
