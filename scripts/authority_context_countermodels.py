"""FRAME: synthetic authority-chaos-context-access countermodels.

Run with the package installed (an editable installation works):
    python scripts/authority_context_countermodels.py

The supplied findings are illustrative, not observations of any person.
"""

import json
from fractions import Fraction

from hyperethics.access import (
    AccessInventory,
    AccessWitness,
    ConductAccessLink,
    OpportunityFormationLink,
    conduct_access_report,
    opportunity_conduct_report,
)
from hyperethics.access_measurement import AccessMeasurementLink
from hyperethics.authority_context import AuthorityContextLink, authority_context_access_report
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
    FormationLink,
    History,
    conduct_report,
)
from hyperethics.space_snapshot_bridge import (
    ContextBridgeAssessment,
    ContextObservation,
    ContextSnapshotPair,
    SpaceBridgeAssessment,
    SpaceSnapshotPair,
)


def _evidence(state=EvidenceState.SUPPORTED):
    return Evidence(state, ('synthetic:authority-context-countermodel',))


def _case(*, axis='practical', after_means=EvidenceState.REFUTED,
          after_refusal=EvidenceState.SUPPORTED, causal=EvidenceState.UNKNOWN,
          retained_option=False):
    model = canonical_model()
    history = History(model, 'high-tom-mind', 'Synthetic bounded formative interval', episodes=(
        Episode('before', 0, 'inherited-practice', 'open-system'),
        Episode('chaos', 1, 'inherited-practice', 'open-system',
                chaos=_evidence(), unnecessary=_evidence(),
                authority_contribution=_evidence(),
                negative_intent=_evidence(EvidenceState.REFUTED)),
        Episode('after', 2, 'inherited-practice', 'open-system'),
    ))
    alternatives = [AlternativeMass('study', 'Pursue the specified study option', Fraction(1))]
    if retained_option:
        alternatives.append(AlternativeMass('decline', 'Decline the later act', Fraction(1)))
    measure = FiniteMeasure('illustrative option unit', tuple(alternatives))
    after = ({'study'} if after_means is EvidenceState.SUPPORTED
             and (axis == 'practical' or after_refusal is EvidenceState.SUPPORTED) else set())
    if retained_option:
        after.add('decline')
    change = ReachabilityChange(history, 'op-authority', 'Synthetic authority operation',
                                0, 2, measure, frozenset(a.key for a in alternatives),
                                frozenset(after))
    measurement = MeasurementAssessment(
        change, alternative_identity=_evidence(), coverage_complete=_evidence())

    def inventory(episode_key, means, refusal):
        witness = AccessWitness(history, episode_key, 'study',
                                'Pursue the specified study option',
                                means=_evidence(means), constraints_satisfied=_evidence(),
                                informed=_evidence(), meaningful_refusal=_evidence(refusal))
        candidates = [witness]
        if retained_option:
            candidates.append(AccessWitness(
                history, episode_key, 'decline', 'Decline the later act',
                means=_evidence(), constraints_satisfied=_evidence(),
                informed=_evidence(), meaningful_refusal=_evidence()))
        return AccessInventory(history, episode_key, 'Specified options in this example',
                               tuple(candidates), _evidence())

    left = inventory('before', EvidenceState.SUPPORTED, EvidenceState.SUPPORTED)
    right = inventory('after', after_means, after_refusal)
    access_link = AccessMeasurementLink(change, left, right, axis,
                                        before_correspondence=_evidence(),
                                        after_correspondence=_evidence())
    pair = SpaceSnapshotPair(change, model, axis)
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=_evidence())
    contexts = ContextSnapshotPair(
        pair, access_link,
        ContextObservation(model, left, 'before-context',
                           'Authority-governed conditions for the study option'),
        ContextObservation(model, right, 'after-context',
                           'Authority-governed conditions for the study option'),
    )
    context_assessment = ContextBridgeAssessment(
        contexts, comparison_supported=_evidence(),
        same_declared_conditions=_evidence(EvidenceState.REFUTED))
    link = AuthorityContextLink(
        contexts, context_assessment, 'chaos',
        operation_correspondence=_evidence(),
        chaos_to_context=_evidence(causal), context_to_access=_evidence(causal))
    result = authority_context_access_report(change, measurement, bridge, link)
    summary = {
        'axis': axis,
        'negative_intent': result['episode_findings']['negative_intent']['state'],
        'context_changed': result['context_changed'],
        'listed_access_contracted': result['listed_access_contracted'],
        'chaos_to_context': result['causal_findings']['chaos_to_context']['state'],
        'context_to_access': result['causal_findings']['context_to_access']['state'],
        'path': result['authority_chaos_context_access_contraction'],
        'native_bridge_status': result['native_bridge_status'],
        'ethical_net_value': result['ethical_net_value'],
    }
    if retained_option:
        conduct = Conduct('later-act', 3, wrongdoing=_evidence(), harm=_evidence())
        formation = opportunity_conduct_report(
            right, conduct, OpportunityFormationLink(right, conduct, _evidence()))
        chaos_formation = conduct_report(
            history, conduct, (FormationLink(history, conduct, 'chaos', _evidence()),))

        def at_act(correspondence):
            return conduct_access_report(
                right, conduct,
                ConductAccessLink(right, conduct,
                                  decision_correspondence=_evidence(correspondence),
                                  conditions_applicable=_evidence(),
                                  coverage_applicable=_evidence()))

        summary.update({
            'authority_context_access_contraction': result[
                'authority_chaos_context_access_contraction'],
            'after_access': result['context_report']['assessed_case'][
                'space_only_mapping_case']['after_access'],
            'all_practical_options_unavailable': formation['inventory'][
                'all_practical_options_unavailable'],
            'opportunity_absence_shaped_wrongdoing': formation[
                'opportunity_absence_shaped_wrongdoing'],
            'chaos_shaped_wrongdoing': chaos_formation['chaos_shaped_wrongdoing'],
            'practical_option_at_act_unmapped': at_act(EvidenceState.UNKNOWN)[
                'practical_option_at_act'],
            'practical_option_at_act_irrelevant': at_act(EvidenceState.REFUTED)[
                'practical_option_at_act'],
            'practical_option_at_act_mapped': at_act(EvidenceState.SUPPORTED)[
                'practical_option_at_act'],
            'harm': formation['harm'],
            'culpability': formation['culpability'],
        })
    return summary


def run_experiment():
    return {
        'classification': 'FRAME synthetic countermodels',
        'unknown_cause': _case(),
        'supplied_cause': _case(causal=EvidenceState.SUPPORTED),
        'retained_option_case': _case(causal=EvidenceState.SUPPORTED,
                                      retained_option=True),
        'refusal_axis': [
            _case(axis=axis, after_means=EvidenceState.SUPPORTED,
                  after_refusal=EvidenceState.REFUTED, causal=EvidenceState.SUPPORTED)
            for axis in ('practical', 'free_informed')
        ],
        'limitations': [
            'All findings are synthetic and their locators do not authenticate actual events.',
            'The supported path is conditional on operation and both causal correspondences.',
            'A temporal sequence, context difference and access contraction do not supply causation.',
            'Negative intent does not gate the effect; harm is stipulated only in the later-act case.',
            'Neither the contracted domain nor the chaos-to-conduct path assigns culpability or ethical net.',
        ],
    }


if __name__ == '__main__':
    print(json.dumps(run_experiment(), indent=2), flush=True)
