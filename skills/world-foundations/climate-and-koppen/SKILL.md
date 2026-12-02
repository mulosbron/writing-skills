---
name: climate-and-koppen
description: Applies the Koppen climate classification (Hadley cell, wind belts, ocean currents, rain shadow, monsoon circulation, and tidally locked moons) to fantasy worlds. Use when creating climate zones or precipitation and temperature maps.
version: 1.0.0
sources:
  - https://www.youtube.com/watch?v=5lCbxMZJ4zA
  - https://www.youtube.com/watch?v=Nr5nc3KH0Dk
  - https://www.youtube.com/watch?v=AkMeBpTw1Rc
---

# Climate & Koppen Classification

Covers **Koppen climate classification** for Earth-like planets (systematic placement focused on the Hadley cell) and climate adaptations for non-Earth bodies (e.g. tidally locked moons).

## 1. Prerequisites

Have these three layers ready before placing climate zones:
1. **Continent and topography map** (especially high ranges above ~800 m).
2. **Ocean currents** (warm vs. cold coastal currents).
3. **Prevailing wind patterns** (trade winds, westerlies, polar easterlies, deflected by Coriolis).

## 2. Basic Physical Rules (Precipitation and Temperature)

### High-Rainfall Areas
- **Low-pressure belts:** the Intertropical Convergence Zone (**ITCZ**) and the **Polar Front**.
- **Onshore prevailing winds** (carry moist ocean air onto land).
- Areas influenced by **warm coastal currents**.
- **Windward** mountain slopes (because of *orographic lift*).

### Low-Rainfall (Dry) Areas
- **High-pressure belts:** subtropical ridges (around ~30° N/S).
- **Winds blowing offshore or parallel to the coast**.
- Coasts influenced by **cold coastal currents**.
- **Continental interiors** (far from sea moisture).
- **Leeward** mountain slopes (**rain shadow**).

### Temperature Rules
- Temperature rises toward the equator and in continental interiors, and falls toward the poles and coasts.
- **Seasonal temperature range** is very large in continental interiors (land heats and cools faster than water; oceans moderate climate).
- **Elevation:** Temperature falls with altitude (mountains above ~800 m are masked at first and treated as a separate mountain climate).

## 3. Hadley Cell Koppen Placement Algorithm (6 Steps)

Method: *"Place rough regions -> fine-tune with precipitation and temperature -> compare -> repeat."*

1. **Mask High Mountains:** Mark ranges above ~800 m and leave them out for now while placing lowland climates.
2. **Tropical Rainforest (`Af`):**
   - **Latitude:** lowlands at `0°-10° N/S`.
   - **Character:** Hot and wet all year, dense forest, poor soil, very high biodiversity.
   - **Fine-Tuning:** Normally centered in continental interiors; shift to the windward side if there is a rain shadow. Stretch poleward with warm current + onshore wind; shrink on islands with cold currents.
3. **Tropical Savanna (`Aw`):**
   - **Latitude:** outside rainforests at `~15°-20° N/S` (extend to `25°-30°` with a warm current!).
   - **Character:** Hot wet summers, long dry winters, frequent drought, scrub and tall grass + scattered trees.
   - **Fine-Tuning:** Both sides of thin islands and peninsulas can be savanna. Do not fill rain shadows with savanna (leave them for desert).
4. **Hot Desert (`BWh`):**
   - **Latitude:** the poleward half of the Hadley cell, `10°-30° N/S`.
   - **Character:** Very harsh dry summers, warm dry winters, dunes/rock, low biodiversity.
   - **Fine-Tuning:** Place only in low continental interiors, on coasts with cold currents / offshore winds, and in rain shadows. Deserts on thin continents are milder and **foggy** because of the ocean.
5. **Hot Steppe / Semi-Arid (`BSh`):**
   - **Latitude:** `10°-35° N/S`.
   - **Character:** Hot summer, warm winter, low but nonzero rain all year.
   - **Fine-Tuning:** Place as a thin transition band around deserts and in gaps between desert and savanna.
6. **Tropical Monsoon (`Am`) and Monsoon Circulation:**
   - **Latitude:** `5°-15°/20° N/S`.
   - **Character:** Long hot very wet summers, short warm dry winters.
   - **Fine-Tuning:** Thin transition strip between rainforest and savanna, and coasts with onshore winds.
   - **Monsoon Rule:** On coasts where a large continent covering the `30°` line faces a wide equatorial ocean, prevailing winds reverse for part of the year (onshore = hot wet monsoon; offshore = cool dry season).

## 4. Non-Earth Planet / Moon Climate (Tidally Locked Moon Example)

If the world is not a fast-rotating planet but, for example, a **tidally locked moon**:
- With very slow rotation the **Coriolis effect** weakens/disappears; Earth-like triple wind belts do not form.
- Long day/night cycles (e.g. ~300 hours of day / 300 hours of night): air heated by day rises and drops heavy rain, and cold air rushing into the gap makes strong wind; at twilight cooling air forms fog, haze, and dust storms in dry regions.
- Heat/radiation from the parent planet can raise general humidity and temperature; **rain shadows** still create dry pockets.
- **Fantasy Exceptions:** You can bend the rules deliberately (a northern jungle warmed by volcanic vents/ley lines, or a cursed desert), but every exception needs a *reason*.

## 5. Related Tools and Scripts

- `scripts/koppen_biome_classifier.py`: Predicts Koppen code + biome from latitude, current, wind direction, rain shadow, continent thickness, and altitude (includes tidally locked moon mode).
- `tools/data/koppen_hadley_rules.json`: Machine-readable Koppen Hadley rules.
- `references/koppen_hadley_rules.md`: Quick reference table.
