#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON="${PYTHON:-python3}"  # On Windows, run with PYTHON=python

echo "=== 1. Magic System Auditor ==="
"$PYTHON" "$ROOT_DIR/tools/magic_system_auditor.py" --input "$ROOT_DIR/examples/sample_magic_spec.json"

echo ""
echo "=== 2. Hollow Iceberg Planner ==="
"$PYTHON" "$ROOT_DIR/tools/hollow_iceberg_planner.py" --input "$ROOT_DIR/examples/sample_world_config.json"

echo ""
echo "=== 3. Elemental Matrix Builder (Custom) ==="
"$PYTHON" "$ROOT_DIR/tools/elemental_matrix_builder.py" --model custom --elements "Wind,Water,Fire,Stone,Lightning,Life" --quintessence "Soul"

echo ""
echo "=== 4. POV & Tense Advisor ==="
"$PYTHON" "$ROOT_DIR/tools/pov_tense_advisor.py" --cast-size 4 --genre adult-fantasy --unreliable

echo ""
echo "=== 5. Fantasy Name Generator ==="
"$PYTHON" "$ROOT_DIR/tools/fantasy_name_generator.py" --mode symmetric --count 6
