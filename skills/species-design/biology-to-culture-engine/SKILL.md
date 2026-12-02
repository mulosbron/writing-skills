---
name: biology-to-culture-engine
description: Derive deep, non-human cultures, religions, politics, values, and internal conflicts directly from species biology using the Biology-as-Environment framework and WOAC (Want-Obstacle-Action-Consequence) cycle. Use whenever designing fantasy or sci-fi species cultures, auditing whether a race is just "humans in a costume", integrating magic into species biology, or preventing Planet of Hats and biological determinism pitfalls.
---

# Biology-to-Culture Engine

Treat a species' body as its first environment and run biological traits through the WOAC cycle to derive multi-layered, internally contradictory cultures that could only belong to that body.

## When to Use

- Designing a culture, theology, political hierarchy, or art tradition for a non-human fantasy or alien species
- Auditing an existing species to eliminate the "humans in a costume" or "Planet of Hats" flaw
- Deciding how intrinsic, external, or partial magic shapes a species' survival and class structure
- Building internal factions, value tensions, and cross-species diplomatic misunderstandings

## Core Workflow (6 Steps)

### Step 1: Select Functional Biological Traits (3 to 5)

List 3 to 5 functional traits that alter how the species experiences reality. Prioritize function over aesthetics: sensory range (blindness, echolocation, vibration, UV), lifespan, reproduction rate, pain response, sleep cycle, metabolism, or dietary requirements.

### Step 2: Answer the 3 Inside-Out Entry Questions

Before considering geography or history, answer for each trait what it feels like to live inside this body:

1. What does this body give them that humans do not have?
2. What does this body cost them that humans do not pay?
3. What does it make them experience that humans cannot experience?

Example: Humans are diurnal with sunlight-adapted eyes, so darkness became danger and evil in mythology. A blind subterranean echolocating species fears silence rather than darkness.

### Step 3: Run One WOAC Cycle per Trait

For each trait, write one tight paragraph per step:

- **Want**: Core biological or survival need.
- **Obstacle**: Constraint created by the body or environment.
- **Action**: Behavioral, social, or technological solution the species adopts.
- **Consequence**: Permanent cultural ripple effect.

Map each consequence across the **5 Cultural Layers**:

1. **Survival**: Daily coordination, shelter, logistics, defense.
2. **Power**: Who controls the solution to the biological problem holds authority.
3. **Values**: Behaviors required to avoid death become core virtues.
4. **Worldview**: Cosmology and gods reflect the body or the terrifying absence of its key sense.
5. **Expression**: Art, music, language, and architecture built around the body's sensory strengths.

### Step 4: Stack Traits and Name Internal Contradictions

Real biology is a system of competing pressures. Place WOAC outputs side by side and identify where Trait A's solution threatens Trait B's survival need.

- Name the contradiction explicitly and **do not resolve it**.
- Create at least two internal factions that answer the same biological pressure differently (biology sets the pressure; culture chooses one of several possible responses).

### Step 5: Connect Biology to the 5 Forces

Expand the species from a closed loop into a world civilization:

- **Environment**: Body + regional climate + universal planetary pressures (gravity, multiple suns, tidal locking).
- **Power**: Hierarchy rewards biological excellence or control over biological bottlenecks.
- **Belief**: Theology is survival strategy dressed in meaning.
- **Exchange**: Cross-species conflict often stems from **misattribution of intent** (neutral biology of Species A reads as hostile to Species B). Run a WOAC cycle on first contact to derive pidgin languages and broker classes.
- **Legacy**: Memory biology shapes history (eidetic memory creates unforgiving records instead of comforting myths; short memory creates memory-preservation rituals).

### Step 6: Extract Values and Apply the Cultural Transcendence Check

Extract 3 to 5 recurring core values from the WOAC cycles and pair two that clash as a story engine. Then apply three anti-cliche checks:

1. **Human Substitution Test**: Ask "Could a human culture have produced this?" If yes, push the biology harder.
2. **Anti-Biological-Determinism Check**: Higher-order sapient species override natural selection and modify their environment. Add at least 2 cultural developments (art movements, philosophies, political reforms, beauty standards) that evolved historically beyond raw survival instincts.
3. **Anti-Planet-of-Hats Check**: Ensure no individual character embodies 100% of the cultural stereotype. Distinguish between external stereotypes ("their hat") and internal ideological/geographic diversity.

## Handling Magic in the Engine

Classify magic before running it through WOAC (see `references/magic_and_forces_matrix.md`):

- **Intrinsic Magic** (produced by body/blood/nerves): Treat as a biological trait with costs and constraints; run through WOAC.
- **External Magic** (environmental resource): Treat as geography (like a river or mine); run through the Power force.
- **Partially Intrinsic Magic** (only some individuals have it): Treat as a biological lottery that produces a caste/class structure and control institutions.

## Bundled Resources

- `assets/woac_worksheet_template.md`: Printable/fillable worksheet for the 6-step workflow.
- `references/magic_and_forces_matrix.md`: Detailed matrix for the 5 Forces, magic taxonomy, and racial coding vs. philosophical parallels.
- `scripts/woac_culture_engine.py`: CLI script that ingests a species JSON file and generates a structured WOAC culture report, contradiction matrix, and faction prompts.

## Gotchas

- Do not stop after one trait; single-trait cultures feel gimmicky rather than alive.
- Do not reduce an entire civilization to "eat, mate, survive" for millennia; show historical cultural evolution.
- Never map a non-human species 1-to-1 onto a real-world human ethnic subgroup (racial coding); explore thematic issues via philosophical parallels instead.
- Lifespan is one of the highest-leverage variables: always trace how extreme longevity or brevity reshapes urgency, attachment, politics, and views of death.
