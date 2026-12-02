---
name: magic-system-auditor
description: Audits an existing magic system against the 6 Common Magic System Mistakes, Triangle of Story (Plot-Character-Setting-Theme) integration, deus ex machina risk, and world-logic stress tests. Use when the user wants a magic system critiqued, weak points found, logic errors hunted, or revision advice.
---
# magic-system-auditor

A critical review guide that audits a finished or draft magic system for 6 common mistakes, Triangle of Story integration, and in-world consistency (world logic).

## When to Use

- When the user shares an existing magic system and asks for feedback
- When checking whether magic feels like a cheap solution (deus ex machina) in a fight scene or finale
- When examining whether the magic system contradicts society, weapons technology, economy, and character development
- Before or after running `tools/magic_system_auditor.py` for an automated audit

## Steps

### 1. Scan for the Six Big Mistakes

Scan the system in order against the 6 criteria in `references/six-mistakes-checklist.md`:

1. **Everything's a Nail:** Does the character solve every conflict with the same magical move? Do changes of place and conditions force new creative uses?
2. **Missing Limitations:** Are the powers effortless? Are at least 2-3 of the 8 limitation types active (resource dependence, physical/mental cost, innate ability, knowledge/skill, cultural/legal ban, magical interference, time/place restriction, binding agreement)?
3. **The "You Need Hard Magic" Fallacy:** Has the system been made needlessly mathematical? If the story's emotion calls for mystery or mythology, would a soft or hybrid approach fit better?
4. **Disconnection from the Triangle of Story:** Is the magic merely a cool combat mechanic, or does it feed Theme at the intersection of Plot, Character, and Setting?
5. **The Sloppy Buffet Problem:** Have elements + mind reading + demon summoning + time travel been thrown into one pot? Can it be reduced to a simple structure derived from a single core principle?
6. **Instant Mastery:** Does the character master it without training and failure? Is a "Level 10" master/antagonist shown early to build a curiosity loop against the "Level 1" protagonist?

### 2. Ask the 5 Triangle of Story Integration Questions

- How does the magic force the character into a hard moral choice that reveals their true nature?
- How does the magic compel the character to grow and change?
- How does the magic create conflict between different characters?
- How does the magic shape society, class hierarchy, and status markers?
- Which unique action and setting set pieces, possible only with this system, does the magic enable?

### 3. World-Logic Stress Test (World-Logic Audit)

Apply the principles in `references/world-logic-stress-tests.md`:

- **Countermeasure Test:** If this magic is common in the world, why do enemies and ordinary people still use old weapons/armor or methods against it? (E.g. if metal-bending mages exist, why does everyone wear metal armor instead of resin-hardened leather or wood?)
- **Eagles Test:** Does a fun or side power (quirky power) trigger the reader's question "Why didn't they just use this to solve the problem right away?" at a critical knot?
- **In-Text vs. Paratextual Rule Test:** Are the rules clear only in the author's notes or a game manual, or does the reader feel them in the text?

### 4. Produce the Audit Report and a Concrete Revision Plan

For every finding give: (a) the violated principle, (b) the concrete risk in the story, (c) a revision that can be applied in one step. If a system is defined in JSON, also produce a numeric audit report with `python3 tools/magic_system_auditor.py --input <file.json>`.

## Gotchas

- **Do Not Be a Hard Magic Zealot:** A system being soft is not a mistake; the mistake is resolving the final conflict with soft magic without setting it up.
- **Do Not Fixate on Aesthetics:** Do not dwell on visual style (flame color, staff shape) and skip missing limitations, costs, and social impact.
