---
name: cartography-and-maps
description: Guides fantasy and realistic map design, plate tectonics, the continent-building workflow, and diegetic (in-world) cartography. Use when drawing maps, placing continents, planning mountains/rivers/forests, or designing maps from a cultural point of view.
version: 1.0.0
sources:
  - https://www.youtube.com/watch?v=TtgpJL080VE
  - https://www.youtube.com/watch?v=r6njLk-me-A
  - https://www.youtube.com/watch?v=AkMeBpTw1Rc
---

# Cartography & Maps

Combines **physical geography realism** (tectonic plates, topography, continent building) with **diegetic cartographic variety** (who drew the map, with which technology, and why).

> **Core Principle:** *"The map is not the territory; it is a representation filtered through the point of view, purpose, and priorities of whoever drew it."*

## 1. Choose Between Two Map Approaches

Before starting a map, settle this distinction with the user:
1. **Objective / Geographic Reference Map (Worldbuilder's Map):** A scaled, realistic map the author or DM uses to work out climate, biomes, trade routes, and distances.
2. **Diegetic / In-World Map:** A stylized map made by a culture in the world with its own technology, religion, navigation tools, or political propaganda. (E.g. in a medieval-flavored world, make a map that suits the era's technology instead of a flawless 1800s-style projection.)

## 2. Physical World-Building Workflow (6 Stages)

### Stage 1: Tectonic Plates
Plates shift constantly and form three types of boundary:
- **Convergent:** An oceanic and a continental plate collide; one subducts, and the upper plate rises to form **ranges** and **volcanoes**.
- **Divergent:** Plates separate and magma surfaces; thin-crust **rift zones** form.
- **Transform:** Plates grind past each other; **fault lines** and earthquake zones arise.
- *Rule:* Coastlines often roughly follow tectonic plate boundaries.

### Stage 2: Rough Continent Sketch and Continental Drift
- Shape landmasses so that, if you squint, they **could almost fit together like a puzzle** (nature is not perfect, so add slight skew).
- Add coastal variety: fjord-indented coasts (glacial traces), inland seas, lakes; group islands in **arcs or swirls**, not polka dots.
- **Iteration:** Always redraw the first sketch several times; otherwise you get "a funhouse-mirror map of Earth" without noticing.

### Stage 3: Coordinate Grid (Graticule)
- Lay down latitude (horizontal lines centered on the equator) and longitude (vertical lines through the poles). The grid preserves proportions when you zoom into regional maps and sets climate belts.

### Stage 4: Topography Layers
- Mark the highest points (convergent boundaries); do not leave only one mountainous region in the world, add variety.
- Mountains do not jump straight out of flat land: mix **low -> medium -> high** gradual rise with hard/rocky transitions. Break the surface with hills and valleys.

### Stage 5: Continent Planning Order (Regional Drawing)
1. **Coastline:** Sets the working boundary.
2. **Mountains:** Set biomes and rain shadows. Leave areas of interaction/passes instead of splitting the continent entirely down the middle.
3. **Forests:** Set aside wild, explorable, or resource-rich regions; contrast them with rich civilizations on the plains.
4. **Plains:** The focus of great empires, trade centers, and dense population because farming and transport are easy.
5. **Rivers:** Always rise high (mountains) and flow low (sea). Most settlements form on riverbanks and at river mouths.

### Stage 6: Sketch -> Naming -> Inking
- **Pencil Sketch:** Place regions, kingdoms, trade bridges, narrative focal points such as dragons/magic, and points of exploration in peripheral regions.
- **Critical Rule - Names First:** **Write the names** right after inking the coastline, because names sit on top of all other detail; later there is no room.
- **Second Inking:** Raise contrast and add small hidden details (Easter eggs) that make the map fun to explore.

## 3. Diegetic Cartography Design Criteria

To leave the cliche "North-up 19th-century map", vary these axes:
1. **Orientation:**
   - North is up only in seafaring cultures that use the Pole Star / magnetic compass.
   - Alternatives: **East (sunrise / holy place)**, **South (Ancient Egypt, following the Nile)**, **pole-centered view**, **Center-Rim (Hubward / Rimward)**.
2. **Purpose & Distortion:**
   - *Navigation:* Marshall Islands wave-pattern stick charts, East Greenland Inuit carved wooden coasts, Mercator (straight courses at sea, but widespread only after the chronometer and longitude).
   - *Schematic Network:* London Tube map or the Roman **Tabula Peutingeriana** (emphasizes roads, settlements, and the size of the empire over geographic accuracy).
   - *Narrative / Religion / Philosophy:* Hereford Mappa Mundi, **T-and-O maps**, Jerusalem/Mecca-centered maps (Tabula Rogeriana), maps drawn around sacred springs or philosophical elements.
   - *Politics and Borders:* Babylonian/Chinese land survey maps, the Cassini triangulation map (a display of rationality), Gall-Peters (area justice / political critique), disputed borders that change with the viewer.
3. **Dual Map Technique:** Produce both a *geographically accurate* version of the world and one *distorted by a particular culture and full of unknowns*.

## 4. Related Tools and Scripts

- `scripts/map_tectonics_and_cartography.py`: Produces tectonic boundary rules, a continent-building plan, and a diegetic map design brief.
- `tools/schemas/world_map_profile.schema.json`: JSON schema for a world map and diegetic cartography profile.
- `tools/templates/continent_design_sheet.md`: Fillable continent design template.
- `references/diegetic_map_styles.md` and `references/continent_drafting_checklist.md`.
