#!/usr/bin/env python3
"""Point of View (POV) and Tense Advisor.

Recommends the most suitable POV + tense combination by cast size, genre,
info-dump needs, mystery/suspense, and unreliable-narrator preference, based on
the decision rules in Brandon Sanderson's POV & Tense lecture.
"""

import argparse


def advise_pov(cast_size: int, genre: str, infodump_heavy: bool, unreliable: bool, suspense_over_mystery: bool) -> str:
    notes = []

    if suspense_over_mystery and not unreliable:
        pov = "True Omniscient (Third Person)"
        notes.append("Build high suspense by showing every character's intent without hiding information from the reader (e.g. Dune).")
    elif cast_size >= 3:
        pov = "Third Limited"
        notes.append("With 3+ POV casts, repeating character names keeps things clear and blends different voices in one tone.")
        if unreliable:
            notes.append("For an unreliable narrator, build a constant, exaggerated contradiction between what the character thinks and does (e.g. Mat Cauthon).")
    else:
        if unreliable:
            pov = "After-the-Fact First or Frame Story"
            notes.append("Leave early signifiers that the narrator may distort events to justify themselves (e.g. Name of the Wind).")
            notes.append("Caution: this form gives away that the narrator survives to the end of the story.")
        elif infodump_heavy:
            pov = "Intimate First or Storyteller Omniscient"
            notes.append("A strong/humorous first-person narrator voice turns the info-dump into an entertaining characterization moment.")
        else:
            pov = "Intimate First" if genre == "ya" else "Third Limited"

    if genre == "ya":
        tense = "Present Tense (60-70% YA standard) or Past Tense"
    else:
        tense = "Past Tense (80-90% adult fantasy/SF standard)"

    if cast_size >= 2 and genre != "ya":
        notes.append("Optional style contrast: use present tense for a single POV that perceives the world very differently, and past tense for the others (e.g. Speed of Dark).")

    lines = [
        "# POV and Tense Recommendation Report",
        "",
        f"- **Recommended Point of View (POV):** {pov}",
        f"- **Recommended Tense:** {tense}",
        "",
        "## Rationale and Application Notes",
        "",
    ]
    for n in notes:
        lines.append(f"- {n}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Recommends POV and tense from story parameters.")
    parser.add_argument("--cast-size", type=int, default=3, help="Number of POV characters")
    parser.add_argument("--genre", choices=["adult-fantasy", "adult-scifi", "ya"], default="adult-fantasy", help="Target genre")
    parser.add_argument("--infodump-heavy", action="store_true", help="Set if heavy world/magic exposition is needed")
    parser.add_argument("--unreliable", action="store_true", help="Set if an unreliable narrator will be used")
    parser.add_argument("--suspense-over-mystery", action="store_true", help="Set if open suspense (Dune style) is wanted over mystery")
    args = parser.parse_args()

    print(advise_pov(args.cast_size, args.genre, args.infodump_heavy, args.unreliable, args.suspense_over_mystery))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
