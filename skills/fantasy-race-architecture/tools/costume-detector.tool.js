'use strict';

const SUPERFICIAL_KEYWORDS = [
  'pointy ears', 'pointed ears', 'blue skin', 'green skin', 'red skin',
  'horns', 'wings', 'tail', 'flaming red hair', 'blue hair', 'purple eyes',
  'sharp teeth', 'fangs', 'scales', 'glowing eyes'
];

const INTERNAL_FIELDS = [
  'sensoryPerception',
  'imaginationMode',
  'fearResponse',
  'timeAndPatience',
  'selfPerception'
];

function isPlaceholder(val) {
  if (!val || typeof val !== 'string') return true;
  const trimmed = val.trim();
  return trimmed.length < 8 || /^\[.*\]$/.test(trimmed) || /tbd|todo/i.test(trimmed);
}

/**
 * Audits a species cast for the "People in Costumes" anti-pattern.
 * Score 0 = deeply internal-first; Score 100 = pure costume/visual checkboxes.
 * @param {object} cast
 */
function auditCostumeRisk(cast) {
  if (!cast || !Array.isArray(cast.species)) {
    throw new Error('Invalid species cast: missing species array.');
  }

  const results = cast.species.map((sp) => {
    const findings = [];
    let riskScore = 0;

    // 1. Check internal trait completeness
    const internal = sp.internalTraits || {};
    let populatedInternal = 0;
    for (const field of INTERNAL_FIELDS) {
      if (!isPlaceholder(internal[field])) {
        populatedInternal++;
      } else {
        riskScore += 14;
        findings.push(`Missing or placeholder internal trait: "${field}".`);
      }
    }

    // 2. Check posture & movement (manner of movement from internal wiring)
    const ext = sp.externalManifestations || {};
    if (isPlaceholder(ext.postureAndMovement)) {
      riskScore += 15;
      findings.push('Missing postureAndMovement: internal traits should manifest in how the species stands and moves.');
    }

    // 3. Check causal links explaining external traits
    const causalLinks = Array.isArray(ext.causalLinks) ? ext.causalLinks : [];
    const validCausalLinks = causalLinks.filter(
      (link) => link && !isPlaceholder(link.from) && !isPlaceholder(link.to) && !isPlaceholder(link.mechanism)
    );
    if (validCausalLinks.length === 0) {
      riskScore += 20;
      findings.push('No valid causalLinks connecting internal/environmental constraints to external traits.');
    }

    // 4. Scan physicalTraits for ungrounded superficial visual checkboxes
    const physicalText = (Array.isArray(ext.physicalTraits) ? ext.physicalTraits.join(' ') : '').toLowerCase();
    const matchedCostumeCues = SUPERFICIAL_KEYWORDS.filter((kw) => physicalText.includes(kw));
    if (matchedCostumeCues.length > 0 && validCausalLinks.length < matchedCostumeCues.length) {
      riskScore += Math.min(25, matchedCostumeCues.length * 10);
      findings.push(
        `Detected visual-checkbox cues (${matchedCostumeCues.join(', ')}) without matching causal explanations.`
      );
    }

    riskScore = Math.min(100, Math.max(0, riskScore));
    const rating =
      riskScore <= 20 ? 'INTERNAL-FIRST (PASS)' :
      riskScore <= 45 ? 'MIXED / NEEDS DEEPER WIRING' :
      'PEOPLE-IN-COSTUMES RISK (FAIL)';

    return {
      speciesId: sp.id,
      speciesName: sp.name,
      populatedInternalCount: populatedInternal,
      totalInternalFields: INTERNAL_FIELDS.length,
      validCausalLinkCount: validCausalLinks.length,
      costumeRiskScore: riskScore,
      rating,
      findings
    };
  });

  const averageRiskScore = Math.round(
    results.reduce((sum, r) => sum + r.costumeRiskScore, 0) / Math.max(1, results.length)
  );

  return {
    worldName: cast.worldName || 'Unnamed World',
    averageCostumeRiskScore: averageRiskScore,
    overallPass: averageRiskScore <= 35 && results.every((r) => r.costumeRiskScore <= 45),
    speciesAudits: results
  };
}

module.exports = {
  auditCostumeRisk
};
