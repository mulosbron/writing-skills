---
name: non-human-ecology-and-life-stages
description: Create genuinely non-human fantasy and sci-fi species by modeling animal kingdom ecological archetypes, life-stage variations (longevity, aging, reproduction, birth order, metamorphosis), altered basic needs (shelter, clothing, food), and proper species-vs-race taxonomy. Use when building grounded species blueprints, avoiding human-subgroup stereotypes, or calculating demographic and behavioral consequences of extreme lifespans.
---

# Non-Human Ecology & Life Stages

Differentiate fantasy and alien peoples from humanity as a whole rather than treating them as cosmetic analogs for human ethnic subgroups. Use three interlocking levers: ecological archetypes, life-stage mechanics, and altered basic needs.

## When to Use

- Designing a sapient species from scratch without falling into human-subgroup caricatures
- Choosing between Minimum, Moderate, and Maximum worldbuilding scope for a species
- Modeling how lifespan, aging curves, reproductive strategies (r vs. K), and metamorphosis reshape psychology and society
- Defining sub-races/ethnicities that diverge naturally via distance, time, and biome pressure

## Core Rule: Species vs. Race Hierarchy

- **Species**: Genetically and biologically distinct peoples (e.g., human, elf, dwarf, alien clade) compared against humanity as a whole.
- **Race / Sub-species**: Regional or ethnic subsets within a species (e.g., savannah vs. northern elves; forest vs. jungle firbolgs) shaped by distance, time, UV exposure, and local biomes.
- Never use a fantasy species as a 1-to-1 replacement for a real-world human ethnic group; it is both creatively dull and risks offensive caricature.

## Technique 1: Animal Kingdom Ecological Archetypes

Model social structure, territory, and warfare on non-human ecological strategies, pushing them far enough that they are not mere human cultural nuances:

| Archetype | Real-World Analog | Settlement & Territory | Social Structure & Combat |
| :--- | :--- | :--- | :--- |
| **Herd** | Deer, antelope, elephants | Nomadic; belonging tied to the group, not land | High sensory attunement to herd cues; agile, mobile defense rather than fixed forts |
| **Den** | Beavers, prairie dogs | Deeply invested in permanent engineered homes | Complex logistics, food stores, terrain mastery, traps, layered defense |
| **Pack Hunter** | Wolves, hyenas | Nomadic or settled territory | Hierarchical (alpha/pack), honor codes, dispersed non-alpha wandering/mercenary castes |
| **Solitary Hunter** | Leopards, bears, dragons | No cities; rare gatherings for mating/trade | Highly ritualized friend-or-foe customs; vulnerable to social species defeating them one-by-one |

For carnivores (pack or solitary), also choose **Ambush** (patience, burst power) vs. **Pursuit** (endurance, coordination).

## Technique 2: Life-Stage Variation

Lifespan, aging, and reproduction transform society even if anatomy stays humanoid (run `scripts/lifespan_demographics_sim.py` to model consequences):

1. **Longevity**: Define average life expectancy, plausible maximum, and infant mortality calibrated to tech/magic era.
   - *Long-lived (e.g., 400-500 yrs, adult at 40)*: High risk aversion, deep mastery vs. serial careers, intolerance of centuries-long serfdom (forcing egalitarianism or ultra-sophisticated tyranny).
   - *Short-lived (e.g., 20-40 yrs)*: High urgency, faster metabolism, rapid generational turnover, compressed traditions.
2. **Aging Curve**: Separate lifespan from senescence.
   - *Arrested aging after adulthood*: Eliminates multi-generational elder-care households.
   - *Prolonged infirmity*: Produces either venerated traditionalist gerontocracies or harsh social triage/euthanasia norms.
3. **Reproduction & Development**:
   - **Sexual vs. Asexual**: Sexual yields genetic diversity; asexual yields clonal stability and distinct kinship concepts.
   - **r-Selection vs. K-Selection**: r-selected species have many offspring with low parental investment and high mortality; K-selected species have few offspring with intense parental investment.
   - **Birth Spacing & Birth Order**: Children born decades or centuries apart experience "only-child" psychology rather than sibling-cohort dynamics.
   - **Growth Stages**: Linear growth (human) vs. **metamorphosis** (larva/pupa/cocoon) vs. **molting** (shedding chitinous shells to grow).

## Technique 3: Altering Basic Needs (Shelter, Clothing, Food)

Basic needs anchor a species into economics, law, and interspecies competition (exclude "otherworldly" beings with zero material needs from this framework):

- **Shelter**: Highest-leverage lever. No shelter (biological thermoregulation), carried shelter (turtle-shell personal armor), arboreal platforms, subterranean caverns, glaciers, riverbeds.
- **Clothing**: Shaped by climate and non-humanoid body plans (fur/feathers replacing garments for insulation and modesty).
- **Food**: Diet (carnivore, herbivore, photosynthetic, mineral) dictates land use (e.g., carnivorous cat-folk building fish hatcheries around lakes) and territorial conflicts. Watch the **relatability threshold**: overly grotesque diets or body plans work better for monsters than empathetic sapient protagonists.

## Scope Management (Minimum / Moderate / Maximum)

Match worldbuilding depth to story reuse:

- **Minimum** (one-off/background species): Physical appearance + general disposition. Avoid universal absolutes ("they never leave their planet") that box in future stories.
- **Moderate** (recurring supporting species): Habitat, joint-settlement willingness, appearance, disposition, interspecies relationships. Defer gods, languages, and combat details until needed.
- **Maximum** (core/franchise species): Complete `assets/species_blueprint_template.md` including full biology, life stages, sub-races, symbiosis, magic, and culture.

## Bundled Resources

- `assets/species_blueprint_template.md`: Tiered (Minimum/Moderate/Maximum) species creation worksheet.
- `scripts/lifespan_demographics_sim.py`: Simulates generation time, dependency ratios, birth-order psychology, and cultural pacing from life-stage inputs.

## Gotchas

- Never capitalize common species names in prose unless starting a sentence or tied to a proper geographic noun (`elf`, `dwarf`, `human` — not `Elf`).
- Always verify symbiotic relationships (like humans and wolves/dogs) and how they evolve once original survival needs fade.
- Balance relatability vs. weirdness: keeping a human baseline ("tourist lens") in the world makes alien/non-human species feel sharper by contrast.
