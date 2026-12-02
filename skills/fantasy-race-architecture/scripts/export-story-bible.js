#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');

/**
 * Compiles a species cast JSON into a Markdown Story Bible document.
 * @param {object} cast
 * @returns {string}
 */
function compileStoryBibleMarkdown(cast) {
  const lines = [];
  lines.push(`# Story Bible — Species Architecture: ${cast.worldName || 'Untitled World'}`);
  lines.push('');

  if (cast.sourceReference) {
    lines.push(`> Reference Methodology: ${cast.sourceReference}`);
    lines.push('');
  }

  if (Array.isArray(cast.balanceAxes) && cast.balanceAxes.length > 0) {
    lines.push('## Balance Pattern Matrix');
    lines.push('');
    lines.push('| Axis | Low Pole | Middle Baseline | High Pole |');
    lines.push('| --- | --- | --- | --- |');
    for (const axis of cast.balanceAxes) {
      lines.push(`| **${axis.name}** | ${axis.lowPole} | ${axis.middleBaseline} | ${axis.highPole} |`);
    }
    lines.push('');
  }

  for (const sp of cast.species || []) {
    lines.push(`## ${sp.name}`);
    lines.push('');
    if (sp.roleInBalance) {
      lines.push(`- **Balance Role**: \`${sp.roleInBalance}\``);
    }

    lines.push('');
    lines.push('### 1. Environment & Perceptual Horizon');
    lines.push(`- **Biome / Terrain**: ${sp.environment?.biome || 'N/A'} — ${sp.environment?.terrain || 'N/A'}`);
    lines.push(`- **Perceptual Effect of Place**: ${sp.environment?.perceptualEffect || 'N/A'}`);

    lines.push('');
    lines.push('### 2. Internal Wiring');
    lines.push(`- **Sensory Perception**: ${sp.internalTraits?.sensoryPerception || 'N/A'}`);
    lines.push(`- **Imagination**: ${sp.internalTraits?.imaginationMode || 'N/A'}`);
    lines.push(`- **Fear Response**: ${sp.internalTraits?.fearResponse || 'N/A'}`);
    lines.push(`- **Time & Patience**: ${sp.internalTraits?.timeAndPatience || 'N/A'}`);
    lines.push(`- **Self-Perception**: ${sp.internalTraits?.selfPerception || 'N/A'}`);
    if (sp.internalTraits?.moralAwareness) {
      lines.push(`- **Moral Awareness**: ${sp.internalTraits.moralAwareness}`);
    }

    lines.push('');
    lines.push('### 3. External Manifestation & Causal Links');
    lines.push(`- **Posture & Movement**: ${sp.externalManifestations?.postureAndMovement || 'N/A'}`);
    for (const link of sp.externalManifestations?.causalLinks || []) {
      lines.push(`- **Causal Domino**: *${link.from}* -> **${link.to}** (${link.mechanism})`);
    }

    lines.push('');
    lines.push('### 4. Culture & Inter-Species Dynamics');
    lines.push(`- **Social Role**: ${sp.culture?.socialRole || 'N/A'}`);
    lines.push(`- **Artifacts / Rituals**: ${(sp.culture?.ritualsOrArtifacts || []).join('; ') || 'N/A'}`);
    lines.push(`- **Inter-Species Dynamic**: ${sp.culture?.interSpeciesDynamic || 'N/A'}`);

    if (sp.gunshotBehavior) {
      lines.push('');
      lines.push('### 5. Gunshot Test Response');
      lines.push(`- **Primary Action**: ${sp.gunshotBehavior.primaryAction}`);
      lines.push(`- **Constraint Reasoning**: ${sp.gunshotBehavior.reasoningFromConstraints}`);
      lines.push(`- **Plausible Shooter**: ${sp.gunshotBehavior.couldHaveFired ? 'Yes' : 'No'}`);
    }

    lines.push('');
  }

  return lines.join('\n');
}

if (require.main === module) {
  const [, , inputFile, outputFile] = process.argv;
  if (!inputFile) {
    console.error('Usage: node scripts/export-story-bible.js <cast.json> [output.md]');
    process.exit(1);
  }
  const cast = JSON.parse(fs.readFileSync(path.resolve(process.cwd(), inputFile), 'utf8'));
  const md = compileStoryBibleMarkdown(cast);
  if (outputFile) {
    fs.writeFileSync(path.resolve(process.cwd(), outputFile), md, 'utf8');
    console.log(`Exported Story Bible to ${outputFile}`);
  } else {
    console.log(md);
  }
}

module.exports = {
  compileStoryBibleMarkdown
};
