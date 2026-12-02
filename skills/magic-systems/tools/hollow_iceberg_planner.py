#!/usr/bin/env python3
"""Hollow Iceberg Worldbuilding Planner.

Audits the chosen physical/cultural pillars to prevent Worldbuilder's Disease,
limits the focus count to 2-3, and produces a time-budgeted (deadline) plan.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List


def build_iceberg_plan(config: Dict[str, Any]) -> str:
    world_name = config.get("world_name", "Unnamed World")
    story_genre = config.get("story_genre", "Epic Fantasy")
    timebox_days = int(config.get("worldbuilding_deadline_days", 7))
    deep_pillars: List[str] = config.get("deep_pillars", [])
    hollow_hooks: List[str] = config.get("hollow_iceberg_hooks", [])
    primary_world_seed = config.get("recovery_primary_world_seed", "Not specified")
    warnings: List[str] = []

    if len(deep_pillars) > 3:
        warnings.append(
            f"WORLDBUILDER'S DISEASE WARNING: {len(deep_pillars)} deep pillars selected. "
            "Per Sanderson's Third Law, focus on at most 2-3 pillars for the first draft and move the others to the Hollow Iceberg."
        )
    if len(deep_pillars) == 0:
        warnings.append("WARNING: No deep pillar selected. Choose 2 pillars that directly affect the story's conflict.")
    if timebox_days > 21:
        warnings.append(
            f"TIME WARNING: A {timebox_days}-day worldbuilding plan may delay the start of writing. "
            "Moving to writing within 7-14 days and using [PLACEHOLDER] for missing details is recommended."
        )

    active_pillars = deep_pillars[:3]
    deferred_pillars = deep_pillars[3:]

    lines = [
        f"# Hollow Iceberg World Plan: {world_name}",
        "",
        f"- **Genre:** {story_genre}",
        f"- **Planning Deadline:** {timebox_days} days",
        f"- **Tolkien Recovery Seed:** {primary_world_seed}",
        "",
    ]

    if warnings:
        lines.append("## Scope Warnings")
        lines.append("")
        for w in warnings:
            lines.append(f"- {w}")
        lines.append("")

    lines.append("## 1. Full Core (Pillars to Work in Depth)")
    lines.append("")
    for idx, p in enumerate(active_pillars, 1):
        lines.append(f"{idx}. **{p}** -> Detail in 1-2 pages so that it directly affects character decisions and the main conflict.")
    if not active_pillars:
        lines.append("- (None selected yet)")

    lines.append("")
    lines.append("## 2. Hollow Iceberg (One-Sentence Hooks / Assumptions)")
    lines.append("")
    for h in hollow_hooks:
        lines.append(f"- {h} *(Leave only a 1-sentence hook; do not write an encyclopedia)*")
    for d in deferred_pillars:
        lines.append(f"- [DEFERRED] {d} *(Deepen after the first draft if needed)*")

    lines.append("")
    lines.append("## 3. Scene Grounding Check (Dan Wells + Pyramid of Abstraction)")
    lines.append("")
    lines.append("- Use at most 1-3 razor-sharp sensory details on each new location entry.")
    lines.append("- Instead of a long cosmology/history prologue, place the reader directly on a scene anchor (smell, sound, texture).")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Produces a Hollow Iceberg worldbuilding plan.")
    parser.add_argument("--input", required=True, help="World configuration JSON file path")
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    with path.open("r", encoding="utf-8") as f:
        config = json.load(f)

    print(build_iceberg_plan(config))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
