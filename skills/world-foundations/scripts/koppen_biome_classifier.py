#!/usr/bin/env python3
"""
Koppen Climate & Biome Classifier for Worldbuilding.

Implements Artifexian's Hadley-cell Koppen placement rules, rain shadow &
current modifiers, broader biome bands (pole-to-equator + alpine/montane),
and a tidally locked moon mode.
"""

from __future__ import annotations
import argparse
import json
from dataclasses import dataclass, asdict


@dataclass
class ClimateQuery:
    latitude: float                 # 0 to 90 (absolute degrees N/S)
    elevation_m: float = 100.0      # Elevation in meters (>800m triggers mountain mask)
    coastal_current: str = "none"   # "warm", "cold", "none"
    wind_direction: str = "onshore" # "onshore", "offshore", "parallel", "interior"
    rain_shadow: bool = False       # Leeward side of major mountain range
    windward_mountain: bool = False # Windward side (orographic lift)
    thin_landmass: bool = False     # Thin island/peninsula/continent
    large_30deg_monsoon_coast: bool = False
    tidally_locked_moon: bool = False


def classify_climate_and_biome(q: ClimateQuery) -> dict:
    lat = abs(q.latitude)
    notes: list[str] = []

    if q.tidally_locked_moon:
        notes.append("Tidally locked moon mode: Coriolis is weak/absent; a long day-night heating cycle dominates instead of wind belts.")
        if q.elevation_m >= 2500:
            return _result("ETH", "Alpine Tundra", "Cold / Windy", "Variable", notes)
        if q.rain_shadow:
            notes.append("Even on a humid moon, rain shadow creates dry/dust-storm pockets.")
            return _result("BWh", "Rain Shadow Desert (Dust Storms)", "Hot-Warm", "Very Low", notes)
        if lat <= 25:
            notes.append("The equatorial region gets heavy rain in the long days and fog and haze at twilight.")
            return _result("Af-Moon", "Humid Equatorial Jungle (Tidally Locked)", "Hot / Humid", "Very High", notes)
        return _result("Cfb-Moon", "Foggy Temperate / Twilight Forest", "Temperate / Harsh Winter", "High", notes)

    # 1. Mountain / Highland mask (>800m rule)
    if q.elevation_m >= 3200:
        notes.append("Above the tree line: temperature drops sharply with altitude.")
        return _result("ETH", "Alpine Tundra", "Very Cold (Snowy Winter)", "Variable", notes)
    if q.elevation_m > 800:
        notes.append("High mountain belt above 800 m: masked separately when placing lowland Koppen zones.")
        if q.rain_shadow:
            return _result("BSk-H", "High Plateau / Cold Steppe", "Cold / Harsh", "Low", notes)
        return _result("H", "Mountain Forest (Montane / Sub-Alpine)", "Cool-Cold", "High (Windward)" if q.windward_mountain else "Medium", notes)

    # Precipitation score heuristic (-3 very dry to +3 very wet)
    precip = 0
    if lat <= 10:
        precip += 2  # ITCZ low pressure
        notes.append("The ITCZ low-pressure belt increases rainfall.")
    elif 15 <= lat <= 32:
        precip -= 2  # Subtropical high-pressure ridge
        notes.append("The subtropical high-pressure ridge dries the air.")
    elif 50 <= lat <= 68:
        precip += 1  # Polar front low pressure
        notes.append("Polar front low pressure brings regular rain.")
    elif lat >= 72:
        precip -= 2  # Polar high / cold air holds little moisture
        notes.append("Cold polar air holds little moisture, so precipitation is very low.")

    if q.wind_direction == "onshore":
        precip += 1
        notes.append("Onshore winds carry ocean moisture.")
    elif q.wind_direction in ("offshore", "parallel", "interior"):
        precip -= 1
        notes.append(f"Wind/position ({q.wind_direction}) reduces moisture transport.")

    if q.coastal_current == "warm":
        precip += 1
        notes.append("A warm coastal current increases evaporation and rainfall.")
    elif q.coastal_current == "cold":
        precip -= 1
        notes.append("A cold coastal current suppresses rain and creates coastal aridity.")

    if q.windward_mountain:
        precip += 2
        notes.append("Orographic lift (windward slope) produces heavy rain.")
    if q.rain_shadow:
        precip -= 3
        notes.append("Rain shadow (leeward slope) strips moisture from the air.")

    # 2. Hadley Cell Zones (0 - 35 deg)
    if lat <= 10:
        if precip >= 1:
            return _result("Af", "Tropical Rainforest (Jungle)", "Hot Year-Round", "Very High (2000-10000 mm)", notes)
        if q.rain_shadow or precip <= -2:
            return _result("BSh", "Hot Steppe / Arid Tropics", "Hot", "Low", notes)
        return _result("Am", "Tropical Monsoon", "Hot", "Seasonally Very High", notes)

    if lat <= 20:
        if q.large_30deg_monsoon_coast or (q.wind_direction == "onshore" and precip >= 1):
            notes.append("Monsoon circulation or onshore coastal strip: transition between Af and Aw.")
            return _result("Am", "Tropical Monsoon", "Long Hot Summer / Short Warm Winter", "High (Seasonal)", notes)
        if q.rain_shadow or precip <= -2:
            if q.thin_landmass:
                notes.append("Thin continent/peninsula: the ocean makes the desert milder and foggy.")
                return _result("BWh (Fog)", "Mild Fog Desert", "Warm-Hot", "Very Low + Fog", notes)
            return _result("BWh", "Hot Desert", "Harsh Hot Summer / Warm Winter", "Very Low", notes)
        if q.thin_landmass:
            notes.append("Both sides of a thin island/peninsula can be savanna.")
        return _result("Aw", "Tropical Savanna", "Hot", "Wet Summer / Long Dry Winter", notes)

    if lat <= 35:
        if q.coastal_current == "warm" and lat <= 30 and not q.rain_shadow and precip >= 0:
            notes.append("A warm current extends tropical savanna up to 25-30 degrees.")
            return _result("Aw", "Tropical Savanna (Warm Current Extension)", "Hot", "Seasonal", notes)
        if q.large_30deg_monsoon_coast:
            notes.append("Large continent at 30 degrees + equatorial ocean: seasonal wind reversal (monsoon).")
            return _result("Am/Cwa", "Monsoon-Influenced Subtropical Coast", "Hot Summer / Cool Dry Winter", "High Summer Monsoon", notes)
        if precip <= -2:
            if q.thin_landmass:
                notes.append("Thin continent desert: the ocean moderates it and dense fog forms.")
                return _result("BWh (Fog)", "Mild Foggy Coastal Desert", "Mild-Hot", "Very Low + Fog", notes)
            return _result("BWh", "Hot Desert", "Very Hot Summer / Warm Winter", "Very Low", notes)
        if precip <= 0:
            return _result("BSh", "Hot Steppe / Xeric Shrubland", "Hot Summer / Warm Winter", "Low (Above Zero)", notes)
        return _result("Csa/Cfa", "Mediterranean / Subtropical Forest", "Warm-Hot", "Medium-High", notes)

    # 3. Mid-Latitudes (35 - 55 deg)
    if lat <= 55:
        if q.rain_shadow or precip <= -2:
            return _result("BWk/BSk", "Cold Desert / Dry Steppe", "Hot Summer / Freezing Winter", "Very Low", notes)
        if q.wind_direction == "interior" and precip <= 0:
            return _result("BSk", "Temperate Steppe", "Scorching Summer / Freezing Winter", "Low-Medium", notes)
        if q.wind_direction == "onshore" and (q.windward_mountain or precip >= 2):
            return _result("Cfb/Cfc", "Temperate Evergreen Forest", "Cool-Temperate", "High", notes)
        if lat <= 43 and q.coastal_current == "cold" and q.wind_direction == "onshore":
            return _result("Csa", "Mediterranean Biome (Mosaic Habitat)", "Warm Dry Summer / Wet Winter", "Medium (Winter)", notes)
        return _result("Cfb/Dfb", "Temperate Broadleaf Forest", "3-23 C / Four Seasons", "Balanced Year-Round", notes)

    # 4. Subpolar & Polar (55 - 90 deg)
    if lat <= 68:
        if q.rain_shadow or precip <= -2:
            return _result("BSk", "Cold Steppe", "Cold", "Low", notes)
        return _result("Dfc", "Taiga (Boreal Snow Forest)", "Long Freezing Snowy Winter", "Medium (Snow/Rain)", notes)
    if lat <= 78:
        return _result("ET", "Tundra (Permafrost)", "Very Cold", "Low", notes)
    return _result("EF", "Polar Desert / Ice Cap", "Permanent Frost (down to -50 C)", "Very Low (Frozen Desert)", notes)


