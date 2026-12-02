---
name: empire-border-simulator
description: Simulates and analyzes the borders of land and sea empires with travel cost, trade network pass-through power, shallow-water control, and evolutionary terrain specialization (+10%/-10% mutation). Use when drawing or justifying imperial borders, trade routes, or strait power.
---

# Empire Border Simulator

Instead of drawing imperial borders at random, derive them from **transport cost + agricultural power + trade network control + strategic specialization**.

## Core Simulation Mechanics

### 1. Terrain Crossing Cost and Expansion
- Each capital computes the lowest travel cost (Dijkstra shortest path) to every cell on the map.
- A cell is taken by the empire with the **lowest effective cost** to reach it.
- **Terrain Types:** Plains (low cost, high agriculture), River (very low cost, high agriculture), Forest (medium cost), Mountain (high cost, natural barrier), Desert (very high cost), Shallow Water (coastal trade + low fishing value), Deep Sea (high cost; limited without ocean technology).

### 2. Trade Network and Pass-Through Power
- **Incoming Trade Connections (N):** Each city buys goods from the `N` cities that can reach it most cheaply. (Incoming connections are fixed at `N`; outgoing ones are unlimited.)
- **Water Discount:** When a trade route is chosen, the cost of crossing water is reduced by a factor; the lower the factor, the more coastal and sea trade dominates.
- **Strait and Pass Reward:** An empire controlling the land or shallow-water cells that other cities' routes pass through (as at Øresund, Malacca, Hormuz, Suez) gains high **Trade Power**.
- **Conquered Cities Survive:** A city can stay on the map as a trade node even after losing its land (to keep the network intact).

### 3. Power Balance Sliders
1. **Raw Travel Cost vs. Power (`power_weight`):** At 0 only distance/terrain decides; as it rises, an empire's total power extends its reach.
2. **Attacker Bonus (`attacker_bonus`):** As it rises, small states' defensive chances shrink and large empires consolidate.
3. **Agriculture vs. Trade Weight (`trade_weight`):** At 0 land/agrarian empires (Russia, Ming China) dominate; as it rises, sea and strait empires (Copenhagen/Baltic, Venice, coastal states) grow stronger.

### 4. Evolutionary Specialization (Generation Loop)
- All capitals start with equal terrain speeds (or get a starting bonus from the surrounding terrain: London -> water, Paris -> plains, Milan -> mountain).
- Each generation every capital gets **10% faster on one random terrain and 10% slower on another**.
- The simulation reruns: cities whose land/power score rises keep the new strategy; those that fall revert.
- After dozens of generations some capitals naturally become **water specialists** and others **plains or river specialists**.

## Model Limits (Real-World Calibration)
- Simple neighbor trade alone struggles to capture long-distance transoceanic global trade (England, Spain, the Netherlands after the 16th century).
- Border similarity in a single run can rise by chance; reliable analysis needs many repeats (Monte Carlo).

## Tool Link
- Python CLI simulation: `scripts/empire_simulator.py`
- Interactive browser simulator: `tools/interactive_empire_sim.html`
