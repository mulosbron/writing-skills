#!/usr/bin/env python3
"""Skillset Validator.

Checks the frontmatter rules of every sub-skill SKILL.md (kebab-case name,
description length, 500-line limit, em/en dash ban, reference file existence)
and verifies that the tools run.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def parse_frontmatter(text: str):
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not match:
        return None, text
    fm_block, body = match.group(1), match.group(2)
    meta = {}
    for line in fm_block.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip("'\"")
    return meta, body


def validate_skills() -> int:
    errors = []
    # Sub-skills live directly under the bundle folder, next to tools/ and scripts/.
    skill_dirs = sorted(p.parent for p in ROOT.glob("*/SKILL.md"))
    if not skill_dirs:
        errors.append("No skill folder found.")

    for sdir in skill_dirs:
        content = (sdir / "SKILL.md").read_text(encoding="utf-8")
        lines = content.splitlines()
        if len(lines) > 500:
            errors.append(f"{sdir.name}: SKILL.md is longer than 500 lines ({len(lines)}).")

        if "—" in content or "–" in content:
            errors.append(f"{sdir.name}: forbidden em-dash/en-dash found in SKILL.md.")

        meta, body = parse_frontmatter(content)
        if not meta:
            errors.append(f"{sdir.name}: no valid YAML frontmatter.")
            continue

        name = meta.get("name", "")
        desc = meta.get("description", "")

        if name != sdir.name:
            errors.append(f"{sdir.name}: frontmatter name ('{name}') does not match the folder name.")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) or len(name) > 64:
            errors.append(f"{sdir.name}: invalid kebab-case name: '{name}'.")
        if not desc or len(desc) > 1024:
            errors.append(f"{sdir.name}: description is empty or longer than 1024 characters ({len(desc)}).")
        if not body.strip():
            errors.append(f"{sdir.name}: SKILL.md body is empty.")

        # Check referenced local files
        for ref in re.findall(r"`((?:references|assets|scripts)/[^`]+)`", body):
            ref_path = sdir / ref
            if not ref_path.exists():
                errors.append(f"{sdir.name}: referenced file not found: {ref}")

    # Smoke test the CLI tools
    smoke_cmds = [
        [sys.executable, str(ROOT / "tools/magic_system_auditor.py"), "--input", str(ROOT / "examples/sample_magic_spec.json")],
        [sys.executable, str(ROOT / "tools/hollow_iceberg_planner.py"), "--input", str(ROOT / "examples/sample_world_config.json")],
        [sys.executable, str(ROOT / "tools/elemental_matrix_builder.py"), "--model", "wuxing"],
        [sys.executable, str(ROOT / "tools/pov_tense_advisor.py"), "--cast-size", "3", "--genre", "adult-fantasy"],
        [sys.executable, str(ROOT / "tools/fantasy_name_generator.py"), "--mode", "symmetric", "--count", "5"],
    ]
    env = {**os.environ, "PYTHONUTF8": "1"}
    for cmd in smoke_cmds:
        res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", env=env)
        if res.returncode != 0 or not res.stdout.strip():
            errors.append(f"Tool smoke test failed: {' '.join(cmd)} -> {res.stderr.strip()}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(f"  - {e}")
        return 1

    print(f"VALIDATION PASSED: {len(skill_dirs)} skills and {len(smoke_cmds)} CLI tools passed all tests.")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_skills())
