#!/usr/bin/env python3
"""
Awkwords / Lexifer-Inspired Conlang Word & Root Generator.

Supports custom phoneme classes (e.g. C, V, A), optional parenthesized segments
like `CVC(A)` or `(C)V(C)CV`, inline slash choices `(a/i/u)`, and forbidden cluster filtering.
"""

from __future__ import annotations
import argparse
import json
import random
import re


DEFAULT_CLASSES = {
    "C": ["p", "t", "k", "m", "n", "l", "r", "s", "v", "th"],
    "V": ["a", "e", "i", "o", "u"],
    "A": ["a", "i", "en", "ar", "os"],
}


def expand_pattern(pattern: str, classes: dict[str, list[str]], rng: random.Random, optional_prob: float = 0.5) -> str:
    """Expand an Awkwords-style pattern such as 'CVC(A)' or 'CV(C)V'."""
    out: list[str] = []
    i = 0
    while i < len(pattern):
        ch = pattern[i]
        if ch == "(":
            depth = 1
            j = i + 1
            while j < len(pattern) and depth > 0:
                if pattern[j] == "(":
                    depth += 1
                elif pattern[j] == ")":
                    depth -= 1
                j += 1
            inner = pattern[i + 1 : j - 1]
            if "/" in inner:
                # Choice group: pick one option
                out.append(expand_pattern(rng.choice(inner.split("/")), classes, rng, optional_prob))
            else:
                # Optional group: include with optional_prob
                if rng.random() < optional_prob:
                    out.append(expand_pattern(inner, classes, rng, optional_prob))
            i = j
        elif ch in classes:
            out.append(rng.choice(classes[ch]))
            i += 1
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def generate_words(
    pattern: str,
    count: int = 20,
    classes: dict[str, list[str]] | None = None,
    forbidden: list[str] | None = None,
    seed: int | None = None,
    optional_prob: float = 0.5,
) -> list[str]:
    rng = random.Random(seed)
    cls = classes or DEFAULT_CLASSES
    forb = forbidden or []
    words: list[str] = []
    seen: set[str] = set()
    attempts = 0
    max_attempts = count * 30

    while len(words) < count and attempts < max_attempts:
        attempts += 1
        w = expand_pattern(pattern, cls, rng, optional_prob)
        if not w or w in seen:
            continue
        if any(re.search(pat, w) for pat in forb):
            continue
        seen.add(w)
        words.append(w)
    return words


def parse_class_args(class_defs: list[str] | None) -> dict[str, list[str]]:
    classes = dict(DEFAULT_CLASSES)
    if not class_defs:
        return classes
    for item in class_defs:
        if "=" not in item:
            continue
        key, vals = item.split("=", 1)
        classes[key.strip()] = [v.strip() for v in vals.split("/") if v.strip()]
    return classes


def main() -> None:
    parser = argparse.ArgumentParser(description="Awkwords-Style Conlang Word & Root Generator")
    parser.add_argument("--pattern", default="CVC(A)", help="Pattern, e.g. CVC(A), CV(C)V")
    parser.add_argument("--count", type=int, default=15)
    parser.add_argument("--cls", action="append", help="Class definition, e.g. C=p/t/k/m/n/l/r/s")
    parser.add_argument("--forbid", action="append", default=[], help="Forbidden sound sequence (regex), e.g. aa|tt")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()

    classes = parse_class_args(args.cls)
    words = generate_words(args.pattern, args.count, classes, args.forbid, args.seed)
    print(json.dumps({"pattern": args.pattern, "classes": classes, "words": words}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
