"""Authority, chaos, context and access need separate causal evidence."""

import json
from dataclasses import replace
from fractions import Fraction

import pytest

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.access_measurement import AccessMeasurementLink
from hyperethics.authority_context import AuthorityContextLink, authority_context_access_report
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
)

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ('synthetic:authority-context-access',))


def case(*, after_means=S.REFUTED, after_refusal=S.SUPPORTED, axis='practical',
         negative_intent=S.REFUTED, chaos=S.SUPPORTED, unnecessary=S.SUPPORTED,
         authority_contribution=S.SUPPORTED,
         same_declared=S.REFUTED, chaos_to_context=S.UNKNOWN,
         context_to_access=S.UNKNOWN, operation_correspondence=S.SUPPORTED,
         context_comparison=S.SUPPORTED, snapshot_correspondence=S.SUPPORTED):
    model = canonical_model()
    history = History(model, 'high-tom-mind', 'Synthetic authority context history', episodes=(
        Episode('before', 0, 'inherited-practice', 'open-system'),
        Episode('chaos', 1, 'inherited-practice', 'open-system',
                chaos=ev(chaos), unnecessary=ev(unnecessary),
                authority_contribution=ev(authority_contribution),
                negative_intent=ev(negative_intent)),
        Episode('after', 2, 'inherited-practice', 'open-system'),
    ))
    measure = FiniteMeasure('illustrative option unit', (
        AlternativeMass('study', 'Pursue the specified study option', Fraction(1)),
    ))
    after = (frozenset({'study'}) if after_means is S.SUPPORTED
             and (axis == 'practical' or after_refusal is S.SUPPORTED) else frozenset())
    change = ReachabilityChange(history, 'op-authority', 'Synthetic authority operation',
                                0, 2, measure, frozenset({'study'}), after)
    measurement = MeasurementAssessment(change, alternative_identity=ev(), coverage_complete=ev())

    def inventory(episode, means, refusal):
        witness = AccessWitness(history, episode, 'study', 'Pursue the specified study option',
                                means=ev(means), constraints_satisfied=ev(), informed=ev(),
                                meaningful_refusal=ev(refusal))
        return AccessInventory(history, episode, 'Specified study options', (witness,), ev())

    left = inventory('before', S.SUPPORTED, S.SUPPORTED)
    right = inventory('after', after_means, after_refusal)
    access_link = AccessMeasurementLink(change, left, right, axis,
                                        before_correspondence=ev(), after_correspondence=ev())
    pair = SpaceSnapshotPair(change, model, axis)
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev(snapshot_correspondence))
    contexts = ContextSnapshotPair(
        pair, access_link,
        ContextObservation(model, left, 'before-context', 'Institutional study rule'),
        ContextObservation(model, right, 'after-context', 'Institutional study rule'),
    )
    context_assessment = ContextBridgeAssessment(
        contexts, comparison_supported=ev(context_comparison),
        same_declared_conditions=ev(same_declared))
    link = AuthorityContextLink(
        contexts, context_assessment, 'chaos',
        operation_correspondence=ev(operation_correspondence),
        chaos_to_context=ev(chaos_to_context), context_to_access=ev(context_to_access))
    return change, measurement, bridge, link


def report(*, change=None, measurement=None, bridge=None, link=None, **kwargs):
    if change is None:
        change, measurement, bridge, link = case(**kwargs)
    return authority_context_access_report(change, measurement, bridge, link)


