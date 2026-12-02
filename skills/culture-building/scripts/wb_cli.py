#!/usr/bin/env python3
"""
Culture Building Unified Command-Line Tool (wb_cli.py).
Runs every sub-engine (woac, env, class, invention, culinary, precursor, validate) from a single point.
"""

import sys
import woac_engine
import env_culture_sim
import class_mobility_matrix
import invention_loop_builder
import culinary_generator
import precursor_architect
import validate_world

COMMANDS = {
    "woac": ("WOAC Forward/Reverse Causality Engine", woac_engine.main),
    "env": ("Environmental Pressure -> 6 Culture Layers Simulator", env_culture_sim.main),
    "class": ("Weber Stratification & 5 Up/Down Engine", class_mobility_matrix.main),
    "invention": ("7-Step Invention and Institution Loop Builder", invention_loop_builder.main),
    "culinary": ("Culinary Culture and Material Life Generator", culinary_generator.main),
    "precursor": ("Precursor and Deep History Designer", precursor_architect.main),
    "validate": ("World JSON Coherence Validator", validate_world.main),
}


def print_help() -> None:
    print("Usage: python3 scripts/wb_cli.py <command> [arguments...]\n")
    print("Available commands:")
    for cmd, (desc, _) in COMMANDS.items():
        print(f"  {cmd:<12} {desc}")
    print("\nSubcommand help: python3 scripts/wb_cli.py <command> --help")


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print_help()
        return 0
    cmd = sys.argv[1]
    if cmd not in COMMANDS:
        print(f"Unknown command: {cmd}\n", file=sys.stderr)
        print_help()
        return 2
    _, fn = COMMANDS[cmd]
    return fn(sys.argv[2:])


if __name__ == "__main__":
    sys.exit(main())
