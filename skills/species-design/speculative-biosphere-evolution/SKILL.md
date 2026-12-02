---
name: speculative-biosphere-evolution
description: Design scientifically plausible alien planets, abiogenesis/LUCA biochemistry, early phyla body plans, and evolutionary pathways to sapience. Use whenever creating original alien biospheres, speculative evolution species, non-humanoid anatomy, planetary constraints (gravity, star type, atmosphere, tides), or testing whether a creature can plausibly evolve civilization-building intelligence.
---

# Speculative Biosphere & Evolution

Build alien and speculative-biology species from first principles: planetary physics, biochemistry, ancestral phyla, and evolutionary prerequisites for sapience. Follow the motto: **know the rules before you break the rules**.

## When to Use

- Designing an alien homeworld and tracing how star, gravity, atmosphere, and tides shape life
- Creating a Last Universal Common Ancestor (LUCA) with alternative genetics or cell structures
- Establishing ancestral phyla (radial vs. bilateral, locomotion, respiration, circulation, armor, reproduction)
- Evaluating or evolving a creature from wildlife into a civilization-building sapient species

## Layer 1: Planetary Abiotic Groundwork

Set abiotic parameters before designing organisms (use `scripts/planet_biosphere_calc.py` to validate math):

1. **Star & Habitable Zone**: Choose star luminosity relative to the Sun (e.g., 0.75 L_sun or red dwarf). Place planet within the liquid-water habitable zone. Star spectrum shifts photosynthetic pigmentation (e.g., black foliage under dim red dwarfs to maximize energy absorption).
2. **Mass, Radius, Gravity & Density**: Lower gravity (e.g., 0.8g) favors megafauna/megaflora, but dropping density too low prevents an iron core and magnetic field (exposing life to radiation).
3. **Rotation & Axial Tilt**: Day length drives circadian rhythms; axial tilt drives seasonal severity; tidal locking creates extreme twilight-belt ("eyeball world") biomes.
4. **Atmosphere**: Adjust O2, CO2, and trace reactive gases (e.g., 1% H2S acidifies oceans and fuels surface sulfur-oxidizing chemotrophs).
5. **Moons & Tectonics**: Closer/heavier moons amplify tides (accelerating intertidal landfall); supercontinent breakup and rejoining drive speciation and mass extinctions.

## Layer 2: Abiogenesis & LUCA Blueprint

All evolving life requires three building blocks:

1. **Information Storage**: Must copy and mutate. Earth uses DNA (deoxyribose backbone + A/T/C/G), which is functional rather than optimal. Alternatives include **PNA** (peptide nucleic acid), **GNA** (glycol nucleic acid), or custom complementary base pairs.
2. **Chemical Activity**: Self-replicating catalytic polymers (RNA World equivalent) plus ribosome-equivalents converting stored code into functional proteins.
3. **Membrane**: Dictated by liquid solvent. Water favors **phospholipid bilayers**; cold non-polar methane (-160 C) favors **azotosomes** (acrylonitrile).

Optional early LUCA traits: cell walls (polysaccharide, silica composite, or double-lipid), attachment pili (also enabling horizontal gene transfer), and free-floating vs. membrane-bound energy structures.

## Layer 3: Biosphere Ignition & Ancestral Phyla

Trace the macro-evolutionary sequence:

1. **Metabolism**: Heterotrophs -> Autotrophs (phototrophs + chemotrophs) -> Oxygenation -> Aerobic respiration (high energy yield enabling multicellularity).
2. **Predation & Cambrian Explosion**: Active predators trigger an arms race producing armor, eyes, speed, and rapid phylum diversification.
3. **Symmetry & Square-Cube Law**:
   - **Radial Symmetry** (typically sessile/slow): Volume grows faster than surface area (square-cube law). Requires flat, feathery, or branching structures to maximize gas/nutrient exchange.
   - **Bilateral Symmetry** (active/motile): Front-back axis drives **cephalization** (clustering mouth, eyes, and nerve ganglion/brain at the front).
4. **Core Organ Systems**: Specify respiration (gills, lungs, skin diffusion), circulation (open hemocoel with muscular rings vs. closed vessels), defense (speed vs. mineral shells using available chemistry like CaCO3 or CaSO4), and reproduction (asexual vs. sexual; broadcast spawning with motile larvae vs. active mate-seeking).
5. **Segmentation & Convergent Evolution**: Repeating segments with paired limbs/gills simplify locomotion and later specialization.

## Layer 4: Evolution of Sapience (Civilization Builders)

Distinguish **sentience** (ability to feel) from **sapience** (abstract reasoning, inference, self-insight, cumulative culture).

### Baseline Physiological Prerequisites

- **Cephalization & Brain Power**: Minimum ~450 cc brain volume (Australopithecus baseline); layout and neural efficiency matter more than raw ratio.
- **Bilateral Symmetry & Even Limbs**: Ground-walking biomechanics strongly favor even limb counts (2, 4, 6, 8). Limb counts rarely change across hundreds of millions of years; instead, existing limbs are **repurposed** (4-limbed -> 2 legs + 2 arms; 6-limbed -> 4 legs + 2 arms).
- **Prehensile Manipulators**: Biology favors opposable digits at the ends of limbs rather than extremities-on-extremities (though non-humanoid paths like a multi-purpose proboscis or neural-parasite host hijacking can work if justified).
- **Land-Dwelling & Predatory Roots**: Land enables fire and complex rapid vocalization; predatory/omnivorous niches exert stronger problem-solving pressure than pure herbivory.

### Cultural Evolution Snowball

Biology only unlocks the door; **cultural evolution** (social transmission via language where knowledge gained per generation exceeds knowledge lost) drives civilization. Therefore, sapient species almost always require social communities.

### Dimorphism & Anatomy Realism Checks

- **Oviparous (egg-laying) vs. Viviparous (live birth)**: Egg-layers do not need mammary glands or wide birthing hips; live-bearing upright mammals strongly favor wide hips and follow the **one-half rule** (average litter size is roughly half the number of mammary glands).
- **Thermoregulation**: Fur loss correlates with fire/clothing plus parasite reduction in warm climates; sub-arctic sapients likely retain dense fur.
- **Breaking the Humanoid Trap**: Never slap a human torso onto a tripod or alien legs. Re-evolve the sapient form from its non-humanoid common ancestor's articulation and posture.

## Bundled Resources

- `references/biochemistry_and_phyla_guide.md`: Reference tables for solvents, genetic backbones, phyla anatomy, and sapience filters.
- `scripts/planet_biosphere_calc.py`: Computes habitable zone, orbital period, surface gravity, iron-core viability, tidal multiplier, square-cube ratio, and sapience candidate score.

## Gotchas

- Internal consistency beats rigid textbook realism; use realism to frame fantastical elements so audiences accept them.
- Avoid "walking plants" without an evolutionary justification; photosynthetic animals (e.g., symbiotic moss integrated into skin during an extinction bottleneck) are far more plausible.
- When designing non-humanoid sapients, consider audience relatability and medium (visual mediums handle bizarre anatomy more easily than prose).
