#!/usr/bin/env python3
"""
Empire simulator based on travel speed, trade networks, and evolutionary specialization.
Conceptual source model: travel-cost expansion, incoming trade connections,
water discount, shallow-water fisheries, agriculture vs trade power, and
+10% / -10% terrain mutation between generations.
"""

from __future__ import annotations

import argparse
import heapq
import json
import math
import random
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

TERRAIN_TYPES = (
    "plains",
    "river",
    "forest",
    "mountain",
    "desert",
    "shallow_water",
    "deep_sea",
)

DEFAULT_TERRAIN_COSTS: Dict[str, float] = {
    "plains": 1.0,
    "river": 0.65,
    "forest": 1.8,
    "mountain": 4.2,
    "desert": 3.8,
    "shallow_water": 1.25,
    "deep_sea": 5.5,
}

TERRAIN_AGRI_VALUE: Dict[str, float] = {
    "plains": 3.0,
    "river": 4.5,
    "forest": 1.2,
    "mountain": 0.3,
    "desert": 0.1,
    "shallow_water": 0.6,  # Coastal fisheries
    "deep_sea": 0.0,
}

TERRAIN_CHARS: Dict[str, str] = {
    "plains": ".",
    "river": "~",
    "forest": "T",
    "mountain": "^",
    "desert": ":",
    "shallow_water": "-",
    "deep_sea": " ",
}


@dataclass
class City:
    name: str
    symbol: str
    x: int
    y: int
    terrain_multipliers: Dict[str, float] = field(
        default_factory=lambda: {t: 1.0 for t in TERRAIN_TYPES}
    )

    def clone(self) -> "City":
        return City(
            name=self.name,
            symbol=self.symbol,
            x=self.x,
            y=self.y,
            terrain_multipliers=dict(self.terrain_multipliers),
        )


