#!/usr/bin/env python3
"""Unified CLI orchestrator for the Mythos & Religion Worldbuilding Skillset."""

import argparse
import importlib.util
import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent.parent


def load_module(rel_path: str, module_name: str) -> Any:
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module: {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def write_or_print(content: str, output: str | None) -> None:
    if output:
        out_path = Path(output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(content, encoding="utf-8")
    else:
        print(content, end="")


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="mythos_cli",
        description="Unified CLI for Religions, Pantheons, Mythology, and Urban Legends",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # 1. pantheon
    p_pan = sub.add_parser("pantheon", help="Generate pantheon architecture (pyramid-369, dual-dichotomy, kami-local)")
    p_pan.add_argument("--model", choices=["pyramid-369", "dual-dichotomy", "kami-local"], default="dual-dichotomy")
    p_pan.add_argument("--name", default="Pantheon of Aethelgard")
    p_pan.add_argument("--count", type=int, default=6)
    p_pan.add_argument("--seed", type=int, default=42)
    p_pan.add_argument("--format", choices=["json", "markdown"], default="markdown")
    p_pan.add_argument("--output")

    # 2. religion
    p_rel = sub.add_parser("religion", help="Generate a science-adjacent religion sociology dossier")
    p_rel.add_argument("--name", default="Toranism")
    p_rel.add_argument("--environment", default="rainforest")
    p_rel.add_argument("--corpse", choices=["destroy", "recycle", "preserve"], default="destroy")
    p_rel.add_argument("--theism", choices=["monotheistic", "polytheistic", "non-theistic"], default="polytheistic")
    p_rel.add_argument("--worship", choices=["theocratic", "formal", "informal"], default="formal")
    p_rel.add_argument("--involvement", choices=["direct", "indirect", "subtle"], default="indirect")
    p_rel.add_argument("--format", choices=["json", "markdown"], default="markdown")
    p_rel.add_argument("--output")

    # 3. audit
    p_aud = sub.add_parser("audit", help="Audit a pantheon JSON file for bloat and plot contrivance")
    p_aud.add_argument("--input", required=True)
    p_aud.add_argument("--format", choices=["json", "markdown"], default="markdown")
    p_aud.add_argument("--output")

    # 4. legend
    p_leg = sub.add_parser("legend", help="Generate a local urban legend and cultural mutation")
    p_leg.add_argument("--tone", choices=["dark", "positive"], default="dark")
    p_leg.add_argument("--setting", choices=["forest", "lake", "asylum", "city"], default="forest")
    p_leg.add_argument("--mutate-to", dest="mutate_to")
    p_leg.add_argument("--seed", type=int, default=42)
    p_leg.add_argument("--format", choices=["json", "markdown"], default="markdown")
    p_leg.add_argument("--output")

    # 5. liturgy
    p_lit = sub.add_parser("liturgy", help="Generate poetic motifs, chants, and everyday oaths")
    p_lit.add_argument("--deity", default="Mung")
    p_lit.add_argument("--role", choices=["death", "life", "mystery", "storm"], default="death")
    p_lit.add_argument("--count", type=int, default=3)
    p_lit.add_argument("--seed", type=int, default=42)
    p_lit.add_argument("--format", choices=["json", "markdown"], default="markdown")
    p_lit.add_argument("--output")

    args = parser.parse_args()

    if args.command == "pantheon":
        mod = load_module("pantheon-architect/scripts/pantheon_generator.py", "pantheon_generator")
        data = mod.generate_pantheon(args.model, args.name, args.count, args.seed)
        out = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else mod.render_markdown(data)
        write_or_print(out, args.output)

    elif args.command == "religion":
        mod = load_module("religion-sociology-builder/scripts/religion_builder.py", "religion_builder")
        data = mod.build_religion(args.name, args.environment, args.corpse, args.theism, args.worship, args.involvement)
        out = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else mod.render_markdown(data)
        write_or_print(out, args.output)

    elif args.command == "audit":
        mod = load_module("deity-cosmology-writer/scripts/contrivance_auditor.py", "contrivance_auditor")
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        report = mod.audit_pantheon(data)
        out = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else mod.render_markdown(report)
        write_or_print(out, args.output)

    elif args.command == "legend":
        mod = load_module("urban-legend-forger/scripts/legend_forger.py", "legend_forger")
        data = mod.forge_legend(args.tone, args.setting, args.mutate_to, args.seed)
        out = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else mod.render_markdown(data)
        write_or_print(out, args.output)

    elif args.command == "liturgy":
        mod = load_module("mythic-liturgy-crafter/scripts/liturgy_roller.py", "liturgy_roller")
        data = mod.roll_liturgy(args.deity, args.role, args.count, args.seed)
        out = json.dumps(data, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else mod.render_markdown(data)
        write_or_print(out, args.output)


if __name__ == "__main__":
    main()
