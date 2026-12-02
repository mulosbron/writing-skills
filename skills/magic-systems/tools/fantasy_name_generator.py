#!/usr/bin/env python3
"""Fantasy Name Generator.

Applies Sanderson's 3 naming techniques (phonetic/linguistic constraint, symmetric
sacred names, and repeated consonants/cultural inspiration).
"""

import argparse
import random
from typing import List

PHONEME_STYLES = {
    "polynesian": {
        "onsets": ["h", "k", "l", "m", "n", "p", "w", ""],
        "vowels": ["a", "e", "i", "o", "u"],
        "codas": [""],
        "syllables": (4, 6),
    },
    "french_inspired": {
        "onsets": ["v", "k", "el", "d", "m", "r", "s", "l", "ch", "br"],
        "vowels": ["e", "a", "i", "o", "au", "en", "ou"],
        "codas": ["", "n", "r", "s", "l", "t"],
        "syllables": (2, 3),
    },
    "steppe_turkic": {
        "onsets": ["k", "t", "b", "d", "s", "y", "g", "ch", "al", "er"],
        "vowels": ["a", "e", "i", "o", "u", "oe"],
        "codas": ["", "r", "n", "k", "l", "t", "z"],
        "syllables": (2, 3),
    },
}


def gen_phonotactic(style: str, count: int, rng: random.Random) -> List[str]:
    cfg = PHONEME_STYLES[style]
    names = []
    for _ in range(count):
        syl_count = rng.randint(*cfg["syllables"])
        parts = []
        for _ in range(syl_count):
            parts.append(rng.choice(cfg["onsets"]) + rng.choice(cfg["vowels"]) + rng.choice(cfg["codas"]))
        names.append("".join(parts).capitalize())
    return names


def gen_symmetric(count: int, rng: random.Random) -> List[str]:
    """Sacred/symmetric names (e.g. the Roshar / Vorin symmetry tradition)."""
    consonants = ["k", "l", "n", "r", "s", "t", "v", "h", "d", "m"]
    vowels = ["a", "e", "i", "o", "u"]
    names = []
    for _ in range(count):
        c1, c2 = rng.choice(consonants), rng.choice(consonants)
        v1, v2 = rng.choice(vowels), rng.choice(vowels)
        # Palindromic core: c1 v1 c2 v2 c2 v1 c1 (or the short form)
        if rng.random() < 0.5:
            word = f"{c1}{v1}{c2}{v2}{c2}{v1}{c1}"
        else:
            word = f"{c1}{v1}{c2}{v1}{c1}"
        names.append(word.capitalize())
    return names


def gen_alliterative(count: int, rng: random.Random) -> List[str]:
    """Repeated-consonant technique (linguistic trick)."""
    consonants = ["k", "v", "s", "t", "r", "m", "d", "n"]
    vowels = ["a", "e", "i", "o", "u"]
    endings = ["an", "or", "is", "el", "ar", "en", "um"]
    names = []
    for _ in range(count):
        c = rng.choice(consonants)
        v1, v2 = rng.choice(vowels), rng.choice(vowels)
        names.append(f"{c}{v1}{c}{v2}{rng.choice(endings)}".capitalize())
    return names


def main() -> int:
    parser = argparse.ArgumentParser(description="Generates consistent fantasy names with Sanderson's 3 methods.")
    parser.add_argument("--mode", choices=["phonotactic", "symmetric", "alliterative"], default="phonotactic", help="Naming method")
    parser.add_argument("--style", choices=list(PHONEME_STYLES.keys()), default="polynesian", help="Sound pool for phonotactic mode")
    parser.add_argument("--count", type=int, default=8, help="Number of names to generate")
    parser.add_argument("--seed", type=int, default=42, help="Random seed for reproducibility")
    args = parser.parse_args()

    rng = random.Random(args.seed)
    if args.mode == "phonotactic":
        names = gen_phonotactic(args.style, args.count, rng)
    elif args.mode == "symmetric":
        names = gen_symmetric(args.count, rng)
    else:
        names = gen_alliterative(args.count, rng)

    print(f"# Generated Names (Mode: {args.mode}" + (f", Style: {args.style}" if args.mode == "phonotactic" else "") + ")")
    print("")
    for n in names:
        print(f"- {n}")
    print("")
    print("> Warning (Sanderson's Rule): Always check the names you choose in a search engine to make sure they carry no unwanted meaning or slang in other languages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
