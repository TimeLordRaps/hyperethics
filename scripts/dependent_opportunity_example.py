"""FRAME: synthetic formation histories with different conditional access relations.

Run with hyperethics installed: python scripts/dependent_opportunity_example.py
All findings and weights are stipulations, not measurements of actual people.
"""

import json
from dataclasses import replace
from fractions import Fraction
from itertools import product

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.access_measurement import AccessMeasurementLink, access_measurement_bounds
from hyperethics.consent import canonical_model
from hyperethics.finite_measure import (
    AlternativeMass,
    FiniteMeasure,
    MeasurementAssessment,
    ReachabilityChange,
)
from hyperethics.formation import (
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    History,
    history_report,
    opportunity_report,
)
from hyperethics.formative_case import FormativeCase
from hyperethics.joint_access import AccessScenario, JointAccessRelation, joint_access_report
from hyperethics.joint_conduct import JointConductLink
from hyperethics.responsibility import (
    ConductAgency,
    ResponsibilityProfile,
    responsibility_joint_access_report,
)


def finding(state=EvidenceState.SUPPORTED):
    return Evidence(state, ('synthetic:dependent-opportunity-example',), 'Illustrative stipulation only')


def run_example():
    cases = []
    for name, adverse in (('chaos-shaped', True), ('order-and-comfort', False)):
        effect = finding(EvidenceState.SUPPORTED if adverse else EvidenceState.REFUTED)
        positive = finding(EvidenceState.REFUTED if adverse else EvidenceState.SUPPORTED)
        episodes = tuple(Episode(
            key, position, 'inherited-practice', 'open-system', chaos=effect,
            unnecessary=effect, authority_contribution=effect, corruption=effect,
            chaos_contribution=effect, negative_intent=finding(EvidenceState.REFUTED),
            pleasure_of_order=positive, comfort_of_opportunity=positive,
        ) for position, key in enumerate(('before', 'after')))
        history = History(canonical_model(), 'self-modeling-mind',
                          'Synthetic ' + name, episodes=episodes)
        measure = FiniteMeasure('illustrative opportunity unit', (
            AlternativeMass('study', 'Access to the specified study program', Fraction(1)),))
        change = ReachabilityChange(history, 'op-authority', 'Synthetic observation comparison',
                                    0, 1, measure, frozenset(), frozenset())
        inventories = tuple(AccessInventory(
            history, key, 'Specified study program',
            (AccessWitness(history, key, 'study', measure.alternatives[0].definition,
                           constraints_satisfied=finding(), informed=finding(),
                           meaningful_refusal=finding()),), coverage_complete=finding(),
        ) for key in ('before', 'after'))
        link = AccessMeasurementLink(change, *inventories, 'practical',
                                     before_correspondence=finding(), after_correspondence=finding())
        assessment = MeasurementAssessment(change, alternative_identity=finding(),
                                           coverage_complete=finding(), mass_interpretation=finding())
        observations = (frozenset(), frozenset({'study'}))
        persistent = JointAccessRelation(link, 'Access persists across observations',
                                         tuple(AccessScenario(s, s) for s in observations),
                                         finding(), finding())
        unrestricted = replace(persistent, definition='All before/after pairs admissible',
                               scenarios=tuple(AccessScenario(b, a) for b, a in product(observations, repeat=2)))
        sampled = replace(persistent, coverage_complete=Evidence())
        opportunity = opportunity_report(history, 'after')
        opportunity.pop('history')  # Same history retained once in formation below.
        case = {'name': name, 'formation': history_report(history), 'opportunity': opportunity,
                'marginal_bounds': access_measurement_bounds(change, assessment, link)['assessed_bounds']}
        for key, relation in (('persistent', persistent), ('unrestricted', unrestricted), ('sample_only', sampled)):
            report = joint_access_report(change, assessment, relation)
            case[key] = {field: report[field] for field in (
                'relation', 'unit', 'computation_status', 'assessment_status', 'compatible_rows',
                'listed_outcomes', 'assessed_outcomes', 'listed_bounds', 'assessed_bounds', 'blocked_by')}
        available = replace(persistent, definition='Separate hypothesis: study available after observation',
                            scenarios=tuple(AccessScenario(s, observations[1]) for s in observations))
        conduct = Conduct('specified-harmful-act', 2, harm=finding())
        profile = ResponsibilityProfile(FormativeCase(history, conduct),
                                        ConductAgency(history, conduct, 'Specified harm'))
        case['conduct_variants'] = {}
        for state in EvidenceState:
            act_link = JointConductLink(available, conduct, 'after',
                                       decision_correspondence=finding(state),
                                       conditions_applicable=finding(), coverage_applicable=finding())
            joined = responsibility_joint_access_report(profile, assessment, act_link)
            access = joined['joint_act_access']
            agency = joined['responsibility']['agency']
            case['conduct_variants'][state.value] = {
                **{key: access[key] for key in ('option_at_act', 'harm', 'causal_contribution',
                                               'applicability', 'axis', 'conduct')},
                'awareness': agency['awareness']['state'],
                'behavioral_control': agency['behavioral_control']['state'],
                'culpability': joined['culpability'], 'exculpation': joined['exculpation'],
                'source_report': access['source_report'],
            }
        cases.append(case)
    return {'classification': 'FRAME', 'synthetic': True, 'cases': cases,
            'premises': [
                'One declared study option has arbitrary unit mass; means remain UNKNOWN at both observations.',
                'Other access prerequisites, identity, coverage, calibration and correspondence are stipulated supported.',
                'Persistent and unrestricted relations are alternative hypotheses, not simultaneous claims.',
                'Conduct variants use a separate relation with study present in every after row.',
                'Harm is supplied; awareness and control remain unknown. Only decision correspondence varies.',
                'The two histories illustrate supplied findings; they do not compare actual people.',
            ],
            'limits': [
                'Equal access arithmetic does not imply equivalent formative experience.',
                'Comfort does not supply actual access; lack of negative intent does not refute disruptive effects.',
                'Supplied harm survives access uncertainty; culpability, causation and moral net remain unknown.',
            ]}


if __name__ == '__main__':
    print(json.dumps(run_example(), indent=2))
