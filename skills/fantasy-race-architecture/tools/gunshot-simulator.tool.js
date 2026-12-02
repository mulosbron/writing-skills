'use strict';

function classifyStance(text) {
  const lower = (text || '').toLowerCase();
  if (/stay|charge|surge|toward|advance|shield|protect|confront/.test(lower)) {
    return 'STAYS / ADVANCES';
  }
  if (/flee|retreat|panic|scatter|run away|withdraw|hide/.test(lower)) {
    return 'FLEES / RETREATS';
  }
  if (/freeze|hesitate|wait|watch/.test(lower)) {
    return 'FREEZES / HESITATES';
  }
  return 'UNCLASSIFIED (NEEDS CLEARER CONSTRAINT)';
}

/**
 * Runs the "Gunshot Test" across a cast of species.
 * Checks whether different species produce genuinely divergent, constraint-driven reactions
 * and whether at least one plausible shooter emerges from internal + cultural walls.
 * @param {object} cast
 * @param {string} [customTrigger]
 */
function runGunshotTest(cast, customTrigger) {
  if (!cast || !Array.isArray(cast.species)) {
    throw new Error('Invalid species cast: missing species array.');
  }

  const trigger =
    customTrigger ||
    cast.incitingCrisis?.prompt ||
    'Three races stand in the same place. Someone fires a gun. Who stays? Who flees? And who fired it?';

  const constraints = cast.incitingCrisis?.constraints || ['Guns are lethal and immediately signal established danger.'];

  const reactions = cast.species.map((sp) => {
    const behavior = sp.gunshotBehavior || {};
    const primaryAction = behavior.primaryAction || sp.internalTraits?.fearResponse || '';
    const stance = classifyStance(primaryAction);
    const grounded =
      typeof behavior.reasoningFromConstraints === 'string' &&
      behavior.reasoningFromConstraints.trim().length >= 15 &&
      !/^\[.*\]$/.test(behavior.reasoningFromConstraints.trim());

    return {
      speciesId: sp.id,
      speciesName: sp.name,
      stance,
      primaryAction: primaryAction || '[No reaction defined]',
      couldHaveFired: Boolean(behavior.couldHaveFired),
      groundedInConstraints: grounded,
      reasoningFromConstraints: behavior.reasoningFromConstraints || '[Missing constraint reasoning]'
    };
  });

  const uniqueStances = new Set(reactions.map((r) => r.stance).filter((s) => !s.startsWith('UNCLASSIFIED')));
  const plausibleShooters = reactions.filter((r) => r.couldHaveFired).map((r) => r.speciesName);
  const allGrounded = reactions.every((r) => r.groundedInConstraints);

  const diagnostics = [];
  if (uniqueStances.size < 2) {
    diagnostics.push('Low behavioral divergence: multiple species react identically under lethal threat.');
  }
  if (plausibleShooters.length === 0) {
    diagnostics.push('No plausible shooter identified from the cast constraints.');
  }
  if (!allGrounded) {
    diagnostics.push('One or more species lack explicit reasoningFromConstraints explaining their reflex.');
  }

  return {
    worldName: cast.worldName || 'Unnamed World',
    trigger,
    activeConstraints: constraints,
    uniqueStanceCount: uniqueStances.size,
    plausibleShooters,
    overallPass: uniqueStances.size >= 2 && plausibleShooters.length >= 1 && allGrounded,
    diagnostics,
    reactions
  };
}

module.exports = {
  runGunshotTest
};
