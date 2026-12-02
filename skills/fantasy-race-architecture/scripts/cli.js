#!/usr/bin/env node
'use strict';

const fs = require('fs');
const path = require('path');
const {
  generateBalanceMatrix,
  auditCostumeRisk,
  checkEvolutionLoop,
  runGunshotTest
} = require('../tools');
const { compileStoryBibleMarkdown } = require('./export-story-bible');

function parseFlags(args) {
  const flags = {};
  const positional = [];
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg.startsWith('--')) {
      const key = arg.slice(2);
      const next = args[i + 1];
      if (next && !next.startsWith('--')) {
        flags[key] = next;
        i++;
      } else {
        flags[key] = true;
      }
    } else {
      positional.push(arg);
    }
  }
  return { flags, positional };
}

function loadJsonFile(filePath) {
  const resolved = path.resolve(process.cwd(), filePath);
  if (!fs.existsSync(resolved)) {
    throw new Error(`File not found: ${resolved}`);
  }
  return JSON.parse(fs.readFileSync(resolved, 'utf8'));
}

function printHelp() {
  console.log(`
race-kit — Fantasy Race & Species Architecture CLI (writing-skills)

Commands:
  balance [--races 3] [--mode aligned|cross-mixed] [--axes a,b,c] [--world "Name"] [--out file.json]
      Generate an odd-numbered Balance Pattern matrix for a species cast.

  audit-costume <cast.json>
      Audit a species cast for the "People in Costumes" anti-pattern.

  check-loop <cast.json>
      Verify the 4-stage Congruent Evolution Loop (Environment -> Internal -> External -> Culture).

  gunshot-test <cast.json> [--trigger "Custom crisis prompt"]
      Stress-test a species cast with the Gunshot Test ("Who stays? Who flees? Who fired it?").

  export-bible <cast.json> [output.md]
      Export a species cast JSON into a Story Bible Markdown document.
`);
}

function main() {
  const [, , command, ...rest] = process.argv;
  if (!command || command === 'help' || command === '--help' || command === '-h') {
    printHelp();
    process.exit(0);
  }

  const { flags, positional } = parseFlags(rest);

  try {
    if (command === 'balance') {
      const axes = typeof flags.axes === 'string'
        ? flags.axes.split(',').map((s) => s.trim()).filter(Boolean)
        : undefined;
      const result = generateBalanceMatrix({
        raceCount: flags.races ? Number(flags.races) : 3,
        mode: flags.mode || 'cross-mixed',
        axes,
        worldName: flags.world || 'New Balance Pattern Setting'
      });
      const jsonOut = JSON.stringify(result, null, 2);
      if (flags.out) {
        fs.writeFileSync(path.resolve(process.cwd(), flags.out), jsonOut, 'utf8');
        console.log(`Balance matrix written to ${flags.out}`);
      } else {
        console.log(jsonOut);
      }
      return;
    }

    if (command === 'audit-costume') {
      if (!positional[0]) throw new Error('Usage: race-kit audit-costume <cast.json>');
      const cast = loadJsonFile(positional[0]);
      const report = auditCostumeRisk(cast);
      console.log(JSON.stringify(report, null, 2));
      process.exit(report.overallPass ? 0 : 2);
    }

    if (command === 'check-loop') {
      if (!positional[0]) throw new Error('Usage: race-kit check-loop <cast.json>');
      const cast = loadJsonFile(positional[0]);
      const report = checkEvolutionLoop(cast);
      console.log(JSON.stringify(report, null, 2));
      process.exit(report.overallPass ? 0 : 2);
    }

    if (command === 'gunshot-test') {
      if (!positional[0]) throw new Error('Usage: race-kit gunshot-test <cast.json> [--trigger "..."]');
      const cast = loadJsonFile(positional[0]);
      const report = runGunshotTest(cast, typeof flags.trigger === 'string' ? flags.trigger : undefined);
      console.log(JSON.stringify(report, null, 2));
      process.exit(report.overallPass ? 0 : 2);
    }

    if (command === 'export-bible') {
      if (!positional[0]) throw new Error('Usage: race-kit export-bible <cast.json> [output.md]');
      const cast = loadJsonFile(positional[0]);
      const md = compileStoryBibleMarkdown(cast);
      if (positional[1]) {
        fs.writeFileSync(path.resolve(process.cwd(), positional[1]), md, 'utf8');
        console.log(`Story Bible exported to ${positional[1]}`);
      } else {
        console.log(md);
      }
      return;
    }

    throw new Error(`Unknown command: "${command}". Run with --help for usage.`);
  } catch (err) {
    console.error(`Error: ${err.message}`);
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}
