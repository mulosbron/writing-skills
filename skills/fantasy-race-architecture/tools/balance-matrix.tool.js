'use strict';

const BUILTIN_AXES = {
  visual_brightness: {
    id: 'visual_brightness',
    name: 'Visual Luminance Perception',
    lowPole: 'Sees everything as dark/dim',
    middleBaseline: 'Sees the real world at balanced light',
    highPole: 'Sees everything as visibly brighter'
  },
  imagination: {
    id: 'imagination',
    name: 'Imagination & Mind-Eye Link',
    lowPole: 'Lacks imagination entirely',
    middleBaseline: 'Imagines as humans do',
    highPole: 'Imagines concretely in perceived space'
  },
  fear_response: {
    id: 'fear_response',
    name: 'Instinctive Fear Response',
    lowPole: 'Flees or freezes under threat',
    middleBaseline: 'Evaluates threat situationally',
    highPole: 'Charges toward danger like smothering a fire'
  },
  scale_self_perception: {
    id: 'scale_self_perception',
    name: 'Spatial Self-Perception',
    lowPole: 'Perceives self as small beneath the world',
    middleBaseline: 'Balanced grounded scale',
    highPole: 'Perceives self as tall and above the rest'
  },
  temporal_horizon: {
    id: 'temporal_horizon',
    name: 'Time & Patience Horizon',
    lowPole: 'Hyper-urgent, short-lived immediacy',
    middleBaseline: 'Human generational patience',
    highPole: 'Immortal stillness and deep patience'
  },
  moral_reflex: {
    id: 'moral_reflex',
    name: 'Moral Self-Awareness',
    lowPole: 'Defers moral judgment to authority',
    middleBaseline: 'Navigates mixed social conventions',
    highPole: 'Consciously chooses between good and evil'
  }
};

/**
 * Generates a Balance Pattern matrix across an odd-numbered cast of species.
 * @param {object} options
 * @param {number} [options.raceCount=3]
 * @param {'aligned'|'cross-mixed'} [options.mode='cross-mixed']
 * @param {string[]} [options.axes]
 * @param {string} [options.worldName='New Balance Pattern Setting']
 */
function generateBalanceMatrix(options = {}) {
  const raceCount = Math.max(3, Number(options.raceCount || 3));
  const mode = options.mode === 'aligned' ? 'aligned' : 'cross-mixed';
  const requestedAxes = Array.isArray(options.axes) && options.axes.length > 0
    ? options.axes
    : ['visual_brightness', 'imagination', 'fear_response'];

  const warnings = [];
  if (raceCount % 2 === 0) {
    warnings.push(
      `Even raceCount (${raceCount}) has no exact middle baseline. Consider using an odd number (e.g., ${raceCount + 1}) so one species can anchor the middle.`
    );
  }

  const resolvedAxes = requestedAxes.map((axisId) => {
    if (BUILTIN_AXES[axisId]) return BUILTIN_AXES[axisId];
    return {
      id: axisId,
      name: axisId.replace(/_/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase()),
      lowPole: `Low extreme on ${axisId}`,
      middleBaseline: `Balanced baseline on ${axisId}`,
      highPole: `High extreme on ${axisId}`
    };
  });

  const middleIndex = Math.floor(raceCount / 2);
  const poles = ['low', 'middle', 'high'];

  const species = [];
  for (let i = 0; i < raceCount; i++) {
    const isMiddle = raceCount % 2 === 1 && i === middleIndex;
    const axisPositions = {};

    resolvedAxes.forEach((axis, axisIdx) => {
      if (mode === 'aligned') {
        if (isMiddle) {
          axisPositions[axis.id] = 'middle';
        } else if (i < middleIndex) {
          axisPositions[axis.id] = 'low';
        } else {
          axisPositions[axis.id] = 'high';
        }
      } else {
        // Cross-mixed: rotate poles across axes while keeping middle anchor distinct on axis 0
        if (axisIdx === 0) {
          axisPositions[axis.id] = isMiddle ? 'middle' : i < middleIndex ? 'low' : 'high';
        } else {
          axisPositions[axis.id] = poles[(i + axisIdx) % 3];
        }
      }
    });

    const roleInBalance = mode === 'aligned'
      ? (isMiddle ? 'baseline-middle' : i < middleIndex ? 'low-extreme' : 'high-extreme')
      : (isMiddle ? 'baseline-middle' : 'cross-mixed');

    species.push({
      id: `species_${i + 1}`,
      name: isMiddle ? `Species ${i + 1} (Baseline Anchor)` : `Species ${i + 1}`,
      roleInBalance,
      environment: {
        biome: '[Define Biome]',
        terrain: '[Define Terrain]',
        elevationOrHorizon: '[Define Horizon]',
        perceptualEffect: '[How does this place alter perception?]',
        ecologicalPressures: ['[Pressure 1]']
      },
      internalTraits: {
        sensoryPerception: resolvedAxes[0]
          ? resolvedAxes[0][`${axisPositions[resolvedAxes[0].id]}Pole`] || resolvedAxes[0].middleBaseline
          : '[Define Sensory Perception]',
        imaginationMode: axisPositions.imagination
          ? BUILTIN_AXES.imagination[axisPositions.imagination === 'middle' ? 'middleBaseline' : `${axisPositions.imagination}Pole`]
          : '[Define Imagination]',
        fearResponse: axisPositions.fear_response
          ? BUILTIN_AXES.fear_response[axisPositions.fear_response === 'middle' ? 'middleBaseline' : `${axisPositions.fear_response}Pole`]
          : '[Define Fear Response]',
        timeAndPatience: '[Define Relationship with Time & Patience]',
        selfPerception: '[Define Innate Self-Perception]',
        moralAwareness: '[Define Moral Framing]',
        axisPositions
      },
      externalManifestations: {
        postureAndMovement: '[Derive posture and gait from internal wiring]',
        physicalTraits: ['[Physical trait grounded in environment/internal]'],
        causalLinks: [
          {
            from: '[Environment or Internal Trait]',
            to: '[External Trait or Cultural Practice]',
            mechanism: '[Cause-and-effect explanation]'
          }
        ]
      },
      culture: {
        socialRole: '[Social Role]',
        ritualsOrArtifacts: ['[Artifact or Ritual]'],
        interSpeciesDynamic: '[Relationship with neighboring species]'
      },
      gunshotBehavior: {
        primaryAction: '[Stays / Flees / Acts — derived from constraints]',
        reasoningFromConstraints: '[Explain domino chain from internal traits]',
        couldHaveFired: false
      }
    });
  }

  return {
    worldName: options.worldName || 'New Balance Pattern Setting',
    balanceMode: mode,
    warnings,
    balanceAxes: resolvedAxes,
    species
  };
}

module.exports = {
  BUILTIN_AXES,
  generateBalanceMatrix
};
