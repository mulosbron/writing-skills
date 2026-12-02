#!/usr/bin/env python3
"""Lifespan, Aging & Demographic Pacing Simulator.

Models how longevity, adulthood age, infant mortality, birth spacing, and
r/K reproductive strategies shape family psychology, generational turnover,
and social/political dynamics.
"""

from __future__ import annotations

import argparse
import json


def simulate_life_stages(
    max_age: float,
    adult_age: float,
    infant_mortality: float,
    birth_interval: float,
    strategy: str,
    aging_mode: str = "gradual",
    reproductive_span_ratio: float = 0.45,
) -> dict[str, object]:
    survival_to_adulthood = max(0.01, min(1.0, 1.0 - infant_mortality))
    # Approximate average life expectancy factoring infant mortality + adult survival
    adult_avg = adult_age + (max_age - adult_age) * 0.72
    avg_life_expectancy = round(infant_mortality * (adult_age * 0.15) + survival_to_adulthood * adult_avg, 1)

    reproductive_window = max(1.0, (max_age - adult_age) * reproductive_span_ratio)
    max_births_per_pair = max(1.0, reproductive_window / max(birth_interval, 0.5))
    if strategy.upper() == "R":
        offspring_per_event = 12
    else:
        offspring_per_event = 1

    total_offspring_potential = round(max_births_per_pair * offspring_per_event, 1)
    surviving_offspring_per_pair = round(total_offspring_potential * survival_to_adulthood, 2)
    generation_time = round(adult_age + (birth_interval * 0.75), 1)

    # Psychological & cultural derivations
    if birth_interval >= adult_age * 0.8:
        birth_order_note = (
            "Large inter-birth gap: most children grow up with 'only-child' psychology "
            "rather than oldest/middle/youngest sibling cohort dynamics."
        )
    else:
        birth_order_note = (
            "Tight birth spacing: strong sibling cohorts, peer competition, and birth-order hierarchy."
        )

    if max_age >= 300:
        political_note = (
            "Extreme longevity: centuries-long serfdom is hard to sustain; expect either "
            "high egalitarianism/education or hyper-sophisticated aristocratic control."
        )
    elif max_age <= 45:
        political_note = (
            "Short lifespan: high urgency, risk-tolerant youth majorities, rapid political/cultural shifts."
        )
    else:
        political_note = "Moderate lifespan: multi-generational overlap similar to historical human societies."

    aging_notes = {
        "gradual": "Gradual senescence: standard multi-generational elder-care households.",
        "arrested": "Arrested aging after maturity: removes elder-care burden; elders remain active competitors.",
        "accelerated": "Accelerated late senescence: large infirm population -> either gerontocracy or harsh social triage.",
    }

    return {
        "inputs": {
            "max_age": max_age,
            "adult_age": adult_age,
            "infant_mortality": infant_mortality,
            "birth_interval": birth_interval,
            "strategy": strategy.upper(),
            "aging_mode": aging_mode,
        },
        "metrics": {
            "estimated_avg_life_expectancy": avg_life_expectancy,
            "survival_to_adulthood_pct": round(survival_to_adulthood * 100, 1),
            "reproductive_window_years": round(reproductive_window, 1),
            "estimated_generation_time_years": generation_time,
            "surviving_offspring_per_pair_ceiling": surviving_offspring_per_pair,
            "replacement_status": (
                "Sustainable / Growing" if surviving_offspring_per_pair >= 2.1 else "Fragile / Extinction-Prone"
            ),
        },
        "cultural_implications": {
            "birth_order_psychology": birth_order_note,
            "political_stability": political_note,
            "aging_structure": aging_notes.get(aging_mode, aging_notes["gradual"]),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Simulate demographic and cultural implications of non-human life stages."
    )
    parser.add_argument("--max-age", type=float, required=True, help="Plausible maximum lifespan in years")
    parser.add_argument("--adult-age", type=float, required=True, help="Age of maturity/adulthood in years")
    parser.add_argument("--infant-mortality", type=float, default=0.15, help="Mortality rate before adulthood (0.0 to 0.99)")
    parser.add_argument("--birth-interval", type=float, default=5.0, help="Typical years between births/broods")
    parser.add_argument("--strategy", choices=["r", "K", "R", "k"], default="K", help="Reproductive strategy (r or K)")
    parser.add_argument("--aging-mode", choices=["gradual", "arrested", "accelerated"], default="gradual")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    res = simulate_life_stages(
        max_age=args.max_age,
        adult_age=args.adult_age,
        infant_mortality=args.infant_mortality,
        birth_interval=args.birth_interval,
        strategy=args.strategy,
        aging_mode=args.aging_mode,
    )

    if args.json:
        print(json.dumps(res, indent=2))
        return 0

    m = res["metrics"]
    c = res["cultural_implications"]
    print("# Life-Stage & Demographic Pacing Report\n")
    print(f"- **Estimated Average Life Expectancy:** {m['estimated_avg_life_expectancy']} yrs (Max: {args.max_age} yrs)")
    print(f"- **Survival to Adulthood:** {m['survival_to_adulthood_pct']}%")
    print(f"- **Generation Time:** ~{m['estimated_generation_time_years']} yrs")
    print(f"- **Reproductive Window:** ~{m['reproductive_window_years']} yrs")
    print(f"- **Surviving Offspring Ceiling / Pair:** {m['surviving_offspring_per_pair_ceiling']} ({m['replacement_status']})\n")
    print("## Cultural & Psychological Implications")
    print(f"- **Birth-Order Psychology:** {c['birth_order_psychology']}")
    print(f"- **Political & Labor Dynamics:** {c['political_stability']}")
    print(f"- **Aging & Household Structure:** {c['aging_structure']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
