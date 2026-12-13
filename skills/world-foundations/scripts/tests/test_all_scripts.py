#!/usr/bin/env python3
"""Automated test suite for all Worldbuilding Skillset scripts and JSON files."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import koppen_biome_classifier as climate
import map_tectonics_and_cartography as carto
import economy_and_trade_sim as econ
import harbor_viability_scorer as harbor
import conlang_wordgen as wordgen
import conlang_diachronic_evolver as evolver
import worldbuilding_cli as cli


class TestWorldbuildingSkillset(unittest.TestCase):
    def test_all_json_files_valid(self):
        json_files = list(ROOT.rglob("*.json"))
        self.assertGreaterEqual(len(json_files), 9)
        for jf in json_files:
            with open(jf, "r", encoding="utf-8") as f:
                data = json.load(f)
            self.assertIsInstance(data, dict, f"Invalid JSON root in {jf}")

    def test_koppen_hadley_and_moon(self):
        rf = climate.classify_climate_and_biome(climate.ClimateQuery(latitude=4, coastal_current="warm", wind_direction="onshore"))
        self.assertEqual(rf["koppen_code"], "Af")

        desert = climate.classify_climate_and_biome(climate.ClimateQuery(latitude=22, coastal_current="cold", wind_direction="offshore", rain_shadow=True))
        self.assertEqual(desert["koppen_code"], "BWh")

        fog_desert = climate.classify_climate_and_biome(climate.ClimateQuery(latitude=22, wind_direction="offshore", rain_shadow=True, thin_landmass=True))
        self.assertIn("Fog", fog_desert["koppen_code"])

        mountain = climate.classify_climate_and_biome(climate.ClimateQuery(latitude=10, elevation_m=1500))
        self.assertEqual(mountain["koppen_code"], "H")

        moon = climate.classify_climate_and_biome(climate.ClimateQuery(latitude=10, tidally_locked_moon=True))
        self.assertIn("Moon", moon["koppen_code"])

    def test_cartography_brief(self):
        brief = carto.generate_cartography_brief("Locus", "schematic_roads", ["convergent", "divergent"])
        self.assertEqual(brief["world_name"], "Locus")
        self.assertIn("convergent", brief["tectonic_boundaries"])
        self.assertEqual(len(brief["continent_workflow"]), 8)

    def test_economy_and_currency(self):
        p = econ.compute_market_price(10.0, supply=2, demand=9, utility=8)
        self.assertGreater(p["final_price_silver"], 10.0)
        conv = econ.convert_currency(1, "sari", "banu")
        self.assertEqual(conv["silver_equivalent"], 40.0)
        self.assertEqual(conv["output"], "5.0 banu")

    def test_harbor_scorer(self):
        res = harbor.score_harbor(harbor.HarborInput("Malacca", "strait", 9, 9, 8, 9, 10, is_choke_point=True))
        self.assertGreaterEqual(res["score_100"], 85.0)
        weak = harbor.score_harbor(harbor.HarborInput("Shallow Cove", "coastal_lagoon", 3, 4, 3, 4, 3, ice_free_winter=False))
        self.assertLess(weak["score_100"], 45.0)
        self.assertTrue(len(weak["engineering_notes"]) >= 3)

    def test_conlang_wordgen(self):
        words = wordgen.generate_words("CVC(A)", count=10, forbidden=["aa", "tt"], seed=123)
        self.assertEqual(len(words), 10)
        for w in words:
            self.assertNotIn("aa", w)
            self.assertNotIn("tt", w)

    def test_conlang_diachronic_evolver(self):
        evolved = evolver.evolve_lexicon(["kalati"], ["a > e / _C(i|u)", "V > 0 / _#", "t > th / _#"])
        # kalati -> kaleti -> kalet -> kaleth (second 'a' is before t+i)
        self.assertEqual(evolved[0]["modern"], "kaleth")
        # Overlapping right-context matches (e.g. V_V in 'apapa' -> 'afafa') must both apply
        self.assertEqual(evolver.apply_sound_change("apapa", "p > f / V_V"), "afafa")
        loan = evolver.adapt_loanword("schola", ["sc", "st"], epenthetic_vowel="y")
        self.assertEqual(loan["adapted_loanword"], "yschola")
        demo = evolver.run_demo()
        self.assertIn("Northern", demo["dialects"])
        self.assertIn("Southern", demo["dialects"])

    def test_unified_cli_demo(self):
        out = cli.run_full_demo()
        self.assertEqual(len(out), 7)


if __name__ == "__main__":
    unittest.main()
