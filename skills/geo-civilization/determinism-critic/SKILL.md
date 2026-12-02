---
name: determinism-critic
description: Detects excessive geographic determinism in worldbuilding or historical analysis and rebalances designs with human agency, technology, institutions, ideology, and contingency. Use when reviewing a civilization or border design before it is final.
---

# Determinism Critic

No civilization can be separated from geography, but a grand narrative that explains everything 100% by geography destroys historical and fictional depth. Run every civilization or border design through these 5 tests before publishing:

## 1. Chicken-and-Egg Test (Technology and Value)
- Geography only matters to the extent that existing technology and the social system can use it.
- *Example:* Even if the golden city of "El Dorado" lies in your backyard, it will not make you rich if you cannot reach it, lack mining technology, do not value gold, or wreck your own economy with hyperinflation.
- **Question:** Which technology, institution, and cultural value does this society need to use its geographic opportunity?

## 2. Cherry-Picking and Counterexample Test
- Do not assume a single geographic rule is absolute; put counterexamples on the table:
  - *"Large island states unite their own island first"* -> true of Japan/Tokugawa, but the Angevin and Majapahit empires held overseas land before fully uniting their home islands.
  - *"Tropical civilizations form in mountains to escape disease"* -> arguable for the Andes, but the Khmer and Majapahit built giant empires in low tropical plains.
  - *"Superior geography guarantees victory"* -> in the Punic Wars Carthage's geography was far better than Rome's; military institutions, values, and systematic innovation decided the outcome.

## 3. Human Agency and Institutions (5 Missing Variables)
When explaining a civilization's rise or fall, add at least two of these 5 human layers alongside geography:
1. **Political and Legal Institutions:** Integration with local structures, tax/military system, state capacity.
2. **Ideology and Religion:** Motivation for expansion, ideas of legitimacy, supra-tribal unifying beliefs.
3. **Technological Innovation:** Open-sea seafaring, irrigation engineering, flexible military tactics.
4. **Economic and Social Choices:** How wealth accumulates, the power of the merchant class, rejecting urbanization (Cahokia).
5. **Pure Chance and Historical Breaks:** Epidemics, changes of leader, unexpected alliances.

## 4. The "Push-Pull Dance" Principle
Write a civilization not as a one-way equation derived from geography but as a **continuous push-pull dance**:
`Geographic Problem/Opportunity -> Human Cooperation & Technology -> New Environmental/Political Problem -> New Adaptation`

## Tool Link
Run `scripts/determinism_auditor.py` to score a civilization JSON file automatically and report determinism risks.
