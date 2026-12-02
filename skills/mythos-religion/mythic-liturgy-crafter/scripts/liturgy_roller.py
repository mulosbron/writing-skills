#!/usr/bin/env python3
"""Poetic Mythology, d6 Imagery/Mask Prompts, Chants & In-World Idioms Roller."""

import argparse
import json
import random
from pathlib import Path
from typing import Any, Dict, List


VISUAL_MOTIFS = [
    "A mystic second mask hidden behind a reasonable, calm face (patron of oracles).",
    "An imposing silhouette, shapeless and spidery under heavy cloaks and veils, carrying secret knowledge.",
    "A giant goat or deer bearing an old woman's compassionate face.",
    "A motionless ruler on a splendid but joyless throne in a silent underground palace.",
    "An ordinary-looking dervish whose ten fingers become ten lamps of flame when praying.",
    "A pure geometric symbol/cipher that resembles no living thing and takes a different shape in the beholder's mind.",
]

POETIC_TRUTHS = [
    "If you turn your life into safe checklists alone, you miss becoming wholly fire.",
    "You have no right to kill a small, harmless creature just because you were afraid.",
    "The god does not heed prayers; people carry more offerings to priests to quiet their fear.",
    "The darkness that makes you forget pain does not heal; it only numbs the wound.",
    "Everything that begins must end so that a new dawn can be born.",
    "Great empires fall, but a small village's guardian tree still stands.",
]

ROLE_CHANTS = {
    "death": [
        "This is the chant of the priests of {deity};",
        "All day long they cry to {deity}, yet {deity} does not listen.",
        "Then bring offerings to the priests that their voices may be louder,",
        "So that the shadow of {deity} may not darken our dreams.",
    ],
    "life": [
        "Do not crush the small because you are afraid,",
        "At {deity}'s table there is room for every life.",
        "If your hand is open, plenty returns;",
        "Who takes only safe steps never sees the real fire.",
    ],
    "mystery": [
        "Hidden behind two masks is {deity},",
        "The first speaks to the mind, the second whispers to the soul.",
        "What you think you see is only a veil,",
        "The true name echoes even in the dark.",
    ],
    "storm": [
        "Sailors do not love {deity}, yet they offer gold,",
        "For a storm does not bargain, it only takes its tribute.",
        "What fills the sail and what swallows the boat is the same breath.",
    ],
}


def roll_liturgy(deity: str, role: str = "death", count: int = 3, seed: int = 42) -> Dict[str, Any]:
    rng = random.Random(seed)
    motif = rng.choice(VISUAL_MOTIFS)
    truth = rng.choice(POETIC_TRUTHS)
    chant_lines = [line.format(deity=deity) for line in ROLE_CHANTS.get(role, ROLE_CHANTS["mystery"])]

    idiom_pool = [
        f"{deity} be my witness!",
        f"May you never fall under {deity}'s shadow.",
        f"In {deity}'s name, what is this?",
        f"Even {deity}'s priests would be silent at this.",
        f"Let's set out before {deity}'s mask falls.",
    ]
    rng.shuffle(idiom_pool)

    return {
        "deity": deity,
        "role": role,
        "visual_motif": motif,
        "poetic_truth": truth,
        "liturgical_chant": chant_lines,
        "everyday_idioms": idiom_pool[: max(1, min(count, len(idiom_pool)))],
    }


def render_markdown(data: Dict[str, Any]) -> str:
    lines: List[str] = [
        f"# {data['deity']} - Poetic Mythology and Player Pocket Guide",
        "",
        f"- **Role:** `{data['role']}`",
        f"- **Visual Motif / Mask:** {data['visual_motif']}",
        f"- **Emotional Truth:** \"{data['poetic_truth']}\"",
        "",
        "## In-World Chant / Lament",
        "",
    ]
    for line in data["liturgical_chant"]:
        lines.append(f"> {line}")
    lines.extend(["", "## Everyday Idioms and Oaths", ""])
    for idiom in data["everyday_idioms"]:
        lines.append(f"- \"{idiom}\"")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Poetic pantheon motif, chant skeleton, and idiom generator")
    parser.add_argument("--deity", default="Mung")
    parser.add_argument("--role", choices=list(ROLE_CHANTS.keys()), default="death")
    parser.add_argument("--count", type=int, default=3, help="Number of everyday idioms to generate")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--format", choices=["json", "markdown"], default="markdown")
    parser.add_argument("--output", help="Output file path")
    args = parser.parse_args()

    result = roll_liturgy(args.deity, args.role, args.count, args.seed)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else render_markdown(result)

    if args.output:
        Path(args.output).write_text(rendered, encoding="utf-8")
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
