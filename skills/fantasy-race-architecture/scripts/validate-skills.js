#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
// Sub-skills live directly under the bundle folder, next to tools/ and scripts/.
const SKILLS_DIR = ROOT;
const NON_SKILL_DIRS = new Set(['tools', 'scripts', 'schemas', 'tests', 'node_modules']);

function parseFrontmatter(content) {
  const match = content.match(/^---\r?\n([\s\S]*?)\r?\n---/);
  if (!match) return null;
  const block = match[1];
  const nameMatch = block.match(/^name:\s*(.+)$/m);
  const descMatch = block.match(/^description:\s*(.+)$/m);
  return {
    name: nameMatch ? nameMatch[1].trim() : null,
    description: descMatch ? descMatch[1].trim() : null
  };
}

function validate() {
  const errors = [];
  const skillDirs = fs.readdirSync(SKILLS_DIR).filter((entry) => {
    return !NON_SKILL_DIRS.has(entry) && fs.statSync(path.join(SKILLS_DIR, entry)).isDirectory();
  });

  if (skillDirs.length === 0) {
    errors.push('No skill directories found.');
  }

  for (const dir of skillDirs) {
    const skillPath = path.join(SKILLS_DIR, dir, 'SKILL.md');
    if (!fs.existsSync(skillPath)) {
      errors.push(`Missing SKILL.md in ${dir}`);
      continue;
    }
    const content = fs.readFileSync(skillPath, 'utf8');
    const fm = parseFrontmatter(content);
    if (!fm || !fm.name || !fm.description) {
      errors.push(`Invalid YAML frontmatter in ${dir}/SKILL.md (requires name and description).`);
    } else if (fm.name !== dir) {
      errors.push(`Frontmatter name "${fm.name}" does not match folder name "${dir}".`);
    }

    // Check relative references mentioned in backticks (references/..., templates/..., examples/...)
    const relRefs = content.match(/(?:references|templates|examples)\/[a-zA-Z0-9._-]+\.(?:md|json)/g) || [];
    for (const ref of relRefs) {
      const target = path.join(SKILLS_DIR, dir, ref);
      if (!fs.existsSync(target)) {
        errors.push(`Broken reference "${ref}" in ${dir}/SKILL.md`);
      }
    }
  }

  // Validate tool-manifest.json and module paths
  const manifestPath = path.join(ROOT, 'tools', 'tool-manifest.json');
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  for (const tool of manifest.tools || []) {
    const modPath = path.join(ROOT, tool.module);
    if (!fs.existsSync(modPath)) {
      errors.push(`Tool manifest points to missing module: ${tool.module}`);
    }
  }

  // Validate all JSON files in schemas/, templates/, examples/
  const jsonTargets = [
    path.join(ROOT, 'package.json'),
    path.join(ROOT, 'schemas', 'species-cast.schema.json'),
    path.join(ROOT, 'tools', 'tool-manifest.json'),
    path.join(ROOT, 'balance-pattern-architect', 'templates', 'balance-matrix-template.json'),
    path.join(ROOT, 'congruent-evolution-loop', 'examples', 'shore-hill-mountain-case-study.json')
  ];
  for (const jf of jsonTargets) {
    try {
      JSON.parse(fs.readFileSync(jf, 'utf8'));
    } catch (e) {
      errors.push(`Invalid JSON in ${path.relative(ROOT, jf)}: ${e.message}`);
    }
  }

  if (errors.length > 0) {
    console.error('Skillset validation FAILED:');
    for (const err of errors) console.error(`  - ${err}`);
    process.exit(1);
  }

  console.log(`Skillset validation PASSED (${skillDirs.length} skills, ${manifest.tools.length} tools, ${jsonTargets.length} JSON files verified).`);
}

validate();