@pytest.mark.parametrize('intent', (S.SUPPORTED, S.REFUTED, S.UNKNOWN, S.CONFLICTED))
def test_negative_intent_is_not_a_prerequisite_for_conditional_path(intent):
    result = report(negative_intent=intent, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['episode_findings']['negative_intent']['state'] == intent.value
    assert result['authority_chaos_context_access_contraction'] == 'SUPPORTED'
    assert result['listed_access_contracted'] == 'SUPPORTED'
    assert result['context_changed'] == 'SUPPORTED'
    assert result['native_bridge_status'] == result['culpability'] == 'UNKNOWN'
    assert result['ethical_net_value'] == 'UNKNOWN'
    json.dumps(result)


@pytest.mark.parametrize('missing', (
    'operation_correspondence', 'chaos_to_context', 'context_to_access'))
def test_chaos_and_access_change_do_not_supply_missing_causation(missing):
    kwargs = {'operation_correspondence': S.SUPPORTED,
              'chaos_to_context': S.SUPPORTED, 'context_to_access': S.SUPPORTED}
    kwargs[missing] = S.UNKNOWN
    result = report(**kwargs)
    assert result['listed_access_contracted'] == 'SUPPORTED'
    assert result['context_changed'] == 'SUPPORTED'
    assert result['authority_chaos_context_access_contraction'] == 'UNKNOWN'
    assert result['causal_findings'][missing]['state'] == 'UNKNOWN'


def test_context_identity_unknown_blocks_path_even_with_both_causal_findings():
    result = report(same_declared=S.UNKNOWN, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['context_changed'] == 'UNKNOWN'
    assert result['authority_chaos_context_access_contraction'] == 'UNKNOWN'


@pytest.mark.parametrize('field,state,expected', (
    ('context_comparison', S.UNKNOWN, 'UNKNOWN'),
    ('context_comparison', S.CONFLICTED, 'CONFLICTED'),
    ('snapshot_correspondence', S.UNKNOWN, 'UNKNOWN'),
    ('snapshot_correspondence', S.CONFLICTED, 'CONFLICTED'),
))
def test_context_change_needs_comparability_and_snapshot_correspondence(
    field, state, expected,
):
    result = report(**{field: state}, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['context_changed'] == expected
    assert result['authority_chaos_context_access_contraction'] == expected


@pytest.mark.parametrize('finding,state,expected', (
    ('chaos', S.UNKNOWN, 'UNKNOWN'),
    ('unnecessary', S.REFUTED, 'REFUTED'),
    ('authority_contribution', S.CONFLICTED, 'CONFLICTED'),
))
def test_chaos_necessity_and_authority_contribution_are_independent_gates(
    finding, state, expected,
):
    result = report(**{finding: state}, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['authority_chaos_context_access_contraction'] == expected
    assert result['episode_findings'][finding]['state'] == state.value


def test_same_declared_context_refutes_this_changed_context_path():
    result = report(same_declared=S.SUPPORTED, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['listed_access_contracted'] == 'SUPPORTED'
    assert result['context_changed'] == 'REFUTED'
    assert result['authority_chaos_context_access_contraction'] == 'REFUTED'


def test_refusal_can_contract_free_informed_access_with_practical_access_stable():
    kwargs = dict(after_means=S.SUPPORTED, after_refusal=S.REFUTED,
                  chaos_to_context=S.SUPPORTED, context_to_access=S.SUPPORTED)
    free = report(axis='free_informed', **kwargs)
    practical = report(axis='practical', **kwargs)
    assert free['listed_access_contracted'] == 'SUPPORTED'
    assert free['authority_chaos_context_access_contraction'] == 'SUPPORTED'
    assert free['context_report']['witness_state_changes'] == [
        {'alternative': 'study', 'facet': 'meaningful_refusal',
         'before': 'SUPPORTED', 'after': 'REFUTED'}]
    assert practical['listed_access_contracted'] == 'REFUTED'
    assert practical['authority_chaos_context_access_contraction'] == 'REFUTED'


@pytest.mark.parametrize('after_means,expected', (
    (S.UNKNOWN, 'UNKNOWN'), (S.CONFLICTED, 'CONFLICTED'), (S.SUPPORTED, 'REFUTED'),
))
def test_access_source_controls_contraction_without_inventing_absence(after_means, expected):
    result = report(after_means=after_means, chaos_to_context=S.SUPPORTED,
                    context_to_access=S.SUPPORTED)
    assert result['listed_access_contracted'] == expected
    assert result['authority_chaos_context_access_contraction'] == expected


def test_conflicting_causal_finding_stays_visible():
    result = report(chaos_to_context=S.CONFLICTED, context_to_access=S.SUPPORTED)
    assert result['causal_findings']['chaos_to_context']['state'] == 'CONFLICTED'
    assert result['authority_chaos_context_access_contraction'] == 'CONFLICTED'


def test_link_rejects_nonintervening_episode_or_context_assessment_and_changed_scope():
    change, measurement, bridge, link = case()
    with pytest.raises(ValueError, match='strictly between'):
        replace(link, episode_key='before')
    with pytest.raises(ValueError, match='strictly between'):
        replace(link, episode_key='after')
    other_contexts = replace(link.contexts, after=replace(
        link.contexts.after, definition='Different declared context'))
    with pytest.raises(ValueError, match='different context pair'):
        replace(link, context_assessment=replace(link.context_assessment, contexts=other_contexts))
    with pytest.raises(ValueError, match='different change'):
        report(change=replace(change, context='Changed operation scope'),
               measurement=measurement, bridge=bridge, link=link)
