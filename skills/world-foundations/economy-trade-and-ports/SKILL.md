---
name: economy-trade-and-ports
description: Builds fantasy economies (7-Layer Onion Model), the evolution of trade and money (barter to commodity/representative/fiat money), supply-demand balance, harbor engineering, and strait cities. Use when creating an economy, trade route, currency, or port city.
version: 1.0.0
sources:
  - https://www.youtube.com/watch?v=PvmXJ_oe870
  - https://www.youtube.com/watch?v=JB_3yQH7Qvc
  - https://www.youtube.com/watch?v=uM5sDP5iF1o
---

# Economy, Trade & Ports

Builds the economy, a civilization's "engine", with three integrated frameworks: the **7-Layer Onion Model (core 3 layers)**, the **Evolution of Trade and Money**, and **Strategic Port / Maritime Design**.

## 1. 7-Layer Onion Model - Core 3 Layers

### Layer 1: Core Wealth & Resources
*"Money is not wealth; money is only a counter."* First decide what counts as wealth:
- **Value Formula:** `Value = Utility + Scarcity + Demand`
- **Historical Examples:** **land** in agrarian/feudal Europe; **cattle** among Zulu/Maasai (because land was plentiful); **tin, copper, iron** in the Bronze/Iron Age; **grain/maize/potato stores** among Inca/Egypt; **saffron, cinnamon, Tyrian purple** in Rome; **stocks, property, minerals** in the modern age.
- **Fantasy / Sci-Fi Resources:** Spell-fueling metals (e.g. Mistborn), dragon scale, magical fruit, dead-god remains, bound spirit labor, knowledge or memories.

### Layer 2: Economic Steering & Disposal Rights
Who controls wealth, and how is it distributed?
- **Steering Spectrum:**
  - *Market Economy:* Decentralized; supply and demand decide. Regulation may be low (guild/city charters, piracy/unclear property) or high (antitrust laws, strategic state control).
  - *Command Economy:* Central decision (king, temple/palace complex, council of mages; structures like Sumer, Egypt, and Minoan Crete that collect and redistribute tax/tribute and use *corvee* labor).
  - *Hybrid:* Most worlds mix both ends (free merchants + tribute to nobles or strategic guild monopolies).
- **Disposal Rights:** Individual (merchant), feudal/hierarchical (tied to titles and oaths), communal (council of elders, *potlatch* ceremonies), or post-scarcity AI/magical allocation.

### Layer 3: Economic Objectives
What is the economy trying to sustain?
- Example objectives: **conquest and feeding armies** (Rome), **warrior-caste stability** (feudal Japan), **divine order / monuments** (Ancient Egypt, Ma'at), **self-sufficiency and social harmony** (Ming China), **energy consumption of sorcerer elites**, **post-disaster repair**, **theocratic contribution**.
- **Historical Dynamism:** Objectives and disposal rights change over time with war, famine, religious revival, or magical drought.

## 2. Evolution of Trade and Money

- **Market:** A network in which two sides can exchange goods (food, luxuries, experiences, information) or services.
- **Supply & Demand:** Low supply + high demand = high value; high supply + low demand = low value.
- **Historical Stages:**
  1. *Prehistoric Nomadic Barter:* Temporary encounters; a permanent merchant class arises with farming and food surplus.
  2. *Trade Between Species/Cultures:* Similar diet, geography (river mouths), and a balance of power (inability to invade) start trade; trade reduces hostility and exchanges language and technology.
  3. *Invention of Money:* Barter is limited to goods that can be carried in one transaction.
     - **Commodity Money:** Has intrinsic value (gold/silver/copper coin, standard-measure cloth/silk, spices, furs).
     - **Representative Money:** No value of its own but stands for a stored commodity (clay/wooden tablets).
     - **Fiat Money:** Rests only on market consensus (banknotes; first in 7th-century China).
- **Trade Route Cities:** Cities on major routes (like the Spice Route) such as Constantinople and Venice grow extremely rich and become targets of imperial invasion.

## 3. Port and Maritime Trade Hub Design

### 4 Requirements of an Ideal Harbor
1. **Deep:** Ships' hulls must not drag on the bottom.
2. **Open:** There must be room to maneuver.
3. **Safe:** Free of shallow rocks and obstacles.
4. **Sheltered:** Protected above water from wind/waves and below from strong currents.
*(If nature does not provide it, technology can dredge the bottom, break rocks, or build a breakwater.)*

### Natural Harbor Types
- **Fjord:** Steep-sided inlet carved by a glacier.
- **Estuary:** Enclosed area where a river meets the sea.
- **Ria:** Drowned river valley with tree-like branches.
- **Coastal Lagoon:** Shallow pool opening to the ocean.
- **Strait:** Narrow passage between land and an island/land.
- **Bay:** Naturally enclosed area formed by the coast.

### Strategic Position and Choke Points
Even a perfect harbor is useless without access to a trade route:
- **Strait / Passage Control:** Byzantium (Golden Horn + Bosporus), Malacca (India-China monsoon trade passage).
- **Ice-Free Winter Port:** Crimea / Vladivostok vs. frozen St. Petersburg.
- **Double Shelter & River Access:** New York (Lower/Upper Bay + Hudson), Alexandria (Nile + Mediterranean), Pearl Harbor (single entrance, ringed by hills).
- **Avoid:** Extreme tidal range (like the Bay of Fundy) makes ship timing difficult; uncontrolled currents disrupt maneuvering.

### Port Infrastructure, Defense, and Culture
- **Infrastructure:** Piers/quays, ox-powered cranes, scales, customs office, warehouses, lighthouse, pilot boats, buoys.
- **Defense:** Walls, entry towers, harbor chain, forts on surrounding hills.
- **Port City Culture:** High risk/high reward (shipwreck risk -> insurance/contract institutions), epidemic risk, high cultural diversity and commercial tolerance, a tendency to independence from surrounding farmland, a flowering of art/technology, and hard-edged yet cooperative merchant politics.

## 4. Related Tools and Scripts

- `scripts/economy_and_trade_sim.py`: Supply-demand price simulation, multi-currency converter, and 7-layer economy profile generator.
- `scripts/harbor_viability_scorer.py`: Harbor scoring (0-100) and port city cultural/strategic summary.
- `tools/schemas/economy_onion_profile.schema.json` and `tools/schemas/harbor_assessment.schema.json`.
- `tools/templates/economy_blueprint_worksheet.md` and `tools/templates/port_city_blueprint.md`.