def _result(code: str, biome: str, temp: str, precip: str, notes: list[str]) -> dict:
    return {
        "koppen_code": code,
        "biome": biome,
        "temperature_profile": temp,
        "precipitation_profile": precip,
        "reasoning": notes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Koppen Climate and Biome Classifier")
    parser.add_argument("--lat", type=float, required=True, help="Latitude (0-90)")
    parser.add_argument("--elev", type=float, default=100.0, help="Elevation (meters)")
    parser.add_argument("--current", choices=["warm", "cold", "none"], default="none")
    parser.add_argument("--wind", choices=["onshore", "offshore", "parallel", "interior"], default="onshore")
    parser.add_argument("--rain-shadow", action="store_true")
    parser.add_argument("--windward", action="store_true")
    parser.add_argument("--thin", action="store_true", help="Thin island/peninsula/continent")
    parser.add_argument("--monsoon-coast", action="store_true")
    parser.add_argument("--tidally-locked", action="store_true")
    args = parser.parse_args()

    q = ClimateQuery(
        latitude=args.lat,
        elevation_m=args.elev,
        coastal_current=args.current,
        wind_direction=args.wind,
        rain_shadow=args.rain_shadow,
        windward_mountain=args.windward,
        thin_landmass=args.thin,
        large_30deg_monsoon_coast=args.monsoon_coast,
        tidally_locked_moon=args.tidally_locked,
    )
    out = {"input": asdict(q), "classification": classify_climate_and_biome(q)}
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
