---
name: worldbuilding-iceberg-architect
description: "Builds efficient worlds in service of story (3 pillars: Setting-Character-Plot) with physical and cultural checklists, the Hollow Iceberg method, a cure for Worldbuilder's Disease, original/classic fantasy race choices, and Tolkien's Escape & Recovery (re-enchantment) principles. Use when the user wants to plan worldbuilding, write a world bible, or get unstuck while building a world."
---
# worldbuilding-iceberg-architect

A guide to building worlds with a strong sense of depth that directly feed character decisions and plot, without falling into the endless-encyclopedia trap (Worldbuilder's Disease).

## When to Use

- When preparing a World Bible for a new novel, game, or story universe
- When solving the problem of drowning in excess worldbuilding detail and being unable to start writing (Worldbuilder's Disease)
- When designing original races instead of classic Tolkien races (elf, dwarf, dragon), or reinterpreting classic ones
- When building an atmosphere that awakens "re-enchantment" and Tolkien's "Recovery" in the reader against the disenchantment of the modern world

## Steps

### 1. Collide the Three Pillars (Setting - Character - Plot)

A good novel usually comes from the collision of several ideas rather than one (e.g. the setting idea "What if the Dark Lord won?" + the plot idea "a heist story"):

- If an idea does not work alone, "throw it in the wood chipper": break it into parts and rebuild it to serve the character roles of the new story.
- Adapt "write what you know" to fantasy: carry the fields you are passionate about, curious about, or expert in (economics, food culture, history of religions, law, etc.) into your world.

### 2. Choose Only 2-3 Focus Areas from Physical, Cultural, and Magic

Use the lists in `references/physical-cultural-checklists.md` to divide the world into two main columns:

- **Physical Setting (would exist without intelligent beings):** Topography, climate/weather, geology, flora/fauna, food chain, biomes, adaptations, natural disasters, astronomy/planetary rotation, diseases.
- **Cultural Setting (what intelligent beings produce):** Technology level and differences between cultures, religion, food lore, social taboos and etiquette, law/government, language/dialect, gender/class roles, customs, education, fashion, architectural materials, festivals.

**Critical Rule:** Do not write it all at once like 10 doctoral theses. Deepen only **2 or 3 pillars** that directly affect the story's conflict and the characters' decisions (Sanderson's Third Law: 3 deep religions branching from one root instead of 50 shallow religions).

### 3. Apply the Hollow Iceberg Method

Work like a stage magician: instead of building the whole underwater part of the iceberg, build a **Hollow Iceberg** that readers trust is "full underneath" when they look at the water:

- Research the 2-3 areas critical to the story in real depth and execute them flawlessly.
- In the remaining areas (e.g. FTL travel, dragon flight physics, the history of a distant empire), lean on assumptions the reader knows or leave one-sentence hooks for later books.
- **A Deadline Against Worldbuilder's Disease:** Put a hard time budget on worldbuilding. If a detail is missing while writing, design it immediately if it is vital to the story; otherwise leave `[PLACEHOLDER]` and keep writing.

### 4. Decide on Fantasy Races and Human Focus

Choose according to `references/recovery-and-races-guide.md`:

- Using elves/dwarves is not forbidden ("write what you love"); but if you want to leave cliche behind, build a human-centered world or design original beings (Seon/Spren style) with **passions and relatable human sides** even though they look wholly alien.

### 5. Re-enchant Through Escape & Recovery

Apply the principle from Tolkien's *On Fairy-Stories*:

- **Escape:** Do not merely produce a nostalgic medieval postcard (even in the 1300s people longed for a more magical past).
- **Recovery:** Make the ordinary materials of the Primary World (tree, stone, wine, bread, human feeling, grief, courage) magical again with fresh eyes. When the reader closes the book, let them look at the real world with new wonder.

### 6. Run the World Bible and the Planner

Fill in the `assets/world-bible-template.md` template, or check scope with `python3 tools/hollow_iceberg_planner.py --input examples/sample_world_config.json`.

## Gotchas

- **Sunk-Cost Info-Dump:** Do not force linguistics or cosmology notes you worked hard on but the story does not use into the text (e.g. 5 constructed languages in a single-city murder mystery).
- **World Ahead of Plot:** If a world element slows the flow of the story, split it, dissolve it into the character's feeling in the scene, or cut it.
