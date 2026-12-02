---
name: multi-era-city-placer
description: Determines where cities and towns arise on a map across 5 historical eras (Ancient, Pre-Industrial, Industrial, Post-Industrial, Future), which ones grow, and which are abandoned. Use when placing cities, capitals, ports, or ruins on a map with history.
---

# Multi-Era City Placer

When placing cities on a map, work through **historical layers and urban momentum**, not the logic of a single era. Each era creates new settlements while changing the roles of existing cities.

## 1. Ancient Era (First Urban Cores)
- **Fertile Soil + Fresh Water:** Wide river floodplains with reliable drinking water and a farm surplus (e.g. Fertile Crescent, southern China).
- **Space for Organized Labor:** Not a few fields but a **large flat area** that can support major irrigation projects and a ruling class.
- **Religious and Ceremonial Centers:** Sacred landforms, temples, and pilgrimage sites create cities even when the economic benefit is not obvious (e.g. Kyoto/Shimogamo; over time farming advantage can shift weight to centers like Tokyo).
- **Alternative Biology / Basic Needs:** For non-human species, a biological cycle, fear and need for protection, or a sacred tree of life can decide settlement instead of farming.

## 2. Pre-Industrial Era (Trade, Specialization, and State)
- **Waterways and Trade Networks:** Coasts, great lakes, and navigable rivers give the fastest/cheapest transport. (If the fiction has flying ships or portals, cities shift to those transport nodes instead.)
- **Trade Route Junctions:** Lodging and exchange towns arise at regular intervals on long routes between two major cities (Silk Road: Kashgar, Merv).
- **Fall Lines:** Lines of waterfalls/rapids where upland meets coastal plain form chains of cities because they give water-wheel power and are transfer points from river to land transport.
- **City-States (3 Conditions):** (1) natural defensibility, (2) strong trade position, (3) enough geographic isolation that great empires cannot swallow them (Venice, Greek poleis, Hanseatic League).
- **Specialization and Raw Material Towns:** Food surplus creates crafts and luxury consumption (gold, stone, leather, special magical/rare materials); mining/production towns form beside these resources.
- **Political Centralization:** Where physical distance limits communication and armies, capitals move to the empire's geographic/logistic center (Karakorum, Rome -> Byzantium/Constantinople).

## 3. Industrial Era (Energy, Ore, and Railway)
- **Boom & Ghost Towns:** Settlements that spring up around coal, oil, gold, or new energy reserves and are abandoned when the resource runs out.
- **Railway / Transport Node Towns:** Transfer points of new fast transport networks (railway, airship, space station).
- **Mass Population Shift:** People flow from the countryside to cities where industrial capacity and energy sources (turbine rivers, mines, energy plates) concentrate (e.g. Manchester growing from 27 thousand to 100 thousand in 25 years); political power shifts to these new centers too.

## 4. Post-Industrial Era (Suburbs, Finance, and Bureaucracy)
- **Suburbs:** Rising living standards and transport let workers live in satellite towns outside the city.
- **Finance, Law, and Technology Centers:** Instead of heavy industry, cities with stock exchanges, a reliable legal/regulatory system, and advanced infrastructure come forward.
- **Planned Cities:** Strong central states can build cities from scratch for ideological, economic (nuclear plant etc.), or social segregation purposes.

## 5. Future Era
- **Virtual and Remote Centers:** Digital/virtual markets partly detached from physical geography.
- **Critical Resource + Basic Survival Balance:** Even with advanced technology, rare strategic resources and basic vital needs decide settlement (e.g. spice + underground aquifer in *Dune* / Arrakeen).

## 6. Golden Rule: Evolution and Momentum
When a new era or need arises, do not immediately add a new city. Ask first: **"Can a nearby existing city that already has capital, population, and infrastructure adapt to this new role?"** More often than not an established city in a slightly less ideal spot crushes its new rival through momentum; failed cities of an old era stay on the map as **ruins or declining towns**.

## Tool Link
Use `scripts/city_placement_scorer.py` to score candidate coordinates across the 5 eras.
