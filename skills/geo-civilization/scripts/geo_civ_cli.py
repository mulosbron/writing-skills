#!/usr/bin/env python3
"""
Geo-Civilization unified command line interface (CLI).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent

COMMANDS = {
    "simulate": SCRIPTS_DIR / "empire_simulator.py",
    "score-city": SCRIPTS_DIR / "city_placement_scorer.py",
    "urban-math": SCRIPTS_DIR / "urban_block_calculator.py",
    "mountain-profile": SCRIPTS_DIR / "mountain_region_generator.py",
    "audit-determinism": SCRIPTS_DIR / "determinism_auditor.py",
}


def print_help() -> None:
    print("Usage: python3 scripts/geo_civ_cli.py <command> [args]\n")
    print("Available Commands:")
    print("  simulate           Empire, trade network, and evolutionary specialization simulation")
    print("  score-city         5-era city placement, fall line, and momentum scorer")
    print("  urban-math         Modern city block population, school/hospital/barracks calculator")
    print("  mountain-profile   Mountain formation, climate belts, war logistics, and mythology profile")
    print("  audit-determinism  Geographic determinism and human agency (chicken-and-egg) auditor")
    print("\nFor help on any command: python3 scripts/geo_civ_cli.py <command> --help")


def main() -> None:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print_help()
        sys.exit(0)

    cmd = sys.argv[1]
    if cmd not in COMMANDS:
        print(f"Error: unknown command '{cmd}'.\n")
        print_help()
        sys.exit(1)

    target = COMMANDS[cmd]
    result = subprocess.run([sys.executable, str(target), *sys.argv[2:]], check=False)
    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
