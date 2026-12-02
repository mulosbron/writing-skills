---
name: religion-sociology-builder
description: Build grounded, science-adjacent fictional religions from ecology, funerary practices, core philosophies, laws, and political institutions. Use when the user asks to design a fantasy religion, create religious laws or virtues and sins, connect environment and death rituals to beliefs, compare monotheistic/polytheistic/non-theistic societies, or define church-state relations.
---
# Religion Sociology Builder

A sociological design guide to building fictional religions with high internal consistency, born of ecology, death ritual, and social psychology.

## When to Use

- When the user wants to design a believable religion, moral system, or religious law for a culture
- When designing how geography and death/funeral practices shape a belief system
- When modeling the effect of monotheism, polytheism, and non-theistic philosophies on empires and conflicts
- When the relation of religious institutions to the state (theocracy, soft power, folk belief) must be set

## Steps

### 1. Start with Death and Corpse Ecology

The first basic question of mortal beings is "What happens to us when we die?" Choose one of three basic corpse strategies by the culture's environment (`references/funerary-ecology-guide.md`):

- **Destruction (Cremation):** In ecosystems with a high threat of parasites, epidemics, or the dead rising (e.g. rainforests), fire/burning becomes sacred and purifying; necromancy counts as the greatest sin.
- **Recycling:** In climates of extreme resource scarcity (e.g. subarctic), returning the dead to nature or the community becomes sacred (keeping the ancestral spirit alive within, ritual consumption/feast).
- **Preservation (Burial):** In cultures expecting physical resurrection or a celestial return, mummification, monumental tombs, and protecting the body become the highest religious duty.

### 2. Derive Religious Philosophy, Virtues, Sins, and Law

- **Intuitive Philosophy:** Basic cross-cultural beliefs that need no teaching (afterlife, miracles, spirits). Forms the core of early religions.
- **Reflective Philosophy:** Abstract concepts that must be taught (karma, divine providence, the cosmic path). Added on top of the intuitive core as civilization develops.
- **Myth -> Morality -> Law Chain:** For each virtue (positive command) and sin (negative ban), write a short founding myth that teaches it. What matters is not whether the myth is historically true but that the moral meaning it carries lives on. Then tie these principles to laws (as in the Code of Hammurabi).

### 3. Set the Type of Theism and Social Tendencies

Choose the religion's theism structure from the `references/philosophy-and-theism-matrix.md` table and apply its social consequences:

- **Monotheistic:** High order and behavior control, fast spread in empires through uniform values, but prone to the concept of heresy, sectarian wars, and high militarization.
- **Polytheistic:** Individual freedom and diversity, more tolerance for outside faiths, but political rivalry between temples and difficulty holding large empires together with a single ideology.
- **Non-Theistic (Godless Philosophy):** Self-control, morality from within, nonviolence, and high tolerance; without imperial support, a tendency to withdraw to isolated geographies to survive militarized religions.

### 4. Lock the Institutional Structure and Level of Divine Involvement

- **Worship Institution:** Theocratic (state=church, tension of abuse of power), Formal (outside the state but with soft power through lobbying/wealth/knightly orders), or Informal (scattered shamans, oracles, belief changing by word of mouth over centuries).
- **Divine Involvement:** Direct (gods in the field, risk management needed), Indirect (miracles and oracles, the most balanced model), or Subtle/None (real "faith" emerges only when it cannot be proven).

### 5. Produce Output with the Tool and Template

- To produce a structured religion file, run the `scripts/religion_builder.py` script:
  `python3 scripts/religion_builder.py --environment subarctic --corpse recycle --theism non-theistic --worship informal --involvement subtle`
- For a full text file, use the `assets/religion-dossier-template.md` template.

## Gotchas

- **Do not give the people the truth the author knows:** That gods really exist in the universe does not mean people know them correctly. If the gods do not show themselves openly, religions drift from the real cosmology.
- **Do not assign militarization and tolerance at random:** Keep the cause-effect relation among theism type, institutional structure, and geographic isolation.
