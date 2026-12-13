#!/usr/bin/env python3
"""
Diachronic Conlang Sound Change Applier (SCA), Dialect Splitter & Loanword Adapter.

Implements the historical linguistics methodology from Tommy Snano's guide:
- Regular sound changes applied consistently in chronological order
  (e.g. kalati -> kelati -> kelet -> keleth)
- Dialect divergence from a common evolved form (e.g. Northern kelef vs Southern kyeleth)
- Loanword phonotactic adaptation (e.g. Latin schola -> Welsh ysgol)
"""

from __future__ import annotations
import argparse
import json
import re


VOWELS = "aeiouAEIOU"
CONSONANTS = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"


def _expand_env_pattern(pattern: str) -> str:
    """Expand phonological shorthand V (vowel), C (consonant), # (word boundary)."""
    out = []
    for ch in pattern:
        if ch == "V":
            out.append(f"[{VOWELS}]")
        elif ch == "C":
            out.append(f"[{CONSONANTS}]")
        elif ch == "#":
            out.append("__BOUNDARY__")
        else:
            out.append(ch)
    return "".join(out)


def apply_sound_change(word: str, rule: str) -> str:
    """
    Apply a rule in format: `target > replacement / left_right`
    Use `0` for deletion. Use `#` for word start/end, `V` for vowel, `C` for consonant.
    Examples:
      `a > e / _C(i|u)`   (vowel raising before high vowel)
      `p > f / V_V`       (intervocalic lenition)
      `V > 0 / _#`        (final vowel deletion / apocope)
      `t > th / _#`       (final consonant weakening)
      `k > ky / #_`       (initial palatalization)
    """
    if ">" not in rule:
        return word
    change_part, env_part = (rule.split("/", 1) + ["_"])[:2]
    target, repl = [s.strip() for s in change_part.split(">", 1)]
    if repl == "0":
        repl = ""

    env_part = env_part.strip()
    if "_" not in env_part:
        left_raw, right_raw = "", ""
    else:
        left_raw, right_raw = env_part.split("_", 1)

    target_rx = _expand_env_pattern(target)
    left_rx = _expand_env_pattern(left_raw)
    right_rx = _expand_env_pattern(right_raw)

    # Handle word boundaries cleanly
    anchor_start = left_rx.startswith("__BOUNDARY__")
    left_rx = left_rx.replace("__BOUNDARY__", "")
    anchor_end = right_rx.endswith("__BOUNDARY__")
    right_rx = right_rx.replace("__BOUNDARY__", "")

    prefix = "^" if anchor_start else ""
    suffix = "$" if anchor_end else ""

    # Use a lookahead for the right context so overlapping matches (e.g. V_V in 'apapa') are not skipped
    full_rx = f"({prefix}{left_rx})({target_rx})(?={right_rx}{suffix})"
    return re.sub(full_rx, lambda m: m.group(1) + repl, word)


def evolve_lexicon(proto_words: list[str], rules: list[str]) -> list[dict]:
    results = []
    for w in proto_words:
        history = [w]
        curr = w
        for r in rules:
            nxt = apply_sound_change(curr, r)
            if nxt != curr:
                history.append(f"{nxt}  [{r}]")
                curr = nxt
        results.append({"proto": w, "modern": curr, "trace": history})
    return results


def split_dialects(base_words: list[str], dialect_rules: dict[str, list[str]]) -> dict[str, dict[str, str]]:
    out: dict[str, dict[str, str]] = {}
    for dialect_name, rules in dialect_rules.items():
        mapping = {}
        for w in base_words:
            curr = w
            for r in rules:
                curr = apply_sound_change(curr, r)
            mapping[w] = curr
        out[dialect_name] = mapping
    return out


def adapt_loanword(word: str, forbidden_initial_clusters: list[str], epenthetic_vowel: str = "y") -> dict:
    """Adapt a borrowed word to the recipient language's phonotactics (e.g. Latin -> Welsh)."""
    adapted = word
    applied = []
    for cl in forbidden_initial_clusters:
        if adapted.lower().startswith(cl.lower()):
            adapted = epenthetic_vowel + adapted
            applied.append(f"Initial cluster '{cl}' forbidden -> prepended '{epenthetic_vowel}'")
            break
    return {"source_word": word, "adapted_loanword": adapted, "notes": applied or ["No phonotactic repair needed."]}


def run_demo() -> dict:
    proto = ["kalati", "kapatu", "khaliti", "pataki"]
    rules = [
        "kh > k / #_",
        "a > e / _C(i|u)",
        "p > f / V_V",
        "V > 0 / _#",
        "t > th / _#",
    ]
    evolved = evolve_lexicon(proto, rules)
    modern_list = [item["modern"] for item in evolved]
    dialects = split_dialects(
        modern_list,
        {
            "Northern": ["th > f / _#"],
            "Southern": ["k > ky / #_"],
        },
    )
    loanwords = [
        adapt_loanword("schola", ["sc", "st", "sp", "sk"], epenthetic_vowel="y"),
        adapt_loanword("stabellum", ["sc", "st", "sp", "sk"], epenthetic_vowel="e"),
    ]
    return {"evolved_lexicon": evolved, "dialects": dialects, "loanword_adaptations": loanwords}


def main() -> None:
    parser = argparse.ArgumentParser(description="Diachronic Sound Change, Dialect, and Loanword Engine")
    parser.add_argument("--demo", action="store_true", help="Run the built-in historical linguistics demo")
    parser.add_argument("--words", nargs="+", help="Proto-language roots, e.g. kalati kapatu")
    parser.add_argument("--rule", action="append", default=[], help="Sound change rule, e.g. 'p > f / V_V'")
    parser.add_argument("--loanword", help="Loanword to adapt")
    parser.add_argument("--forbid-init", nargs="+", default=["st", "sk", "sc", "sp"])
    parser.add_argument("--epenthesis", default="y")
    args = parser.parse_args()

    if args.demo:
        print(json.dumps(run_demo(), ensure_ascii=False, indent=2))
    elif args.loanword:
        print(json.dumps(adapt_loanword(args.loanword, args.forbid_init, args.epenthesis), ensure_ascii=False, indent=2))
    elif args.words:
        print(json.dumps(evolve_lexicon(args.words, args.rule), ensure_ascii=False, indent=2))
    else:
        print(json.dumps(run_demo(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
