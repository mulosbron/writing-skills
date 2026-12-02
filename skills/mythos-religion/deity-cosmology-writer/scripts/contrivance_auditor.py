#!/usr/bin/env python3
"""Pantheon Plot Contrivance & Bloat Auditor."""

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List


CORE_14_DOMAINS = {
    "Life", "Light", "Nature", "Order", "Peace", "Grave", "War",
    "Twilight", "Arcana", "Knowledge", "Forge", "Tempest", "Trickery", "Death",
}


def audit_pantheon(data: Dict[str, Any]) -> Dict[str, Any]:
    deities = data.get("deities", [])
    model = data.get("model", "unknown")
    non_intervention = (data.get("non_intervention_rule") or "").strip()
    idioms = data.get("idioms", [])

    issues: List[Dict[str, str]] = []
    score = 100

    # 1. Bloat check
    if model != "kami-local" and len(deities) > 20:
        issues.append({
            "severity": "HIGH",
            "category": "Pantheon Bloat",
            "detail": f"{len(deities)} gods found. Hard for players to remember; consider reducing to a 2-3 god aspect model or a 3-6-9 hierarchy.",
        })
        score -= 25
    elif model == "dual-dichotomy" and len(deities) > 3:
        issues.append({
            "severity": "MEDIUM",
            "category": "Model Deviation",
            "detail": "2-3 main gods are recommended for the dual-dichotomy model.",
        })
        score -= 10

    # 2. Non-intervention / Plot Contrivance check
    if len(non_intervention) < 25:
        issues.append({
            "severity": "HIGH",
            "category": "Plot Contrivance Risk",
            "detail": "No adequate non-intervention rule (non_intervention_rule) defined. 'Why don't the other gods help?' will strain the plot.",
        })
        score -= 30

    # 3. Domain overlap & coverage check
    domain_counts: Counter = Counter()
    missing_motivation = []
    for d in deities:
        for dom in d.get("domains", []):
            domain_counts[dom] += 1
        if not d.get("worship_motivation"):
            missing_motivation.append(d.get("name", "Unnamed"))

    overlaps = {dom: cnt for dom, cnt in domain_counts.items() if cnt >= 4 and model != "kami-local"}
    if overlaps:
        issues.append({
            "severity": "MEDIUM",
            "category": "Domain Overlap",
            "detail": f"Too many gods share the same domain: {overlaps}. Merge twin gods or split them into aspects.",
        })
        score -= 15

    covered = set(domain_counts.keys()) & CORE_14_DOMAINS
    missing_domains = sorted(CORE_14_DOMAINS - covered)
    if missing_domains and model in {"dual-dichotomy", "pyramid-369"}:
        issues.append({
            "severity": "LOW",
            "category": "Missing RPG Domains",
            "detail": f"Classic RPG domains not covered: {', '.join(missing_domains)}",
        })
        score -= 10

    # 4. Worship motivation check
    if missing_motivation:
        issues.append({
            "severity": "LOW",
            "category": "Missing Worship Motivation",
            "detail": f"Gods with no stated reason why people worship them: {', '.join(missing_motivation[:5])}",
        })
        score -= 10

    # 5. Table flavor / idioms check
    if len(idioms) < 2:
        issues.append({
            "severity": "LOW",
            "category": "Missing In-World Language",
            "detail": "Adding at least 2-3 everyday oaths/idioms brings the pantheon to life at the table.",
        })
        score -= 5

    score = max(0, score)
    grade = "A (Table Ready)" if score >= 85 else "B (Good, Minor Fixes)" if score >= 70 else "C (Revision Needed)"

    return {
        "pantheon_name": data.get("name", "Unnamed Pantheon"),
        "model": model,
        "deity_count": len(deities),
        "covered_core_domains": len(covered),
        "total_core_domains": len(CORE_14_DOMAINS),
        "health_score": score,
        "grade": grade,
        "issues": issues,
    }


def render_markdown(report: Dict[str, Any]) -> str:
    lines = [
        f"# Pantheon Audit Report: {report['pantheon_name']}",
        "",
        f"- **Model:** `{report['model']}`",
        f"- **Number of Gods:** {report['deity_count']}",
        f"- **RPG Domain Coverage:** {report['covered_core_domains']} / {report['total_core_domains']}",
        f"- **Health Score:** **{report['health_score']} / 100** ({report['grade']})",
        "",
        "## Findings and Suggestions",
        "",
    ]
    if not report["issues"]:
        lines.append("- No critical plot contrivance or bloat found.")
    else:
        for item in report["issues"]:
            lines.append(f"- **[{item['severity']}] {item['category']}:** {item['detail']}")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Audits a pantheon JSON file for bloat and plot contrivance")
    parser.add_argument("--input", required=True, help="Pantheon JSON file to audit")
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    parser.add_argument("--output", help="Output file path")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = audit_pantheon(data)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(report)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
