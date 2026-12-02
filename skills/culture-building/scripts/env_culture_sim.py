#!/usr/bin/env python3
"""
Environmental Pressure -> 6 Culture Layers Simulator (the "Bob" engine).
Produces a consistent 6-layer culture profile from Landscape, Climate, Resource, and Natural Threat inputs.
"""

import argparse
import json
import sys
from typing import Dict, Any, List


LANDSCAPE_RULES = {
    "movement_cost": {
        "high": "Isolation, vertical local specialization, loss of outside-travel knowledge over generations.",
        "low": "Cheap distance, trade by default, cultural diffusion, and frequent outside contact.",
    },
    "visibility": {
        "open": "Constant horizon watching, distrust of stillness, high speed, reputation, and first-strike deterrence.",
        "low": "Fixed defense, ambush tactics, secrecy, and turning terrain into a shield.",
    },
    "defensibility": {
        "high": "Natural wall/pass -> a 'holding' mindset (protecting land, ritual, and power structure).",
        "low": "Outward aggressive defense, or making attack pointless by offering neighbors indispensable service/trade.",
    },
    "connectivity": {
        "isolated": "Vertical, layered, uniform local tradition; indifference to the outside world.",
        "hub": "Borrowed tools, mixed language, synthesized beliefs, and high adaptability.",
    },
}

CLIMATE_RULES = {
    "predictability": {
        "high": "Calendar, priest/scribe bureaucracy; trust in 'the system' more than in people.",
        "low": "Distrust of the system; trust in neighbors and oaths of mutual aid.",
    },
    "survival_stress": {
        "high": "Zero margin for error -> strict social rules (hospitality = infrastructure) but fluid merit-based leadership in crisis.",
        "low": "Wide margin for error -> individualism is free, but institutions are rigid and bureaucratic.",
    },
    "resource_cycling": {
        "storable": "Grain stores, settled walls; power is measured by property held.",
        "perishable": "Food spoils fast -> accumulating favors and generosity ('the bank account = people').",
        "burst": "Short seasonal abundance (e.g. steppe grass) -> nomadism, tents, herds ('the bank account = movement').",
    },
}

RESOURCE_RULES = {
    "survival_scarcity": "Survival shortfall -> creativity with local material (bone/ice/stone), new inventions, or migration.",
    "controlled_scarcity": "A few families control scarce fertile land/resources -> debt -> tribute -> lordship/hierarchy.",
    "fertile_abundance": "Abundance neighbors covet -> walls, default distrust of strangers, a soldier-first farmer-second identity.",
    "depletable_abundance": "Depletable abundance (forest/game) -> protection by sacredness and taboo; an elite that manages the taboo emerges.",
    "non_survival_surplus": "Endless non-survival abundance (marble/stone) -> surplus labor produces architecture, sculpture, philosophy, and art.",
}

THREAT_RULES = {
    "predictable_defensible": "Rational and technical response (fence, dog, watch); no supernatural temple is built.",
    "random_undefensible": "Need for psychological control -> religion, priesthood, sacrifice, prayer, and moral laws emerge.",
}


def simulate_culture(
    name: str,
    movement_cost: str,
    visibility: str,
    defensibility: str,
    connectivity: str,
    predictability: str,
    survival_stress: str,
    resource_cycling: str,
    resource_profile: str,
    threat_type: str,
) -> Dict[str, Any]:
    inputs = {
        "landscape": {
            "movement_cost": movement_cost,
            "visibility": visibility,
            "defensibility": defensibility,
            "connectivity": connectivity,
        },
        "climate": {
            "predictability": predictability,
            "survival_stress": survival_stress,
            "resource_cycling": resource_cycling,
        },
        "resources": resource_profile,
        "natural_threats": threat_type,
    }

    pressure_outputs = {
        "movement": LANDSCAPE_RULES["movement_cost"][movement_cost],
        "visibility": LANDSCAPE_RULES["visibility"][visibility],
        "defensibility": LANDSCAPE_RULES["defensibility"][defensibility],
        "connectivity": LANDSCAPE_RULES["connectivity"][connectivity],
        "predictability": CLIMATE_RULES["predictability"][predictability],
        "survival_stress": CLIMATE_RULES["survival_stress"][survival_stress],
        "resource_cycling": CLIMATE_RULES["resource_cycling"][resource_cycling],
        "resource_profile": RESOURCE_RULES[resource_profile],
        "threat_response": THREAT_RULES[threat_type],
    }

    # Synthesis of the 6 culture layers
    layer_1 = (
        f"Material base: {pressure_outputs['resource_cycling']} "
        f"In addition: {pressure_outputs['resource_profile']}"
    )
    layer_2 = (
        f"Organization: {pressure_outputs['predictability']} "
        f"Crisis/authority balance: {pressure_outputs['survival_stress']}"
    )
    layer_3 = (
        "Core value tendency: "
        + ("Order, loyalty, and strict social rules are vital."
           if survival_stress == "high" or predictability == "high"
           else "Individual initiative and flexible social norms find room more easily.")
        + f" Defense culture: {pressure_outputs['defensibility']}"
    )
    layer_4 = (
        f"Worldview and ground of belief: {pressure_outputs['threat_response']} "
        + ("Time is measured by regular natural cycles." if predictability == "high" else "Time is perceived as uncertain and event/season based.")
    )
    layer_5 = (
        f"Symbolic expression and contact: {pressure_outputs['connectivity']} "
        + ("Architecture and monumental art feed on surplus resources." if resource_profile == "non_survival_surplus"
           else "Symbols form directly around survival, defense, or sacred taboos.")
    )
    layer_6 = (
        f"Daily reflexes: {pressure_outputs['visibility']} "
        f"Movement habit: {pressure_outputs['movement']}"
    )

    return {
        "culture_name": name,
        "environmental_inputs": inputs,
        "pressure_analysis": pressure_outputs,
        "six_cultural_layers": {
            "1_survival_and_material_culture": layer_1,
            "2_social_organization_and_communication": layer_2,
            "3_value_systems": layer_3,
            "4_worldview_and_temporal_culture": layer_4,
            "5_expression_and_symbolic_culture": layer_5,
            "6_cultural_expressions_and_reflexes": layer_6,
        },
        "non_monolith_reminder": (
            "Remember: the environment creates tendencies but does not lock values by itself. "
            "Place at least 1 subculture or internal disagreement against this mainstream profile."
        ),
    }


