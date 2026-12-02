#!/usr/bin/env python3
"""Unified CLI wrapper for the Species Design & Speculative Biology Skillset."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

COMMANDS = {
    "woac": ROOT / "biology-to-culture-engine/scripts/woac_culture_engine.py",
    "planet": ROOT / "speculative-biosphere-evolution/scripts/planet_biosphere_calc.py",
    "lifespan": ROOT / "non-human-ecology-and-life-stages/scripts/lifespan_demographics_sim.py",
    "redesign": ROOT / "classic-race-redesign-and-twist/scripts/trope_subversion_generator.py",
    "interspecies": ROOT / "interspecies-politics-and-demographics/scripts/interspecies_matrix_tool.py",
    "validate": ROOT / "tools/species_bible_validator.py",
}


def print_help() -> None:
    print("Species Design & Speculative Biology Skillset CLI\n")
    print("Usage: python3 tools/skillset_cli.py <command> [options]\n")
    print("Available commands:")
    print("  woac          Run the Biology-to-Culture WOAC Engine")
    print("  planet        Calculate planetary habitability, tides, gravity & sapience viability")
    print("  lifespan      Simulate life-stage, aging & demographic pacing")
    print("  redesign      Generate classic fantasy race redesign & twist frameworks")
    print("  interspecies  Analyze interspecies conflict, communication & hybrid projections")
    print("  validate      Audit a species JSON profile against anti-cliché rules")
    print("\nPass --help after any command for specific arguments (e.g., skillset_cli.py woac --help).")


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print_help()
        return 0

    cmd = sys.argv[1]
    if cmd not in COMMANDS:
        print(f"Unknown command: '{cmd}'\n", file=sys.stderr)
        print_help()
        return 1

    script_path = COMMANDS[cmd]
    proc = subprocess.run([sys.executable, str(script_path), *sys.argv[2:]])
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())
