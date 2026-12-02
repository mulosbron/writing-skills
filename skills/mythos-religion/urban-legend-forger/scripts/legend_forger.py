#!/usr/bin/env python3
"""Regional Urban Legend & Cultural Mutation Generator."""

import argparse
import json
import random
from pathlib import Path
from typing import Any, Dict, Optional


SETTINGS = {
    "forest": {
        "place": "The ancient, unmapped dense forest north of town",
        "gap": "Because the depths of the forest were never mapped and mist cuts visibility, no one can prove what is or is not there.",
    },
    "lake": {
        "place": "A cold crater lake whose bottom cannot be seen, and its reedy shores",
        "gap": "Because of underwater currents and dark depth, the lake bed has never been surveyed.",
    },
    "asylum": {
        "place": "The old hilltop asylum, closed decades ago but still standing",
        "gap": "Those who enter the sealed lower floors either say they saw nothing or swear they heard voices.",
    },
    "city": {
        "place": "Shuttered empty shops and old basements in the city center",
        "gap": "What is inside each of hundreds of closed shops can never be fully checked.",
    },
}

DARK_TEMPLATES = [
    {
        "title": "The Green-Cloaked Mother",
        "entity": "The silhouette of an old woman with thin, pale fingers, searching for her child lost in the forest",
        "kernel": "A child who vanished in the forest during a famine years ago and was never found",
        "taboo": "Fear of leaving children unsupervised at night and a prejudice that blames poor strangers",
        "evolution": "Once a serious curfew warning; now a dare young people play at the forest's edge.",
    },
    {
        "title": "The Living Hide (The Husk Under the Water)",
        "entity": "A rare water cryptid that looks like a wide sheet of hide with toothed edges opening in the water",
        "kernel": "Fishers who drowned in the river but whose bodies were carried off by the current and never found",
        "taboo": "Awareness that humans cannot fully conquer nature, and a taboo against entering deep water alone",
        "evolution": "Fishers still avoid rowing on the lake after sunset.",
    },
    {
        "title": "The Night Physicians",
        "entity": "Silent silhouettes of surgeons in long coats who abduct lone walkers on misty nights",
        "kernel": "Illegal cadaver theft and disappearances allowed by legal loopholes in an earlier era",
        "taboo": "Deep social distrust of powerful institutions exploiting marginal and unprotected groups",
        "evolution": "Over time it merged with rumors of secret state vehicles and closed hospitals.",
    },
]

POSITIVE_TEMPLATES = [
    {
        "title": "The Silent Guide with the Lantern",
        "entity": "A ghost who walks with a pale lantern before children lost in mist or dark and brings them to the town boundary",
        "kernel": "An old night watchman who froze to death while rescuing a lost child on a stormy night",
        "taboo": "Reinforces the community's value of protecting the weak and watching over guests",
        "evolution": "Families tell children this story so they will not fear the dark.",
    },
    {
        "title": "The Healing Stones of the Lake",
        "entity": "Smooth stones that rest mind and soul, found in the lake's depths only by those who dive with honest intent",
        "kernel": "Natural, mineral-rich hot springs on the lake shore",
        "taboo": "The belief that those who search for stones greedily return empty-handed (a lesson in moderation)",
        "evolution": "It became a local ritual in which travelers and the weary silently make a wish on the shore.",
    },
]

MUTATION_RULES = {
    "imperial-monotheism": "An expansionist monotheistic religion forces the local being into an 'angel or devil' binary, turning the old nature spirit into a heretical demon or a saint's miracle.",
    "urban-modernization": "The rural forest/lake motif is adapted to dark streets, empty basements, or a mysterious vehicle passing at night in the modern city.",
    "neighboring-culture": "The core ritual is kept, but the being's look and warning are rewritten to the neighboring culture's own local taboos (e.g. mirror/school/hospitality).",
}


def forge_legend(
    tone: str = "dark",
    setting: str = "forest",
    mutate_to: Optional[str] = None,
    seed: int = 42,
) -> Dict[str, Any]:
    rng = random.Random(seed)
    pool = DARK_TEMPLATES if tone == "dark" else POSITIVE_TEMPLATES
    base = rng.choice(pool)
    site = SETTINGS[setting]

    legend: Dict[str, Any] = {
        "title": base["title"],
        "tone": tone,
        "setting": site["place"],
        "entity_form": base["entity"],
        "historical_kernel": base["kernel"],
        "taboo_or_bias": base["taboo"],
        "unfalsifiable_gap": site["gap"],
        "usage_evolution": base["evolution"],
    }

    if mutate_to:
        legend["cultural_mutation"] = {
            "target_context": mutate_to,
            "mutation_effect": MUTATION_RULES.get(
                mutate_to,
                f"As the legend is carried to the '{mutate_to}' context, it is reshaped by local geography and dominant moral rules.",
            ),
        }

    return legend


def render_markdown(data: Dict[str, Any]) -> str:
    lines = [
        f"# Urban Legend: {data['title']}",
        "",
        f"- **Tone:** `{data['tone']}`",
        f"- **Physical Site:** {data['setting']}",
        f"- **Being / Cryptid Form:** {data['entity_form']}",
        f"- **Kernel of Real Events:** {data['historical_kernel']}",
        f"- **Taboo / Social Prejudice:** {data['taboo_or_bias']}",
        f"- **Unfalsifiable Gap:** {data['unfalsifiable_gap']}",
        f"- **Evolution of Use:** {data['usage_evolution']}",
    ]
    if data.get("cultural_mutation"):
        m = data["cultural_mutation"]
        lines.extend([
            "",
            "## Cultural Mutation Simulation",
            "",
            f"- **Target Context:** `{m['target_context']}`",
            f"- **Transformation Effect:** {m['mutation_effect']}",
        ])
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Local urban legend and cultural mutation generator")
    parser.add_argument("--tone", choices=["dark", "positive"], default="dark")
    parser.add_argument("--setting", choices=list(SETTINGS.keys()), default="forest")
    parser.add_argument("--mutate-to", dest="mutate_to", help="Mutation target (e.g. imperial-monotheism, urban-modernization, neighboring-culture)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    parser.add_argument("--output", help="Output file path")
    args = parser.parse_args()

    result = forge_legend(args.tone, args.setting, args.mutate_to, args.seed)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(result)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
