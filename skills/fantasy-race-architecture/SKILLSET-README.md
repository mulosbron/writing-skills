# Fantasy Race & Species Architecture Skillset (for `writing-skills`)

A drop-in AI agent skillset, Node.js tool suite, and CLI toolkit designed for the **`writing-skills`** repository. It translates the **Internal-First Worldbuilding Methodology** (inspired by [this video essay](https://www.youtube.com/watch?v=R3_scuMyqUg)) into structured agent skills, JSON schemas, diagnostic tools, and story-bible exporters.

## Core Philosophy

Most fantasy races fail because they are built as **"people in costumes"**—default humans with visual checkboxes toggled on (pointy ears, wings, blue skin) or borrowed superficially from Tolkien's standardization. When a crisis happens (*"Someone fires a gun. Who stays? Who flees? Who fired it?"*), external appearance gives no answers.

This skillset enforces four interconnected disciplines:

1. **Internal-First Design (`internal-first-race-designer`)**: Build unseen cognitive, sensory, temporal, and instinctive wiring first—making *being alive* mean something fundamentally different—before deriving posture, movement, and anatomy.
2. **Balance Pattern Matrix (`balance-pattern-architect`)**: Design odd-numbered casts (3, 5, etc.) around shared internal spectrums with a baseline anchor (often humans) and opposing extremes, either aligned or cross-mixed.
3. **Congruent Evolution Loop & Maze Constraints (`congruent-evolution-loop`)**: Treat worldbuilding as a maze built by walls (constraints) so cause naturally drives effect across the iterative loop: `Environment -> Internal -> External/Culture -> Environment`.
4. **The Gunshot Test (`gunshot-test-validator`)**: Stress-test any multi-race cast against a high-stakes inciting incident to verify that reactions emerge deterministically from internal wiring rather than authorial whim.

---

## Repository Structure

```text
fantasy-race-architecture/
├── SKILL.md
├── SKILLSET-README.md
├── package.json
├── schemas/
│   └── species-cast.schema.json
├── (sub-skill folders at this level)
│   ├── internal-first-race-designer/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   ├── internal-traits-taxonomy.md
│   │   │   ├── anti-costume-checklist.md
│   │   │   └── tolkien-standardization-notes.md
│   │   └── templates/
│   │       └── species-bible-entry.md
│   ├── balance-pattern-architect/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   └── spectrum-axes-library.md
│   │   └── templates/
│   │       └── balance-matrix-template.json
│   ├── congruent-evolution-loop/
│   │   ├── SKILL.md
│   │   ├── references/
│   │   │   └── maze-constraints-guide.md
│   │   └── examples/
│   │       └── shore-hill-mountain-case-study.json
│   └── gunshot-test-validator/
│       ├── SKILL.md
│       └── templates/
│           └── gunshot-scenario-report.md
├── tools/
│   ├── tool-manifest.json
│   ├── balance-matrix.tool.js
│   ├── evolution-loop.tool.js
│   ├── costume-detector.tool.js
│   └── gunshot-simulator.tool.js
├── scripts/
│   ├── cli.js
│   ├── validate-skills.js
│   └── export-story-bible.js
└── tests/
    └── run-tests.js
```

---

## Integration into `writing-skills`

This bundle is already integrated as `skills/fantasy-race-architecture/`. Run every command below from that folder. Optionally, register the function definitions in `tools/tool-manifest.json` with your agent runtime (MCP, OpenAI tool calling, Gemini function declarations, or Claude tool use).

---

## Quickstart (Zero External Dependencies — Node.js 18+)

```bash
# Run automated tests
npm test

# Validate all SKILL.md files, references, and JSON examples
npm run validate

# Run the unified CLI against the included Shore/Hill/Mountain case study
node scripts/cli.js audit-costume congruent-evolution-loop/examples/shore-hill-mountain-case-study.json
node scripts/cli.js check-loop congruent-evolution-loop/examples/shore-hill-mountain-case-study.json
node scripts/cli.js gunshot-test congruent-evolution-loop/examples/shore-hill-mountain-case-study.json --trigger "Someone fires a gun during the coastal parade"

# Generate a new 3-race Balance Pattern matrix (aligned or cross-mixed)
node scripts/cli.js balance --races 3 --mode cross-mixed --axes visual_brightness,imagination,fear_response

# Export a cast JSON to a Story Bible Markdown document
node scripts/export-story-bible.js congruent-evolution-loop/examples/shore-hill-mountain-case-study.json ./story-bible-races.md
```
