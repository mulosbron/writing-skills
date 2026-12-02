'use strict';

const assert = require('assert');
const fs = require('fs');
const path = require('path');
const {
  generateBalanceMatrix,
  auditCostumeRisk,
  checkEvolutionLoop,
  runGunshotTest
} = require('../tools');
const { compileStoryBibleMarkdown } = require('../scripts/export-story-bible');

const CASE_STUDY_PATH = path.resolve(
  __dirname,
  '../congruent-evolution-loop/examples/shore-hill-mountain-case-study.json'
);
const caseStudy = JSON.parse(fs.readFileSync(CASE_STUDY_PATH, 'utf8'));

let passed = 0;
function test(name, fn) {
  fn();
  passed++;
  console.log(`  [PASS] ${name}`);
}

console.log('Running @writing-skills/fantasy-race-architecture test suite...');

test('generateBalanceMatrix creates 3-race cross-mixed matrix with baseline middle', () => {
  const matrix = generateBalanceMatrix({
    raceCount: 3,
    mode: 'cross-mixed',
    axes: ['visual_brightness', 'imagination', 'fear_response']
  });
  assert.strictEqual(matrix.species.length, 3);
  assert.strictEqual(matrix.warnings.length, 0);
  assert.strictEqual(matrix.species[1].roleInBalance, 'baseline-middle');
});

test('generateBalanceMatrix warns when raceCount is even', () => {
  const matrix = generateBalanceMatrix({ raceCount: 4, mode: 'aligned' });
  assert.strictEqual(matrix.species.length, 4);
  assert.strictEqual(matrix.warnings.length, 1);
});

test('auditCostumeRisk passes canonical Shore/Hill/Mountain case study', () => {
  const report = auditCostumeRisk(caseStudy);
  assert.strictEqual(report.overallPass, true);
  assert.strictEqual(report.averageCostumeRiskScore, 0);
});

test('auditCostumeRisk flags superficial "People in Costumes" draft', () => {
  const badDraft = {
    worldName: 'Shallow Costume World',
    species: [
      {
        id: 'blue_elves',
        name: 'Blue-Skinned Elves',
        internalTraits: {
          sensoryPerception: '[TBD]',
          imaginationMode: '',
          fearResponse: '',
          timeAndPatience: '',
          selfPerception: ''
        },
        externalManifestations: {
          postureAndMovement: '',
          physicalTraits: ['pointy ears', 'blue skin', 'wings'],
          causalLinks: []
        }
      }
    ]
  };
  const report = auditCostumeRisk(badDraft);
  assert.strictEqual(report.overallPass, false);
  assert.ok(report.averageCostumeRiskScore >= 70);
});

test('checkEvolutionLoop passes canonical Shore/Hill/Mountain case study at 100%', () => {
  const report = checkEvolutionLoop(caseStudy);
  assert.strictEqual(report.overallPass, true);
  assert.strictEqual(report.averageCongruenceScore, 100);
  assert.strictEqual(report.environmentDiversityPass, true);
});

test('runGunshotTest passes canonical case study with divergent stances and plausible shooters', () => {
  const report = runGunshotTest(caseStudy);
  assert.strictEqual(report.overallPass, true);
  assert.ok(report.uniqueStanceCount >= 2);
  assert.ok(report.plausibleShooters.length >= 1);
});

test('compileStoryBibleMarkdown produces valid Markdown with all species headings', () => {
  const md = compileStoryBibleMarkdown(caseStudy);
  assert.ok(md.includes('## The Squares (Shore Folk)'));
  assert.ok(md.includes('## The Triangles (Hill Protectors)'));
  assert.ok(md.includes('## The Circles (Mountain Pretenders)'));
});

console.log(`\nAll ${passed} tests passed.`);
