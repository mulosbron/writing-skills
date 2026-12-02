#!/usr/bin/env python3
"""WOAC Biology-to-Culture Engine.

Reads a species JSON profile containing functional biological traits and
generates a structured WOAC (Want-Obstacle-Action-Consequence) culture report,
5-layer cultural mapping, trait-stacking contradiction matrix, 5-forces audit,
and magic classification.
"""

from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
from typing import Any


CULTURAL_LAYERS = [
    ("Survival", "Daily logistics, shelter, movement, and threat avoidance"),
    ("Power", "Who controls the solution to the biological bottleneck holds authority"),
    ("Values", "Behaviors required to avoid extinction become core virtues"),
    ("Worldview", "Gods and cosmology mirror the body or the terrifying absence of its key sense"),
    ("Expression", "Art, language, music, and architecture optimized for the species' senses"),
]

MAGIC_TREATMENTS = {
    "none": "No magic; all cultural pressure derives from mundane biology and environment.",
    "intrinsic": "Intrinsic Magic -> Treat as Biology: run through WOAC with metabolic/sensory costs.",
    "external": "External Magic -> Treat as Geography: run through the Power force (monopolies, territory).",
    "partial": "Partially Intrinsic Magic -> Biological Lottery: creates caste/class hierarchies and control institutions.",
}


def evaluate_lifespan_profile(avg_lifespan: float) -> str:
    if avg_lifespan <= 45:
        return (
            f"Short-lived ({avg_lifespan:.0f} yrs): High urgency, rapid generational turnover, "
            "compressed traditions, intense focus on immediate legacy."
        )
    if avg_lifespan <= 120:
        return (
            f"Human-scale ({avg_lifespan:.0f} yrs): Balanced generational memory; beware of "
            "sliding into human-default pacing unless other traits diverge sharply."
        )
    if avg_lifespan <= 600:
        return (
            f"Long-lived ({avg_lifespan:.0f} yrs): High risk aversion, multi-century craft mastery "
            "or serial careers, intolerance for prolonged serfdom, slow institutional change."
        )
    return (
        f"Deep-time / Near-immortal ({avg_lifespan:.0f} yrs): Short-lived species feel like "
        "mayflies; attachment is cautious, death feels abstract, memory preservation becomes critical."
    )


def build_report(data: dict[str, Any]) -> str:
    name = data.get("name", "Unnamed Species")
    habitat = data.get("habitat", "Unspecified habitat")
    avg_lifespan = float(data.get("avg_lifespan_years", 80))
    magic_type = str(data.get("magic_type", "none")).lower()
    traits = data.get("traits", [])
    external_stereotype = data.get("external_stereotype", "Not defined")
    non_survival_traditions = data.get("cultural_transcendence", [])

    lines: list[str] = [
        f"# Biology-to-Culture WOAC Report: {name}",
        "",
        f"- **Primary Habitat:** {habitat}",
        f"- **Lifespan Profile:** {evaluate_lifespan_profile(avg_lifespan)}",
        f"- **Magic Classification:** {MAGIC_TREATMENTS.get(magic_type, MAGIC_TREATMENTS['none'])}",
        "",
        "## 1. Biological Traits & WOAC Cycles",
        "",
    ]

    if not traits:
        lines.append("_No biological traits provided. Add 3-5 functional traits to run the engine._")
    else:
        for idx, t in enumerate(traits, 1):
            t_name = t.get("name", f"Trait {idx}")
            gives = t.get("gives", "TBD")
            costs = t.get("costs", "TBD")
            experience = t.get("unique_experience", "TBD")
            woac = t.get("woac", {})
            layers = t.get("layers", {})

            lines.extend([
                f"### Trait {idx}: {t_name}",
                f"- **Gives (vs. humans):** {gives}",
                f"- **Costs (vs. humans):** {costs}",
                f"- **Unique Reality Experience:** {experience}",
                "",
                "**WOAC Cycle:**",
                f"1. **Want:** {woac.get('want', '[Define core biological/survival need]')}",
                f"2. **Obstacle:** {woac.get('obstacle', '[Define constraint created by body/environment]')}",
                f"3. **Action:** {woac.get('action', '[Define behavioral/social/tech adaptation]')}",
                f"4. **Consequence:** {woac.get('consequence', '[Define permanent cultural ripple]')}",
                "",
                "**5 Cultural Layers Affected:**",
            ])
            for layer_name, hint in CULTURAL_LAYERS:
                val = layers.get(layer_name.lower(), f"[Derive: {hint}]")
                lines.append(f"- **{layer_name}:** {val}")
            lines.append("")

    lines.extend([
        "## 2. Trait-Stacking Contradiction Matrix (Story Engine)",
        "",
    ])
    if len(traits) < 2:
        lines.append("_Add at least 2 traits to generate internal cultural contradictions._")
    else:
        lines.append("| Trait Pair | Potential Friction / Tension | Faction Divergence Prompt |")
        lines.append("| :--- | :--- | :--- |")
        for a, b in itertools.combinations(traits, 2):
            an = a.get("name", "Trait A")
            bn = b.get("name", "Trait B")
            friction = (
                f"Does '{an}'s survival action ({a.get('woac', {}).get('action', 'action A')}) "
                f"threaten '{bn}'s constraint ({b.get('costs', 'cost B')})?"
            )
            prompt = f"Faction 1 prioritizes {an}; Faction 2 prioritizes {bn}."
            lines.append(f"| {an} vs. {bn} | {friction} | {prompt} |")
    lines.append("")

    forces = data.get("five_forces", {})
    lines.extend([
        "## 3. Connection to the 5 Forces",
        "",
        f"- **Environment:** {forces.get('environment', 'Trace body + regional climate + universal planetary pressures.')}",
        f"- **Power:** {forces.get('power', 'Identify who controls the biological bottleneck.')}",
        f"- **Belief:** {forces.get('belief', 'Define gods as mirrors or terrifying absences of the body.')}",
        f"- **Exchange (Misattribution Risk):** {forces.get('exchange', 'Identify neutral biological habits outsiders misread as hostile, plus the resulting pidgin/broker class.')}",
        f"- **Legacy (Memory Biology):** {forces.get('legacy', 'Define how memory/lifespan shapes myth vs. unforgiving record.')}",
        "",
        "## 4. Anti-Cliche & Cultural Transcendence Audit",
        "",
        f"- **External Stereotype ('Their Hat'):** {external_stereotype}",
        f"- **Non-Survival Cultural Traditions Count:** {len(non_survival_traditions)}",
    ])

    if len(non_survival_traditions) < 2:
        lines.append(
            "- **Warning (Biological Determinism Risk):** Add at least 2 art movements, "
            "philosophies, or historical reforms that evolved beyond raw survival."
        )
    else:
        for trad in non_survival_traditions:
            lines.append(f"  - {trad}")

    lines.extend([
        "- **Human Substitution Test:** Review each WOAC consequence above. If a human culture "
        "could have produced the exact same institution without this body, push the biology harder.",
    ])

    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Run the Biology-to-Culture WOAC Engine on a species JSON file."
    )
    parser.add_argument("--input", required=True, help="Path to species JSON file")
    parser.add_argument("--output", help="Optional path to write Markdown report")
    args = parser.parse_args()

    in_path = Path(args.input)
    data = json.loads(in_path.read_text(encoding="utf-8"))
    report = build_report(data)

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(report, encoding="utf-8")
        print(f"WOAC culture report written to {out_path}")
    else:
        print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
