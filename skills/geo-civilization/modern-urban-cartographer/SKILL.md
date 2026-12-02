---
name: modern-urban-cartographer
description: Applies 10 practical rules and block population math to design a modern or historically layered city map that is coherent, readable, and socioeconomically realistic. Use when drawing or auditing a city map, districts, streets, or public services.
---

# Modern Urban Cartographer

When drawing or designing a city map, start from **geography and historical layers**, not streets. Apply these 10 rules in order:

## 10 Practical City Mapping Rules

1. **Start with Geography, Not Streets:** Place the river, hill, marsh, plain, and coast first. The river alone decides where the port, elite districts, trade, and the poor districts that flood every summer go.
2. **Draw the Historic Core First:** Every city grows from a core of power (central square, house of worship, town/government hall, or a large central park). Small, compact, tight blocks (e.g. a colonial grid) form around it.
3. **Color = Density, Line Weight = Hierarchy:**
   - **Thermal Density Palette:** Light yellow (low density) -> saturated yellow (medium) -> red (overcrowded).
   - **Function Colors:** Green = park, light blue/purple = water and public institutions, dirty gray = industry.
   - **Line Hierarchy:** Thick lines = main avenues/highways (the city's skeleton); thin lines = side streets and dead ends (nerve endings). If every line has the same weight, the map becomes noise.
4. **Show Social Status Through Geometry and Proximity:**
   - **Elite Districts:** Larger/irregular lots, wide streets, access to water/greenery/high ground.
   - **Marginal/Informal Districts:** Land the market rejected (floodplains, river bends, landslide slopes, railway edges).
5. **Industry Downwind and Downstream; Public Institutions in the Core Ring:**
   - Smoke must drift away from rich districts (downwind), dirty water must flow out of the city (downstream), and heavy transport (port, rail, highway) must connect.
   - Hospitals, courthouses, schools, and barracks settle in accessible areas of the growth ring after the historic center fills up.
6. **Block-Based Population and Service Math:**
   - A typical medium-density residential block holds **200-600 people** depending on average floors (e.g. 400 residential blocks ≈ 160,000 people).
   - **Primary Schools:** At most **500 m** from any home (one per 4-5 blocks in dense areas).
   - **Barracks / Security Posts:** Placed at strategic control points (near the main square, city entrances, or the rich-poor district border); their location reveals the nature of the regime.
7. **Intersections Produce Trade, Diagonals Produce History:**
   - Where two main avenues cross, a trade node, mixed use, and high density appear.
   - A perfect grid is artificial; **diagonal roads** left from old caravan routes, dried streams, or property lines create triangular blocks and odd corners rich in story.
8. **Parks Are Political; the Central Terminal Is the Logistics Hub:**
   - Squares and 19th-century parks are displays of power and tools of "hygienization" (large parks are rare in poor districts).
   - Hotels, wholesale markets, warehouses, and travelers' eateries cluster spontaneously around a terminal open to the outside world such as a port, railway, or bus station.
9. **Highways Come Late and Destroy; Names Come Before Streets:**
   - Draw highways at the **very last stage**, cutting through existing fabric (usually wiping out forgotten districts, riverbanks, or old industry).
   - District names are the city's compressed memory (a saint's name = an old church; "Tin Town / The Pit" = a history of informal settlement).
10. **Let the City Age:** A well-designed city is not perfect but **cumulative** (layers, contradictions, abandoned zones, avenues opened for the future and left unfinished, narrow streets from the past).

## Tool Link
Use `scripts/urban_block_calculator.py` to calculate population and public services, and `data/urban_map_palette.json` for color/hierarchy standards.
