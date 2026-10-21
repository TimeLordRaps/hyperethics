"""FRAME: native Space and assessed access are independent coordinates.

Run with the package installed (an editable installation works):
    python scripts/space_context_countermodels.py

All findings and contexts are synthetic. A supported observation here means
only that the supplied fixture is internally assessed, not empirically true.
"""

import json
from dataclasses import replace
from fractions import Fraction

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.access_measurement import AccessMeasurementLink
from hyperethics.consent import canonical_model
from hyperethics.finite_measure import (
    AlternativeMass,
    FiniteMeasure,
    MeasurementAssessment,
    ReachabilityChange,
)
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.space_snapshot_bridge import (
    ContextBridgeAssessment,
    ContextObservation,
    ContextSnapshotPair,
    SpaceBridgeAssessment,
    SpaceSnapshotPair,
    snapshot_access_bridge_report,
    snapshot_context_bridge_report,
)


def _evidence(state=EvidenceState.SUPPORTED):
    return Evidence(state, ('synthetic:space-context-countermodel',))


def _case(*, changed_space, axis, before, after, before_means=EvidenceState.SUPPORTED,
          after_means=EvidenceState.SUPPORTED, before_refusal=EvidenceState.SUPPORTED,
          after_refusal=EvidenceState.SUPPORTED,
          snapshot_correspondence=EvidenceState.SUPPORTED,
          context_comparison=EvidenceState.UNKNOWN,
          same_declared_conditions=EvidenceState.UNKNOWN):
    source = canonical_model()
    subject = 'high-tom-mind'
    target = (replace(source, space_of=tuple(
        (mind, 'narrowed-space' if mind == subject else space)
        for mind, space in source.space_of)) if changed_space else source)
    history = History(source, subject, 'Synthetic local context pair', episodes=(
        Episode('before', 0, 'inherited-practice', 'open-system'),
        Episode('after', 1, 'inherited-practice', 'open-system'),
    ))
    measure = FiniteMeasure('illustrative option unit', (
        AlternativeMass('study', 'Pursue the specified study option', Fraction(1)),
    ))
    change = ReachabilityChange(history, 'op-authority', 'Synthetic opportunity conditions',
                                0, 1, measure, before, after)
    measurement = MeasurementAssessment(change, alternative_identity=_evidence(),
                                        coverage_complete=_evidence(),
                                        mass_interpretation=_evidence())

    def inventory(key, means, refusal):
        candidate = AccessWitness(history, key, 'study', 'Pursue the specified study option',
                                  means=_evidence(means), constraints_satisfied=_evidence(),
                                  informed=_evidence(), meaningful_refusal=_evidence(refusal))
        return AccessInventory(history, key, 'Specified study options', (candidate,), _evidence())

    link = AccessMeasurementLink(change, inventory('before', before_means, before_refusal),
                                 inventory('after', after_means, after_refusal), axis,
                                 before_correspondence=_evidence(), after_correspondence=_evidence())
    pair = SpaceSnapshotPair(change, target, axis)
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=_evidence(snapshot_correspondence))
    report = snapshot_access_bridge_report(change, measurement, pair, bridge, link)
    contexts = ContextSnapshotPair(
        pair, link,
        ContextObservation(source, link.before, 'before-context',
                           'Institutional rule for study access'),
        ContextObservation(target, link.after, 'after-context',
                           'Institutional rule for study access'),
    )
    context_finding = ContextBridgeAssessment(
        contexts, comparison_supported=_evidence(context_comparison),
        same_declared_conditions=_evidence(same_declared_conditions))
    contextual = snapshot_context_bridge_report(
        change, measurement, bridge, contexts, context_finding)
    access = report['source_access_report']
    left, right = access['before_observation'], access['after_observation']
    return {
        'axis': axis, 'source_space': report['source_space'], 'target_space': report['target_space'],
        'target_sha256': report['target_sha256'],
        'space_changed': report['source_space'] != report['target_space'],
        'before_access': left['definite_listed_set'], 'after_access': right['definite_listed_set'],
        'access_changed': (left['definite_listed_set'] != right['definite_listed_set']
                           if left['definite_listed_set'] is not None
                           and right['definite_listed_set'] is not None else None),
        'raw_declared_access_changed': before != after,
        'before_observation': left['observation_support'],
        'after_observation': right['observation_support'],
        'before_candidate_states': left['candidate_states'],
        'after_candidate_states': right['candidate_states'],
        'derived_reachability': access['derived_reachability'],
        'source_direction': report['source_direction'],
        'transition_supported': report['pair_findings']['transition_supported']['state'],
        'representation_supported': report['pair_findings']['representation_supported']['state'],
        'strict_set_case': report['strict_set_case']['conditional_case_status'],
        'static_space_only_reading': report['space_only_mapping_case']['status'],
        'static_mapping_blocked_by': report['space_only_mapping_case']['blocked_by'],
        'context_indexed_mapping_case': contextual['context_indexed_mapping_case']['status'],
        'witness_state_changes': contextual['witness_state_changes'],
        'context_causal_contribution': contextual['context_causal_contribution'],
        'context_contribution': 'UNKNOWN', 'native_bridge_status': report['native_bridge_status'],
        'ethical_net_value': report['ethical_net_value'],
    }


def run_experiment():
    four = [_case(changed_space=space, axis='practical', before=frozenset({'study'}),
                  after=frozenset() if access else frozenset({'study'}),
                  after_means=EvidenceState.REFUTED if access else EvidenceState.SUPPORTED)
            for space in (False, True) for access in (False, True)]
    unknown = _case(changed_space=False, axis='practical', before=frozenset({'study'}),
                    after=frozenset(), after_means=EvidenceState.UNKNOWN)
    practical = _case(changed_space=False, axis='practical', before=frozenset({'study'}),
                      after=frozenset({'study'}), after_refusal=EvidenceState.REFUTED)
    free = _case(changed_space=False, axis='free_informed', before=frozenset({'study'}),
                 after=frozenset(), after_refusal=EvidenceState.REFUTED)
    contextual = [
        _case(changed_space=False, axis='practical', before=frozenset({'study'}),
              after=frozenset(), after_means=EvidenceState.REFUTED,
              context_comparison=EvidenceState.SUPPORTED,
              same_declared_conditions=state)
        for state in (EvidenceState.SUPPORTED, EvidenceState.REFUTED,
                      EvidenceState.UNKNOWN)
    ]
    return {
        'classification': 'FRAME synthetic countermodels',
        'four_cases': four, 'unknown_source': unknown,
        'axis_cases': [practical, free], 'contextual_cases': contextual,
        'limitations': [
            'Model validity, matching labels and supplied locators do not prove a native transition.',
            'The static reading is only a case-level consistency test, not an adopted representation law.',
            'Different access can occur with one Space value; this does not prove context causation.',
            'Different Space values can share listed access; this does not prove semantic equivalence.',
            'A declared context omitting means may be refuted without refuting richer context indexes.',
            'Context snapshot keys do not establish condition identity or causal contribution.',
            'Belief, pleasure, innocence, culpability and ethical net value are not assessed here.',
        ],
    }


if __name__ == '__main__':
    print(json.dumps(run_experiment(), indent=2), flush=True)