def generate_sample_map(width: int = 28, height: int = 16, seed: int = 42) -> Tuple[List[List[str]], List[City]]:
    """Generates a sample continent map with coast, shallow water, river, plains, mountain, forest, and desert."""
    rng = random.Random(seed)
    grid: List[List[str]] = [["deep_sea" for _ in range(width)] for _ in range(height)]

    # Build the landmass (peninsular continent in the middle + inland sea/strait in the east)
    for y in range(height):
        for x in range(width):
            nx = (x - width * 0.48) / (width * 0.42)
            ny = (y - height * 0.50) / (height * 0.42)
            dist = math.sqrt(nx * nx + ny * ny)
            noise = rng.uniform(-0.18, 0.18)
            # Carve an inner gulf / strait
            gulf = (width * 0.42 <= x <= width * 0.62) and (y >= height * 0.52)
            if dist + noise < 0.92 and not gulf:
                grid[y][x] = "plains"

    # Mountain range (north-south diagonal)
    for y in range(2, height - 3):
        mx = int(width * 0.36 + math.sin(y * 0.5) * 2)
        if 0 <= mx < width and grid[y][mx] == "plains":
            grid[y][mx] = "mountain"
            if mx + 1 < width and rng.random() < 0.5 and grid[y][mx + 1] == "plains":
                grid[y][mx + 1] = "mountain"

    # Desert (southwest)
    for y in range(int(height * 0.6), height - 1):
        for x in range(2, int(width * 0.34)):
            if grid[y][x] == "plains" and rng.random() < 0.65:
                grid[y][x] = "desert"

    # Forest (north)
    for y in range(1, int(height * 0.4)):
        for x in range(3, width - 3):
            if grid[y][x] == "plains" and rng.random() < 0.45:
                grid[y][x] = "forest"

    # River (from the mountains to the east and south)
    rx, ry = int(width * 0.40), 3
    for _ in range(width):
        if 0 <= rx < width and 0 <= ry < height and grid[ry][rx] != "deep_sea":
            grid[ry][rx] = "river"
        if rng.random() < 0.65:
            rx += 1
        else:
            ry += 1
        if rx >= width - 1 or ry >= height - 1:
            break

    # Shallow water (sea cells adjacent to land)
    for y in range(height):
        for x in range(width):
            if grid[y][x] == "deep_sea":
                for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (1, 1), (-1, 1), (1, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < width and 0 <= ny < height and grid[ny][nx] not in ("deep_sea", "shallow_water"):
                        grid[y][x] = "shallow_water"
                        break

    # Place 5 strategic capitals
    candidates = [
        ("PlainsHub", "A", int(width * 0.22), int(height * 0.38)),
        ("StraitPort", "B", int(width * 0.48), int(height * 0.46)),
        ("RiverHead", "C", int(width * 0.64), int(height * 0.36)),
        ("MountainKeep", "D", int(width * 0.34), int(height * 0.26)),
        ("CoastCity", "E", int(width * 0.72), int(height * 0.62)),
    ]
    cities: List[City] = []
    for name, sym, cx, cy in candidates:
        cx = max(1, min(width - 2, cx))
        cy = max(1, min(height - 2, cy))
        if grid[cy][cx] in ("deep_sea", "shallow_water"):
            grid[cy][cx] = "plains"
        cities.append(City(name=name, symbol=sym, x=cx, y=cy))

    return grid, cities


def dijkstra_map(
    grid: List[List[str]],
    start: Tuple[int, int],
    multipliers: Dict[str, float],
    water_discount: float = 1.0,
) -> Tuple[List[List[float]], List[List[Optional[Tuple[int, int]]]]]:
    """Computes the lowest travel cost and predecessor nodes from a city to every cell."""
    height, width = len(grid), len(grid[0])
    dist = [[math.inf] * width for _ in range(height)]
    prev: List[List[Optional[Tuple[int, int]]]] = [[None] * width for _ in range(height)]
    sx, sy = start
    dist[sy][sx] = 0.0
    pq: List[Tuple[float, int, int]] = [(0.0, sx, sy)]

    neighbors = [(-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0),
                 (-1, -1, 1.414), (1, -1, 1.414), (-1, 1, 1.414), (1, 1, 1.414)]

    while pq:
        d, x, y = heapq.heappop(pq)
        if d > dist[y][x]:
            continue
        for dx, dy, step_len in neighbors:
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                terrain = grid[ny][nx]
                base = DEFAULT_TERRAIN_COSTS[terrain] * multipliers.get(terrain, 1.0)
                if terrain in ("shallow_water", "deep_sea"):
                    base *= water_discount
                nd = d + base * step_len
                if nd < dist[ny][nx]:
                    dist[ny][nx] = nd
                    prev[ny][nx] = (x, y)
                    heapq.heappush(pq, (nd, nx, ny))
    return dist, prev


def run_simulation_step(
    grid: List[List[str]],
    cities: List[City],
    incoming_trades: int = 3,
    water_discount: float = 0.45,
    power_weight: float = 0.45,
    attacker_bonus: float = 0.20,
    trade_weight: float = 0.50,
    keep_conquered_cities: bool = True,
    rounds: int = 3,
) -> Dict:
    """
    Computes borders from travel cost + agricultural power + trade pass-through power.
    """
    height, width = len(grid), len(grid[0])
    n_cities = len(cities)

    # 1. Travel cost and trade route tree for each city
    travel_dists = []
    trade_dists = []
    trade_prevs = []
    for c in cities:
        td, _ = dijkstra_map(grid, (c.x, c.y), c.terrain_multipliers, water_discount=1.0)
        trd, trp = dijkstra_map(grid, (c.x, c.y), c.terrain_multipliers, water_discount=water_discount)
        travel_dists.append(td)
        trade_dists.append(trd)
        trade_prevs.append(trp)

    # 2. Build the trade network: each city buys from its N cheapest cities
    pass_through = [[0] * width for _ in range(height)]
    trade_edges = []
    for buyer_idx, buyer in enumerate(cities):
        options = []
        for seller_idx, seller in enumerate(cities):
            if buyer_idx == seller_idx:
                continue
            cost = trade_dists[seller_idx][buyer.y][buyer.x]
            options.append((cost, seller_idx))
        options.sort(key=lambda item: item[0])
        for cost, seller_idx in options[: min(incoming_trades, len(options))]:
            trade_edges.append((cities[seller_idx].name, buyer.name, round(cost, 2)))
            # Trace the path back and increment pass-through counts
            cur: Optional[Tuple[int, int]] = (buyer.x, buyer.y)
            while cur is not None:
                cx, cy = cur
                pass_through[cy][cx] += 1
                cur = trade_prevs[seller_idx][cy][cx]

    # 3. Iterative power and border computation
    powers = [1.0] * n_cities
    owners = [[-1] * width for _ in range(height)]

    for _ in range(rounds):
        for y in range(height):
            for x in range(width):
                if grid[y][x] == "deep_sea":
                    owners[y][x] = -1
                    continue
                best_idx = -1
                best_score = math.inf
                for idx in range(n_cities):
                    raw_cost = travel_dists[idx][y][x]
                    # Power and attacker bonus lower the cost
                    power_factor = (powers[idx] ** (1.0 + attacker_bonus))
                    eff_cost = raw_cost / (1.0 + power_weight * power_factor)
                    if eff_cost < best_score:
                        best_score = eff_cost
                        best_idx = idx
                owners[y][x] = best_idx

        # Update agriculture and trade power
        agri_scores = [0.0] * n_cities
        trade_scores = [0.0] * n_cities
        total_agri = 0.0
        total_trade = 0.0

        for y in range(height):
            for x in range(width):
                o = owners[y][x]
                if o >= 0:
                    a_val = TERRAIN_AGRI_VALUE[grid[y][x]]
                    t_val = float(pass_through[y][x])
                    agri_scores[o] += a_val
                    trade_scores[o] += t_val
                    total_agri += a_val
                    total_trade += t_val

        for idx in range(n_cities):
            if not keep_conquered_cities and owners[cities[idx].y][cities[idx].x] != idx:
                powers[idx] = 0.05
                continue
            a_share = (agri_scores[idx] / total_agri) if total_agri > 0 else 0.0
            t_share = (trade_scores[idx] / total_trade) if total_trade > 0 else 0.0
            powers[idx] = (1.0 - trade_weight) * a_share + trade_weight * t_share + 0.05

    # Summary statistics
    cell_counts = [0] * n_cities
    water_counts = [0] * n_cities
    for y in range(height):
        for x in range(width):
            o = owners[y][x]
            if o >= 0:
                cell_counts[o] += 1
                if grid[y][x] == "shallow_water":
                    water_counts[o] += 1

    city_stats = []
    for idx, c in enumerate(cities):
        best_terrain = min(c.terrain_multipliers.items(), key=lambda kv: kv[1])
        worst_terrain = max(c.terrain_multipliers.items(), key=lambda kv: kv[1])
        city_stats.append({
            "city": c.name,
            "symbol": c.symbol,
            "coords": [c.x, c.y],
            "territory_cells": cell_counts[idx],
            "shallow_water_cells": water_counts[idx],
            "power_score": round(powers[idx], 4),
            "top_specialty": f"{best_terrain[0]} (x{best_terrain[1]:.2f})",
            "weakest_terrain": f"{worst_terrain[0]} (x{worst_terrain[1]:.2f})",
        })

    return {
        "owners": owners,
        "city_stats": city_stats,
        "trade_edges": trade_edges,
        "powers": powers,
        "cell_counts": cell_counts,
    }


def evolve_empires(
    grid: List[List[str]],
    cities: List[City],
    generations: int = 20,
    seed: int = 42,
    **sim_kwargs,
) -> Dict:
    """
    Evolutionary mutation loop: each generation cities get 10% faster on one terrain (multiplier * 0.9)
    and 10% slower on another (multiplier * 1.1). If the score rises, the new strategy is kept.
    """
    rng = random.Random(seed)
    current = [c.clone() for c in cities]
    baseline = run_simulation_step(grid, current, **sim_kwargs)
    best_scores = list(baseline["cell_counts"])

    mutable_terrains = [t for t in TERRAIN_TYPES if t != "deep_sea"]

    for _ in range(generations):
        proposals = [c.clone() for c in current]
        for c in proposals:
            t_better, t_worse = rng.sample(mutable_terrains, 2)
            c.terrain_multipliers[t_better] = max(0.35, c.terrain_multipliers[t_better] * 0.90)
            c.terrain_multipliers[t_worse] = min(2.50, c.terrain_multipliers[t_worse] * 1.10)

        trial = run_simulation_step(grid, proposals, **sim_kwargs)
        for idx in range(len(current)):
            if trial["cell_counts"][idx] > best_scores[idx]:
                current[idx] = proposals[idx]
                best_scores[idx] = trial["cell_counts"][idx]

    final_result = run_simulation_step(grid, current, **sim_kwargs)
    final_result["generations_run"] = generations
    final_result["ascii_map"] = render_ascii_map(grid, current, final_result["owners"])
    return final_result


def render_ascii_map(grid: List[List[str]], cities: List[City], owners: List[List[int]]) -> str:
    height, width = len(grid), len(grid[0])
    city_pos = {(c.x, c.y): c.symbol for c in cities}
    lines = []
    for y in range(height):
        row = []
        for x in range(width):
            if (x, y) in city_pos:
                row.append(f"[{city_pos[(x, y)]}]")
            elif owners[y][x] >= 0:
                sym = cities[owners[y][x]].symbol.lower()
                tchar = TERRAIN_CHARS[grid[y][x]]
                row.append(f" {sym}{tchar}" if tchar in ("^", "~", "-") else f" {sym} ")
            else:
                row.append("   ")
        lines.append("".join(row))
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Empire simulator based on travel cost and trade networks.")
    parser.add_argument("--generations", type=int, default=20, help="Number of evolutionary mutation generations")
    parser.add_argument("--incoming-trades", type=int, default=3, help="Number of incoming trade connections per city")
    parser.add_argument("--water-discount", type=float, default=0.45, help="Water crossing discount for trade (0.1 - 1.0)")
    parser.add_argument("--power-weight", type=float, default=0.45, help="Raw travel cost vs power weight")
    parser.add_argument("--attacker-bonus", type=float, default=0.20, help="Attacking empire bonus")
    parser.add_argument("--trade-weight", type=float, default=0.50, help="Tarim (0.0) vs Ticaret (1.0) agirligi")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    grid, cities = generate_sample_map(seed=args.seed)
    res = evolve_empires(
        grid,
        cities,
        generations=args.generations,
        seed=args.seed,
        incoming_trades=args.incoming_trades,
        water_discount=args.water_discount,
        power_weight=args.power_weight,
        attacker_bonus=args.attacker_bonus,
        trade_weight=args.trade_weight,
    )

    if args.json:
        output = {
            "generations_run": res["generations_run"],
            "city_stats": res["city_stats"],
            "trade_edges": res["trade_edges"],
        }
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(f"=== EMPIRE SIMULATION ({res['generations_run']} Generations) ===")
        print(res["ascii_map"])
        print("\n--- City and Specialization Summary ---")
        for st in res["city_stats"]:
            print(
                f"{st['symbol']} {st['city']:<12} | Territory: {st['territory_cells']:>3} "
                f"(Shallow Water: {st['shallow_water_cells']:>2}) | Power: {st['power_score']:.3f} | "
                f"Specialty: {st['top_specialty']} | Weakest: {st['weakest_terrain']}"
            )


if __name__ == "__main__":
    main()
