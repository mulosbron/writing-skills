---
name: mythic-liturgy-crafter
description: Transform dry deity lists into atmospheric, poetic mythology with in-world chants, proverbs, visual mask motifs, everyday oaths/idioms, and concise table-ready player handouts. Use when a pantheon feels like a bland checklist, or when the user asks for prayers, religious chants, proverbs, fantasy curses/idioms, visual deity prompts, or player handouts.
---
# Mythic Liturgy Crafter

Turns dry "name + domain" lists into living mythology through poetic texts, in-world chants, mask/image motifs, everyday oaths, and short documents players will actually read.

## When to Use

- When a pantheon feels like a soulless checklist of "Fire God, Water God"
- When the user wants temple chants, priestly prayers, religious proverbs, drinking songs, or everyday curse/oath patterns
- When unusual visual motifs (masks, veiled forms, symbols) are needed for a god
- When preparing atmospheric 1-page player handouts instead of a 10-page lore document for tabletop RPG players

## Steps

### 1. Move from Checklist to Emotional Truth

Mythology expresses not only "god of what" but **a beautiful or bitter truth about the world** (`references/poetic-myth-prompts.md`):

- Set a 1-sentence **emotional/philosophical truth** for each god (e.g. "If you turn your life into checklists alone, you miss the real fire" or "Being afraid does not give you the right to kill").
- Present this truth not as a direct sermon but as a parable, riddle, or poetic fragment.

### 2. Do Visual Motif and Mask Work

- To escape the plain "human in shining armor" cliche, use the d6/d12 tables in `references/poetic-myth-prompts.md` (e.g. a mystic mask hidden behind a reasonable face, a spidery mysterious silhouette under veils, a giant goat with an old woman's face).
- The visual motif should tell at a glance how the god is *felt* by people (fear, mercy, indifference).

### 3. Produce In-World Texts and Everyday Language

Build 3 layers of voice following `references/liturgy-and-idioms-guide.md`:

1. **Temple Chant / Lament (Lord Dunsany Style):** A rhythmic 4-8 line text that shows the priests' attitude to the people and to death rather than to the god (e.g. "The god does not hear, so bring offerings to the priests that they may cry louder").
2. **Folk Proverb or Drinking Song:** The mocking or sincere folk culture of villagers, sailors, or soldiers about that god.
3. **Everyday Idioms, Oaths, and Curses:** Short expressions that instantly give NPC dialogue a sense of the world (e.g. "Saints be damned", "By the Gray", "Which of the nine shadows is this?").

### 4. Prepare a Short Player Handout

- Do not give players a history book; use the `assets/player-handout-template.md` template to give 1 page of poetic fragments, 3 everyday oaths, and 1 short prayer the character (especially a Cleric/Paladin/Warlock) can use directly at the table.

### 5. Run the Dice and Text Generator

- Use `scripts/liturgy_roller.py` to generate quick visual motifs, poetic seeds, chant skeletons, and idioms:
  `python3 scripts/liturgy_roller.py --deity "Mung" --role death --count 3 --format markdown`

## Gotchas

- **Do not write long lore documents:** Tabletop players do not read a 5-page creation history; a striking 6-line chant gives more role-play material than a 5-page encyclopedia entry.
- **Do not limit yourself to an over-serious tone:** Not every religion consists of solemn hymns; some gods are best told through bawdy verses, tavern songs, or slang oaths.
