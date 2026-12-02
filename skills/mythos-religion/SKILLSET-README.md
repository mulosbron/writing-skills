# Mythos & Religion Worldbuilding Skillset

Agent skills and Python CLI tools for designing **religions, pantheons, mythology, deity cosmology, and urban legends** for fantasy universes, tabletop role-playing games (TTRPG/D&D), and fiction. Distilled from 7 core worldbuilding methodologies (source videos in `manifest.json`).

## CLI Quick Start

All scripts use only the Python 3 standard library and run individually or through `tools/mythos_cli.py`:

```bash
python3 tools/mythos_cli.py --help

# 1. Generate a pantheon (3-6-9 pyramid, dual-dichotomy, or kami-local)
python3 tools/mythos_cli.py pantheon --model pyramid-369 --format markdown
python3 tools/mythos_cli.py pantheon --model dual-dichotomy --format json --output my_pantheon.json
python3 tools/mythos_cli.py pantheon --model kami-local --count 6

# 2. Build a science-adjacent religion sociology
python3 tools/mythos_cli.py religion --environment rainforest --corpse destroy --theism polytheistic --worship formal --involvement indirect

# 3. Audit a pantheon for plot contrivance and bloat
python3 tools/mythos_cli.py audit --input tools/examples/sample_pantheon.json

# 4. Generate an urban legend or simulate its cultural mutation
python3 tools/mythos_cli.py legend --tone dark --setting forest --format markdown
python3 tools/mythos_cli.py legend --tone positive --setting lake --mutate-to "imperial-monotheism"

# 5. Generate poetic motifs, a chant skeleton, and in-world oaths/idioms
python3 tools/mythos_cli.py liturgy --deity "Skorus" --role death --count 3
```
