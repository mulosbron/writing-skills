'use strict';

function hasText(val) {
  return typeof val === 'string' && val.trim().length >= 8 && !/^\[.*\]$/.test(val.trim());
}

/**
 * Checks the 4-stage Congruent Evolution Loop:
 * 1) Environment & perceptual effect
 * 2) Environment -> Internal alignment
 * 3) Internal + Environment -> External & Culture causal links
 * 4) Inter-species geographic/social feedback loop
 * @param {object} cast
 */
function checkEvolutionLoop(cast) {
  if (!cast || !Array.isArray(cast.species)) {
    throw new Error('Invalid species cast: missing species array.');
  }

  const speciesChecks = cast.species.map((sp) => {
    const env = sp.environment || {};
    const internal = sp.internalTraits || {};
    const ext = sp.externalManifestations || {};
    const culture = sp.culture || {};

    const stage1Environment = hasText(env.biome) && hasText(env.terrain) && hasText(env.perceptualEffect);
    const stage2Internal = hasText(internal.sensoryPerception) && hasText(internal.selfPerception) && hasText(internal.fearResponse);
    const stage3External =
      hasText(ext.postureAndMovement) &&
      Array.isArray(ext.causalLinks) &&
      ext.causalLinks.some((l) => hasText(l.from) && hasText(l.to) && hasText(l.mechanism));
    const stage4CultureLoop =
      hasText(culture.socialRole) &&
      Array.isArray(culture.ritualsOrArtifacts) &&
      culture.ritualsOrArtifacts.length > 0 &&
      hasText(culture.interSpeciesDynamic);

    const passedStages = [stage1Environment, stage2Internal, stage3External, stage4CultureLoop].filter(Boolean).length;
    const gaps = [];
    if (!stage1Environment) gaps.push('Stage 1 (Environment): Define biome, terrain, and perceptualEffect.');
    if (!stage2Internal) gaps.push('Stage 2 (Internal): Define sensoryPerception, selfPerception, and fearResponse.');
    if (!stage3External) gaps.push('Stage 3 (External): Add postureAndMovement and at least one causalLink.');
    if (!stage4CultureLoop) gaps.push('Stage 4 (Culture/Feedback): Define socialRole, ritualsOrArtifacts, and interSpeciesDynamic.');

    return {
      speciesId: sp.id,
      speciesName: sp.name,
      stages: {
        environment: stage1Environment,
        internal: stage2Internal,
        external: stage3External,
        cultureLoop: stage4CultureLoop
      },
      congruenceScore: Math.round((passedStages / 4) * 100),
      gaps
    };
  });

  // Check environment uniqueness across species (avoiding all species in identical terrain)
  const biomes = new Set(cast.species.map((s) => (s.environment?.biome || '').toLowerCase().trim()).filter(Boolean));
  const environmentDiversityPass = biomes.size >= Math.min(cast.species.length, 2);

  const avgCongruence = Math.round(
    speciesChecks.reduce((sum, s) => sum + s.congruenceScore, 0) / Math.max(1, speciesChecks.length)
  );

  return {
    worldName: cast.worldName || 'Unnamed World',
    averageCongruenceScore: avgCongruence,
    environmentDiversityPass,
    overallPass: avgCongruence === 100 && environmentDiversityPass,
    speciesChecks
  };
}

module.exports = {
  checkEvolutionLoop
};
