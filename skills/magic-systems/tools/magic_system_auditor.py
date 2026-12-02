#!/usr/bin/env python3
"""Magic System Auditor.

Audits a magic system JSON definition against Sanderson's Laws, Jed Herne's 6
Mistakes, the 8 Limitation Types, Triangle of Story integration, and
anthropological originality, and produces a scored report.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

VALID_LIMITATION_TYPES = {
    "resource_dependence": "Resource Dependence",
    "physical_mental_cost": "Physical/Mental Cost",
    "innate_ability": "Innate Ability",
    "knowledge_skill": "Knowledge and Skill",
    "cultural_legal": "Cultural/Legal Restriction",
    "magical_interference": "Magical Interference",
    "time_place": "Time/Place Restriction",
    "binding_agreement": "Binding Agreement",
}


def audit_magic_system(spec: Dict[str, Any]) -> Dict[str, Any]:
    findings: List[Dict[str, str]] = []
    score = 100

    name = spec.get("name", "Unnamed Magic System")
    hardness = str(spec.get("hardness", "hard")).lower()
    solves_climax = bool(spec.get("solves_major_climax", False))
    foreshadowed = bool(spec.get("rules_foreshadowed_in_text", False))

    # 1. Sanderson's First Law (foreshadowing / deus ex machina)
    if solves_climax and not foreshadowed:
        score -= 20
        findings.append({
            "severity": "CRITICAL",
            "rule": "Sanderson's First Law (Foreshadowing)",
            "issue": "Magic resolves the final conflict, but its rules are not shown in the text beforehand.",
            "fix": "Prove the rule used in the finale to the reader with a tense scene in the first 2 acts.",
        })
    elif hardness == "soft" and solves_climax:
        score -= 15
        findings.append({
            "severity": "HIGH",
            "rule": "Soft Magic + Climax Resolution Risk",
            "issue": "Soft magic that directly resolves the climax can feel like 'deus ex machina'.",
            "fix": "Use soft magic for atmosphere/threat; resolve the finale with the character's previously established tools.",
        })

    # 2. Sanderson's Second Law & Jed Herne Mistake #2 (8 limitation types)
    limitations = spec.get("limitation_types", [])
    valid_lims = [lim for lim in limitations if lim in VALID_LIMITATION_TYPES]
    if len(valid_lims) < 2:
        score -= 18
        findings.append({
            "severity": "CRITICAL",
            "rule": "Sanderson's Second Law / Mistake #2 (Missing Limitations)",
            "issue": f"Only {len(valid_lims)} limitation type(s) defined. High risk of an overpowered (OP) system.",
            "fix": "Add at least 2-3 of the 8 limitation types (e.g. resource dependence + cultural ban + cost).",
        })
    elif valid_lims == ["innate_ability"] or set(valid_lims) == {"innate_ability", "knowledge_skill"}:
        score -= 8
        findings.append({
            "severity": "MEDIUM",
            "rule": "Limitation Originality",
            "issue": "Only 'innate ability' and 'training' are used; these are the most cliched limitations.",
            "fix": "Add a time/place restriction, magical interference, a binding agreement, or an identity cost.",
        })

    # Exhaustion trap check
    costs = [str(c).lower() for c in spec.get("costs", [])]
    if costs and all(("exhaust" in c or "fatigue" in c or "tired" in c) for c in costs):
        score -= 8
        findings.append({
            "severity": "MEDIUM",
            "rule": "Exhaustion Trap",
            "issue": "The only cost is bodily fatigue, which risks being stretched arbitrarily to suit the plot.",
            "fix": "Add a measurable resource, a permanent mark, an economic price, or a mental/social cost.",
        })

    # 3. Mistake #5: Sloppy Buffet
    unrelated_branches = int(spec.get("unrelated_power_branches", 1))
    if unrelated_branches >= 4:
        score -= 15
        findings.append({
            "severity": "HIGH",
            "rule": "Sanderson's Third Law / Mistake #5 (Sloppy Buffet Problem)",
            "issue": f"{unrelated_branches} unrelated power branches. The system risks being 'an ocean an inch deep'.",
            "fix": "Prune unrelated branches; derive 3-4 consistent extensions from a single core principle.",
        })

    # 4. Mistake #1: Everything's a Nail
    uses = spec.get("creative_applications", [])
    if len(uses) < 2:
        score -= 10
        findings.append({
            "severity": "MEDIUM",
            "rule": "Mistake #1 (Everything's a Nail)",
            "issue": "The variety of creative uses across places/conditions is not documented.",
            "fix": "Plan at least 3 scenes where the same rule is used differently in an enclosed space, a social scene, and a defensive moment.",
        })

    # 5. Mistake #4: Triangle of Story integration
    triangle = spec.get("triangle_of_story", {})
    triangle_keys = ["hard_choice", "character_growth", "interpersonal_conflict", "societal_impact", "unique_set_pieces"]
    missing_tri = [k for k in triangle_keys if not triangle.get(k)]
    if missing_tri:
        penalty = min(15, len(missing_tri) * 3)
        score -= penalty
        findings.append({
            "severity": "HIGH" if len(missing_tri) >= 3 else "MEDIUM",
            "rule": "Mistake #4 (Triangle of Story Integration)",
            "issue": f"Missing integration areas: {', '.join(missing_tri)}",
            "fix": "Tie magic to the character's hard moral choices, social status, and thematic conflict.",
        })

    # 6. Mistake #6: Instant Mastery
    if not spec.get("level_10_mentor_or_antagonist_shown", False):
        score -= 7
        findings.append({
            "severity": "LOW",
            "rule": "Mistake #6 (Curiosity Loop / Level 10 Ceiling)",
            "issue": "No master/antagonist showing the magic's upper limit (Level 10) is planned early.",
            "fix": "Show the ceiling through a side character in the first chapters and contrast it with the Level 1 hero.",
        })

    # 7. World-logic countermeasure test (A Critical Dragon)
    if not spec.get("world_countermeasures"):
        score -= 10
        findings.append({
            "severity": "MEDIUM",
            "rule": "World-Logic Stress Test (Countermeasures)",
            "issue": "No weapon/armor/legal countermeasures developed by society or enemies against this magic.",
            "fix": "Add in-world adaptations, e.g. wooden/resin-hardened leather armor where metal magic exists.",
        })

    # 8. Anthropological originality score (bonus / informational)
    anthro = spec.get("anthropological_pillars", {})
    anthro_count = sum(1 for k in ["mundane_use", "distributed_expertise", "relational_power", "social_morality"] if anthro.get(k))

    score = max(0, min(100, score))
    grade = "A (Publication Ready)" if score >= 85 else "B (Solid, Minor Revision)" if score >= 70 else "C (Structural Revision Needed)" if score >= 50 else "D (Redesign Recommended)"

    return {
        "system_name": name,
        "hardness": hardness,
        "score": score,
        "grade": grade,
        "valid_limitations": [VALID_LIMITATION_TYPES[l] for l in valid_lims],
        "anthropological_depth_count": anthro_count,
        "findings": findings,
    }


def render_markdown(report: Dict[str, Any]) -> str:
    lines = [
        f"# Magic System Audit Report: {report['system_name']}",
        "",
        f"- **Overall Score:** {report['score']} / 100 ({report['grade']})",
        f"- **Spectrum:** {report['hardness']}",
        f"- **Active Limitation Types ({len(report['valid_limitations'])}):** {', '.join(report['valid_limitations']) or 'None'}",
        f"- **Anthropological Originality Pillars:** {report['anthropological_depth_count']} / 4",
        "",
        "## Findings and Revision Suggestions",
        "",
    ]
    if not report["findings"]:
        lines.append("No critical structural error found. You can move on to scene-level foreshadowing tests.")
    else:
        for idx, item in enumerate(report["findings"], 1):
            lines.append(f"{idx}. **[{item['severity']}] {item['rule']}**")
            lines.append(f"   - *Issue:* {item['issue']}")
            lines.append(f"   - *Fix:* {item['fix']}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Audits a magic system JSON file with Sanderson's Laws and the 6 Mistakes criteria.")
    parser.add_argument("--input", required=True, help="Magic system JSON file path")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown", help="Output format")
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        return 1

    with path.open("r", encoding="utf-8") as f:
        spec = json.load(f)

    report = audit_magic_system(spec)
    if args.format == "json":
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(render_markdown(report))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
