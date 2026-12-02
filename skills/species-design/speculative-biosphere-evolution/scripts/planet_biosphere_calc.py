#!/usr/bin/env python3
"""Speculative Planet, Biosphere & Sapience Calculator.

Calculates habitable zone bounds, orbital period, surface gravity, density/iron-core
viability, tidal multiplier, square-cube scaling effects, and evaluates a creature's
evolutionary sapience candidacy based on speculative biology principles.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from typing import Any


def compute_planetary_metrics(planet: dict[str, Any]) -> dict[str, Any]:
    star_lum = float(planet.get("star_luminosity_solar", 1.0))
    star_mass = float(planet.get("star_mass_solar", star_lum ** (1.0 / 3.5)))
    orbit_au = float(planet.get("orbital_distance_au", 1.0))
    mass_earth = float(planet.get("planet_mass_earth", 1.0))
    radius_earth = float(planet.get("planet_radius_earth", 1.0))
    moon_mass_lunar = float(planet.get("moon_mass_lunar", 1.0))
    moon_dist_earth_radii = float(planet.get("moon_distance_earth_radii", 60.3))
    h2s_pct = float(planet.get("atmosphere_h2s_pct", 0.0))

    hz_inner = math.sqrt(star_lum / 1.1)
    hz_outer = math.sqrt(star_lum / 0.53)
    in_hz = hz_inner <= orbit_au <= hz_outer

    # Kepler's third law: P_years = sqrt(a^3 / M_star)
    orbital_period_years = math.sqrt((orbit_au ** 3) / max(star_mass, 0.05))
    orbital_period_earth_days = orbital_period_years * 365.25

    gravity_g = mass_earth / (radius_earth ** 2)
    density_earth_rel = mass_earth / (radius_earth ** 3)
    density_g_cm3 = density_earth_rel * 5.51

    # Rule of thumb from Artifexian/Biblaridion: very low density/gravity risks losing iron core
    iron_core_viable = density_g_cm3 >= 4.2 and gravity_g >= 0.75

    # Relative tidal force ~ M_moon / d^3 (Earth's Moon baseline at ~60.3 Earth radii)
    tidal_multiplier = moon_mass_lunar * ((60.3 / max(moon_dist_earth_radii, 5.0)) ** 3)

    # Photosynthesis color hint
    if star_lum < 0.2:
        pigment_hint = "Dim red-dwarf spectrum: dark/black photosynthetic pigments maximize photon capture."
    elif star_lum < 0.9:
        pigment_hint = "Orange/cooler yellow star: dark green, red, or purple photosynthetic pigments favored."
    else:
        pigment_hint = "Sun-like or hotter star: green, yellow, or reflective pale pigments viable."

    ocean_chemistry = (
        "Elevated H2S acidifies oceans and enables surface sulfur-oxidizing chemotrophs plus CaSO4 shells."
        if h2s_pct >= 0.2
        else "Standard carbonate/water ocean chemistry (CaCO3 shells typical)."
    )

    return {
        "habitable_zone_au": [round(hz_inner, 3), round(hz_outer, 3)],
        "in_habitable_zone": in_hz,
        "orbital_period_earth_days": round(orbital_period_earth_days, 1),
        "surface_gravity_g": round(gravity_g, 2),
        "density_g_cm3": round(density_g_cm3, 2),
        "iron_core_magnetic_field_viable": iron_core_viable,
        "tidal_multiplier_vs_earth": round(tidal_multiplier, 2),
        "photosynthesis_pigment_hint": pigment_hint,
        "ocean_chemistry_note": ocean_chemistry,
    }


def evaluate_sapience_candidate(creature: dict[str, Any]) -> dict[str, Any]:
    checks = {
        "cephalization": bool(creature.get("has_cephalization", False)),
        "brain_volume_ge_450cc": float(creature.get("brain_volume_cc", 0)) >= 450.0,
        "bilateral_symmetry": str(creature.get("symmetry", "")).lower() == "bilateral",
        "even_limb_count": int(creature.get("limb_count", 0)) in (2, 4, 6, 8),
        "prehensile_manipulators": int(creature.get("manipulator_limbs", 0)) >= 1,
        "land_dwelling": str(creature.get("habitat_medium", "")).lower() == "land",
        "predatory_or_omnivorous_roots": str(creature.get("diet_origin", "")).lower() in ("predator", "omnivore"),
        "social_community": bool(creature.get("social_living", False)),
        "complex_language_channel": bool(creature.get("complex_communication", False)),
    }
    passed = sum(1 for v in checks.values() if v)
    total = len(checks)
    score_pct = round((passed / total) * 100, 1)

    if score_pct >= 85:
        verdict = "High Sapience Viability (Strong candidate for civilization-building cultural evolution)."
    elif score_pct >= 60:
        verdict = "Moderate Viability (Requires a creative evolutionary workaround, e.g., neural parasitism or bio-tools)."
    else:
        verdict = "Low Viability (More plausible as wildlife unless major anatomical/social transitions occur)."

    # Square-cube scaling check if scale_factor provided
    scale = float(creature.get("scale_factor_vs_baseline", 1.0))
    sa_to_vol_ratio = round(1.0 / max(scale, 0.01), 2)

    return {
        "creature_name": creature.get("name", "Unnamed Candidate"),
        "checks": checks,
        "passed": f"{passed}/{total}",
        "sapience_score_pct": score_pct,
        "verdict": verdict,
        "square_cube_sa_vol_multiplier": sa_to_vol_ratio,
    }


def format_markdown(planet_res: dict[str, Any], sapience_res: list[dict[str, Any]]) -> str:
    lines = [
        "# Speculative Planet, Biosphere & Sapience Report",
        "",
        "## 1. Planetary Abiotic Audit",
        f"- **Habitable Zone:** {planet_res['habitable_zone_au'][0]} to {planet_res['habitable_zone_au'][1]} AU "
        f"(In HZ: **{'YES' if planet_res['in_habitable_zone'] else 'NO'}**)",
        f"- **Orbital Year:** {planet_res['orbital_period_earth_days']} Earth days",
        f"- **Surface Gravity:** {planet_res['surface_gravity_g']} g",
        f"- **Density:** {planet_res['density_g_cm3']} g/cm3 "
        f"(Iron Core / Magnetic Field Viable: **{'YES' if planet_res['iron_core_magnetic_field_viable'] else 'WARNING: TOO LOW'}**)",
        f"- **Tidal Multiplier (vs. Earth):** {planet_res['tidal_multiplier_vs_earth']}x",
        f"- **Pigmentation Note:** {planet_res['photosynthesis_pigment_hint']}",
        f"- **Ocean Chemistry:** {planet_res['ocean_chemistry_note']}",
        "",
    ]

    if sapience_res:
        lines.append("## 2. Sapience Candidate Evaluation")
        lines.append("")
        for c in sapience_res:
            lines.extend([
                f"### {c['creature_name']} — {c['sapience_score_pct']}% ({c['passed']})",
                f"- **Verdict:** {c['verdict']}",
                f"- **Square-Cube Surface/Volume Multiplier:** {c['square_cube_sa_vol_multiplier']}x",
                "- **Failed Checks:** "
                + (", ".join(k for k, v in c["checks"].items() if not v) or "None"),
                "",
            ])
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Calculate planetary habitability, tidal/gravity constraints, and sapience viability."
    )
    parser.add_argument("--input", required=True, help="Path to planet/biosphere JSON file")
    parser.add_argument("--json", action="store_true", help="Output raw JSON instead of Markdown")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    planet_res = compute_planetary_metrics(payload.get("planet", payload))
    candidates = [evaluate_sapience_candidate(c) for c in payload.get("sapience_candidates", [])]

    if args.json:
        print(json.dumps({"planet": planet_res, "sapience_candidates": candidates}, indent=2))
    else:
        print(format_markdown(planet_res, candidates))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