def to_markdown(data: Dict[str, Any]) -> str:
    lines = [f"# 6-Layer Environmental Culture Profile: {data['culture_name']}", ""]
    lines.append("## Environmental Inputs")
    inp = data["environmental_inputs"]
    lines.append(
        f"- **Landscape:** Movement={inp['landscape']['movement_cost']}, Visibility={inp['landscape']['visibility']}, "
        f"Defense={inp['landscape']['defensibility']}, Connectivity={inp['landscape']['connectivity']}"
    )
    lines.append(
        f"- **Climate:** Predictability={inp['climate']['predictability']}, "
        f"Survival Stress={inp['climate']['survival_stress']}, Resource Cycling={inp['climate']['resource_cycling']}"
    )
    lines.append(f"- **Resource Profile:** {inp['resources']}")
    lines.append(f"- **Natural Threat:** {inp['natural_threats']}")
    lines.append("")
    lines.append("## 6 Culture Layers")
    labels = {
        "1_survival_and_material_culture": "1. Survival Strategy and Material Culture",
        "2_social_organization_and_communication": "2. Social Organization and Communication",
        "3_value_systems": "3. Value Systems",
        "4_worldview_and_temporal_culture": "4. Worldview and Temporal Culture",
        "5_expression_and_symbolic_culture": "5. Expression and Symbolic Culture",
        "6_cultural_expressions_and_reflexes": "6. Cultural Reflexes and Daily Life",
    }
    for k, title in labels.items():
        lines.append(f"### {title}")
        lines.append(data["six_cultural_layers"][k])
        lines.append("")
    lines.append(f"> **Note:** {data['non_monolith_reminder']}")
    return "\n".join(lines) + "\n"


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Environmental Pressure -> 6 Culture Layers Simulator")
    p.add_argument("--name", required=True, help="Culture name")
    p.add_argument("--movement-cost", choices=["high", "low"], default="high")
    p.add_argument("--visibility", choices=["open", "low"], default="open")
    p.add_argument("--defensibility", choices=["high", "low"], default="high")
    p.add_argument("--connectivity", choices=["isolated", "hub"], default="isolated")
    p.add_argument("--predictability", choices=["high", "low"], default="high")
    p.add_argument("--survival-stress", choices=["high", "low"], default="high")
    p.add_argument("--resource-cycling", choices=["storable", "perishable", "burst"], default="storable")
    p.add_argument(
        "--resource-profile",
        choices=[
            "survival_scarcity",
            "controlled_scarcity",
            "fertile_abundance",
            "depletable_abundance",
            "non_survival_surplus",
        ],
        default="controlled_scarcity",
    )
    p.add_argument(
        "--threat-type",
        choices=["predictable_defensible", "random_undefensible"],
        default="random_undefensible",
    )
    p.add_argument("--format", choices=["json", "markdown"], default="markdown")
    return p


def main(argv: List[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    data = simulate_culture(
        args.name,
        args.movement_cost,
        args.visibility,
        args.defensibility,
        args.connectivity,
        args.predictability,
        args.survival_stress,
        args.resource_cycling,
        args.resource_profile,
        args.threat_type,
    )
    if args.format == "json":
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
