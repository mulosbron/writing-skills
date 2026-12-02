---
name: biomes-and-ecosystems
description: Places 16+ biomes on fantasy and realistic maps using temperature, precipitation, altitude, flora/fauna, and cultural impact rules. Use when choosing biomes, designing ecosystems, or dividing a map into biomes.
version: 1.0.0
sources:
  - https://www.youtube.com/watch?v=Nr5nc3KH0Dk
  - https://www.youtube.com/watch?v=AkMeBpTw1Rc
  - https://www.youtube.com/watch?v=5lCbxMZJ4zA
---

# Biomes & Ecosystems

Builds consistent **biome belts** and **narrative ecosystems** from latitude + topography + heat/precipitation maps.

## 1. Main Biome Sequence from Equator to Pole

1. **Tropical Rainforest / Jungle:** `0°-10°`, hot all year, 2,000-10,000 mm of rain, tall canopy, poor soil, enormous biodiversity.
2. **Subtropical Rainforest & Dry Forest:** Transition around the equator; dry forests have seasonal drought and a rich deciduous ecosystem (like Indian forests).
3. **Savanna (Wooded & Grassy):** Between jungle and desert; distinct wet/dry seasons, and bushfires prevent conversion to forest. *Culture hook:* Nomadic tribes, great herd migrations, open battlefields.
4. **Arid / Hot Desert:** Subtropical high pressure (~10°-30°) or rain shadows; extremely low rainfall, flash floods, dunes/rock, cactus/scrub.
5. **Xeric Shrubland & Semi-Arid Shrubland:** Around deserts and on coasts resistant to salty sea winds; hot days / freezing winters, spring flowers.
6. **Mediterranean:** Dry summers, mild wet winters; a livable belt where forest, woodland, scrub, and grassland form a **mosaic habitat**.
7. **Temperate Steppe & Cold-Dry Steppe:** Continental interiors; scorching summers, freezing winters; ideal for river networks and mounted/nomadic cultures.
8. **Temperate Broadleaf / Deciduous Forest:** Between deserts and taiga, `3°C - 23°C`, balanced rain, oak/beech/birch, autumn leaf fall (classic Europe/Eastern US/Japan).
9. **Temperate Evergreen Forest:** Cooler, wetter temperate coasts/foothills (Pacific Northwest, Black Forest; fir and spruce).
10. **Taiga / Boreal Snow Forest:** Long, dark, snowy winters; thin conifers (pine/spruce) stretching for light; rich wildlife suited to hiding (a great place for fantastic creatures).
11. **Tundra (Frozen Steppe):** Poleward of the taiga; cold and dry because cold air holds little moisture; no trees, moss/shrubs, and **permafrost**.
12. **Polar Desert / Ice Cap:** The most extreme latitudes; effectively a "frozen desert" because of very low precipitation.

## 2. Vertical Biomes by Altitude (Topography Rule)

Temperature drops with elevation, so cold biomes appear on high mountains even at the equator:
- **Montane Forests:** On tropical, Mediterranean, or temperate mountain slopes trees thin out with height (each climate has its own montane forest type).
- **Sub-Alpine Forest:** Transition belt of stunted trees.
- **Alpine Tundra:** Above the tree line; rocky, windy, low shrubs, snowy in winter and green in summer.

## 3. Biome Consistency Check

If a biome looks "odd" on the map, ask these 3 questions:
1. **Which way is the air moving?** (Prevailing wind direction)
2. **Did the rain already fall somewhere else (the other side of the mountain)?** (Rain shadow)
3. **Is there regional magic, volcanic activity, or a historical disaster?** (Reason for the exception)

> **Remember:** The same biome does not look identical on different continents (Canadian taiga and Norwegian boreal forest differ in soil, flora, and feel).

## 4. Related Tools and Scripts

- `tools/data/biomes_catalog.json`: Structured database of all 16+ biomes with temperature, precipitation, flora/fauna, and narrative/culture hooks.
- `scripts/koppen_biome_classifier.py`: Finds the best-fit biome and ecological notes for given geographic parameters.
- `references/biome_encyclopedia.md`: Biome encyclopedia.
