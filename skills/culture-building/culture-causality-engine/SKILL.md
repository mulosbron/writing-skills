---
name: culture-causality-engine
description: Builds consistent, layered, living fictional cultures from environmental pressures, the Want-Obstacle-Action-Consequence (WOAC) causality loop, and the goals of the narrative medium, or deepens existing shallow cultures by reverse engineering. Use when the user wants to create a culture, explain a custom, or fix a culture that feels arbitrary.
---

# Culture Causality and Design Engine (Culture Causality Engine)

Use this skill to build believable cultures that are **grounded in causality, shaped by environment, and containing internal contradictions**, instead of a random pile of aesthetics or cliche values.

## 1. Starting Point: Medium Goal and North Star
Before building a culture, set scope by the project's medium:
- **Thought Experiment / Encyclopedic World**: Believability rests on the density of mutually consistent detail.
- **Linear Narrative (Novel, Film, Series)**: Build only enough world to make characters' actions and the plot understandable; avoid info-dumps you will not pay off.
- **Non-Linear / Interactive Medium (TTRPG, Video Game)**: Design culture as **levers** players can pull (e.g. military house, trade guild, calendar/season mechanic).

Also set the culture's **Appeal & Purpose**:
- On a game/RPG character selection screen, who picks this culture and why?
- What is its meta-role in the story (threat, contrast/foil, background, bridge)?
- **North Star / Fusion**: Instead of copying a single real-world cliche ("just Vikings"), go down to historical roots or functionally synthesize two different elements.

## 2. Environmental Pressures -> 6 Culture Layers (Bottom-Up Engine)
Culture rises not from the top but in 6 layers from land, climate, resources, and threats (see `references/env-to-6-layers.md` for the detailed matrix):

### 4 Environmental Inputs
1. **Landscape**:
   - *Movement Cost*: High means isolation and vertical specialization; low means trade, diffusion, contact.
   - *Visibility*: Open plain -> high alertness, speed, first-strike threat, reputation; closed forest/valley -> ambush, fixed defense.
   - *Defensibility*: Narrow pass/mountain -> a culture of holding/protecting; open border -> outward aggressive defense or becoming indispensable to neighbors.
   - *Connectivity*: Isolated -> specific, layered tradition; port/crossroads -> borrowing and synthesis.
2. **Climate**:
   - *Predictability*: Predictable (e.g. regular river flooding) -> calendar, bureaucracy, trust in the system; unpredictable -> trust in neighbors and mutual aid.
   - *Survival Stress (Margin for Error)*: High stress -> strict social rules (hospitality is infrastructure) but fluid merit-based leadership in crisis; low stress -> individualism but rigid/bureaucratic institutions.
   - *Resource Cycling*: Storable (grain) -> settlement and walls; perishable (tropical) -> accumulating favors/reputation; short seasonal bursts (steppe) -> nomadism and herds.
3. **Resources**:
   - *Scarcity*: Produces creativity or migration; families controlling scarce fertile land establish tribute/lordship.
   - *Abundance*: Fertile abundance that needs defense -> militarization and distrust of strangers; depletable abundance (forest) -> protection by taboo/sacredness and a governing elite; endless non-survival abundance (marble) -> art, architecture, philosophy.
4. **Natural Threats**:
   - *Predictability, Frequency, Defensibility*: A predictable, preventable threat (wolves) -> fence, dog, watch (rational solution). A random, uncontrollable threat (earthquake) -> need for psychological control -> religion, sacrifice, moral rules.

### 6 Culture Layers (Outputs)
1. **Survival Strategy and Material Culture** (shelter, farming/hunting, tools)
2. **Social Organization and Communication** (scale of cooperation, irrigation/migration coordination)
3. **Value Systems** (individual vs community, order vs freedom; not dictated by the environment but interacting with it; choose them to contrast with other cultures)
4. **Worldview and Temporal Culture** (sense of time, dialogue with nature/gods, *what the culture gets wrong*)
5. **Expression and Symbolic Culture** (monuments, temples, color symbolism, art)
6. **Cultural Reflexes and Daily Life** (idioms, greetings, etiquette, speech tics)

## 3. The WOAC Causality Loop (Forward and Reverse Engineering)
Do not leave any cultural element "because it's cool." Run the **Want -> Obstacle -> Action -> Consequence** loop:
- **Reverse Engineering (Deepening an Existing/Random Element)**:
  1. Pick a random element (e.g. red robes, mandatory gift-giving).
  2. *Which action* makes it a logical result? (Showing unity / building trust instantly.)
  3. *Which obstacle* forced that action? (Constant raids / frequent meetings with strangers while nomadic.)
  4. *Which core want* was the driver? (Survival / safe passage.)
- **Forward Loop (Producing Layers)**:
  - What *new problem* does the solution itself create? (Red dye is expensive -> only warriors wear full red -> status symbol -> hierarchy -> honor code -> duel.)
- **Binding**: When every element is tied to the same loop, aesthetics, politics, religion, and economy lock together on their own.

## 4. Quick Culture Template (4 Core Questions + External Relations)
Answer these 4 questions to make a culture scene-ready (details: `references/naming-and-ideals.md`):
1. **Naming Rules**: Is there a surname? Paternal/maternal line, clan, profession, geography, status, or illegitimacy stigma? Gendered or neutral?
2. **Ideals and Desires**: Standard of beauty (scars, age, tattoos, uniqueness vs conformity), courtship, ideal family structure, most prestigious and lowest professions, honor codes.
3. **Touches of Daily Life**: Technology level, leisure/games, heroes, sensory atmosphere (smell, sound, color), rites of passage (birth, coming of age, marriage, death), festivals.
4. **External Connections and the Non-Monolith Rule**: Border transitions are not sharp; neighboring cultures exchange language, religion, and customs. And no culture has a single voice: alongside mainstream values there must be **subcultures, countercultures, and internal disagreements**.

## Related Tools and Scripts
- `scripts/woac_engine.py`: Produces forward and reverse WOAC causality chains.
- `scripts/env_culture_sim.py`: Simulates a 6-layer culture profile from 4 environmental pressures.
- `templates/culture_bible_template.md`: A full, fillable culture document.
