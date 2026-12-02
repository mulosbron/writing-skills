---
name: urban-legend-forger
description: Craft grounded regional urban legends, cryptids, cautionary tales, and positive local myths that reveal a town's history, geography, taboos, and prejudices. Use when the user wants to add street-level folklore to a fantasy or modern world, create a cryptid, design local ghost stories, or simulate how a myth mutates across cultures.
---
# Urban Legend Forger

A design guide to producing local urban legends, cryptids, and folk tales that stay in the shadow of great creation myths but turn a town into a place that truly lives.

## When to Use

- When the user wants local legends that add depth to a town, forest, lake, or abandoned place in their world
- When designing cryptids or cautionary tales that stay believable even in a magical universe
- When designing how a legend mutates as it passes into another culture or a new religion
- When positive, hopeful local myths should be added, not only dark horror stories

## Steps

### 1. Apply the Minimally Counterintuitive Principle

Great mythologies require belief in a complex cosmology; urban legends work with **a small leap of belief** (`references/folklore-mechanics.md`).

- Keep the story **vague and flexible** instead of "definitely supernatural": "children lost in the forest," "an unseen creature under the water," or "unexplained events in an abandoned asylum."
- Leave an **unfalsifiable gap** that plays on the human instinct to look into a mirror in the dark and on confirmation bias.

### 2. Tie It to Physical Geography and Abandoned Places

Use the list in `references/cryptid-and-site-tables.md` to anchor the legend to a concrete place:

- **Unmapped Nature:** Deep forests, lakes whose depths are unknown, misty marshes, waterfalls where refracted light makes strange shadows.
- **Human-Made Remains:** Closed asylums, old military bases, battlefields, empty shops, and basements.
- **Cryptid Form:** Use uncanny/broken versions of animals locals know (a six-eyed deer, malformed antlers) or local religious associations (hooves, goat horns).

### 3. The Historical Lens: Prejudices, Taboos, and a Kernel of Real Events

Every strong urban legend is the history a community tells itself:

- **Kernel of Real Events:** Choose a real but hard-to-speak-of trauma such as a murder, epidemic, human trafficking, state violence, or famine.
- **Taboo and Moral Frame:** Whom does the legend blame, whom does it show as victim? (E.g. a cook who broke the hospitality taboo, excluded minorities, neglected patients.)
- **Positive Balance:** To reflect whether the town sees itself as safe or in danger, add **positive legends** beside the horror stories (a ghost that guides a lost child, a seal-spirit that helps sailors, healing lake stones).

### 4. Design the Cultural Mutation and Belief Cycle

- **Cross-Border Mutation:** How does a legend change shape when carried to another region (e.g. Bloody Mary -> Hanako-san) or when a new religion spreads (Celtic fairies forced into a devil/angel binary)?
- **Evolution of Use:** Did a story that began as a serious warning turn into a children's game or a dare generations later?
- **Self-Feeding Cycle:** When a real event happens in a place believed dangerous, people count it as "proof" of the legend.

### 5. Small-Town Exercise and Generator

- For quick generation and mutation simulation, run `scripts/legend_forger.py`:
  `python3 scripts/legend_forger.py --tone dark --setting forest --mutate-to "colonizing-religion"`
- For detailed work, use the `assets/urban-legend-worksheet.md` template.

## Gotchas

- **Do not explain everything:** If you fully clarify the "real monster" behind the legend, it stops being an urban legend and becomes an ordinary monster stat block. Keep the ambiguity.
- **Do not produce only fear:** A town with only horror stories makes the world one-dimensional; add at least 1 positive or protective local myth for every 2-3 dark legends.
- **Do not assume a magical world has no legends:** Even in worlds where dragons are real, human psychology, taboo, and uncertainty work the same way; urban legends still exist.
