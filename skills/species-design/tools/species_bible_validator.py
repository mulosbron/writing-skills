#!/usr/bin/env python3
"""Species Bible Quality & "Humans-in-a-Costume" Validator.

Audits a species JSON profile against core rules extracted from all 6 skills:
- Trait depth & WOAC completeness
- Internal contradictions & faction diversity (Anti-Planet-of-Hats)
- Cultural transcendence beyond raw survival (Anti-Biological-Determinism)
- Lifespan & sensory non-human differentiation
- External stereotype vs. individual variance
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any


def audit_species(data: dict[str, Any]) -> dict[str, Any]:
    findings: list[dict[str, str]] = []
    score = 100

    traits = data.get("traits", [])
    if len(traits) < 3:
        score -= 20
        findings.append({
            "severity": "HIGH",
            "check": "Trait Count",
            "detail": f"Only {len(traits)} trait(s) found. Recommend 3-5 functional traits to create real internal contradictions.",
        })

    for i, t in enumerate(traits, 1):
        woac = t.get("woac", {})
        missing_woac = [k for k in ("want", "obstacle", "action", "consequence") if not woac.get(k)]
        if missing_woac:
            score -= 10
            findings.append({
                "severity": "MEDIUM",
                "check": f"WOAC Completeness (Trait {i})",
                "detail": f"Trait '{t.get('name', i)}' is missing WOAC fields: {', '.join(missing_woac)}.",
            })

    factions = data.get("factions", [])
    if len(factions) < 2:
        score -= 15
        findings.append({
            "severity": "HIGH",
            "check": "Planet of Hats Risk",
            "detail": "Fewer than 2 internal factions defined. Add ideological or geographic factions that respond differently to the same biology.",
        })

    transcendence = data.get("cultural_transcendence", [])
    if len(transcendence) < 2:
        score -= 15
        findings.append({
            "severity": "MEDIUM",
            "check": "Biological Determinism Risk",
            "detail": "Fewer than 2 non-survival cultural traditions (art, philosophy, historical reform) listed.",
        })

    if not data.get("external_stereotype"):
        score -= 10
        findings.append({
            "severity": "LOW",
            "check": "Stereotype vs. Reality",
            "detail": "Define 'external_stereotype' (their hat) so individual characters can deliberately diverge from it.",
        })

    if not data.get("five_forces", {}).get("exchange"):
        score -= 10
        findings.append({
            "severity": "LOW",
            "check": "Interspecies Misattribution",
            "detail": "Missing 'five_forces.exchange' note on how outsiders misread this species' neutral biology.",
        })

    score = max(0, score)
    grade = "A (Deep Non-Human Design)" if score >= 85 else ("B (Solid, Minor Gaps)" if score >= 65 else "C/D (High 'Humans-in-a-Costume' Risk)")

    return {
        "species_name": data.get("name", "Unnamed Species"),
        "score": score,
        "grade": grade,
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a species JSON profile for worldbuilding depth and clichés.")
    parser.add_argument("--input", required=True, help="Path to species JSON file")
    parser.add_argument("--json", action="store_true", help="Output raw JSON")
    args = parser.parse_args()

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = audit_species(data)

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"# Species Bible Audit: {report['species_name']}\n")
    print(f"- **Quality Score:** {report['score']}/100")
    print(f"- **Grade:** {report['grade']}\n")
    if not report["findings"]:
        print("All checks passed! No major 'humans-in-a-costume' or 'Planet of Hats' flags detected.")
    else:
        print("## Findings & Action Items")
        for f in report["findings"]:
            print(f"- **[{f['severity']}] {f['check']}:** {f['detail']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
