"""Context-indexed Space/access claims need exact observations and refutable gates."""

import json
from dataclasses import replace
from fractions import Fraction

import pytest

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
    snapshot_context_bridge_report,
)

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ('synthetic:context-bridge',))


def case(*, after_means=S.REFUTED, after_refusal=S.SUPPORTED,
         target_space=None, axis='practical'):
    source = canonical_model()
    subject = 'high-tom-mind'
    target = (replace(source, space_of=tuple(
        (mind, target_space if mind == subject else space)
        for mind, space in source.space_of)) if target_space else source)
    history = History(source, subject, 'Synthetic context comparison', episodes=(
        Episode('before', 0, 'inherited-practice', 'open-system'),
        Episode('after', 1, 'inherited-practice', 'open-system'),
    ))
    measure = FiniteMeasure('illustrative option unit', (
        AlternativeMass('study', 'Pursue the specified study option', Fraction(1)),
    ))
    after = (frozenset({'study'}) if after_means is S.SUPPORTED
             and (axis == 'practical' or after_refusal is S.SUPPORTED) else frozenset())
    change = ReachabilityChange(history, 'op-authority', 'Synthetic operation',
                                0, 1, measure, frozenset({'study'}), after)
    measurement = MeasurementAssessment(change, alternative_identity=ev(), coverage_complete=ev())

    def inventory(episode, means, refusal):
        witness = AccessWitness(history, episode, 'study', 'Pursue the specified study option',
                                means=ev(means), constraints_satisfied=ev(),
                                informed=ev(), meaningful_refusal=ev(refusal))
        return AccessInventory(history, episode, 'Specified study options', (witness,), ev())

    before_inventory = inventory('before', S.SUPPORTED, S.SUPPORTED)
    after_inventory = inventory('after', after_means, after_refusal)
    link = AccessMeasurementLink(change, before_inventory, after_inventory, axis,
                                 before_correspondence=ev(), after_correspondence=ev())
    pair = SpaceSnapshotPair(change, target, axis)
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev())
    contexts = ContextSnapshotPair(
        pair, link,
        ContextObservation(source, before_inventory, 'before-context',
                           'Institutional rule for study access'),
        ContextObservation(target, after_inventory, 'after-context',
                           'Institutional rule for study access'),
    )
    return change, measurement, bridge, contexts


def report(change, measurement, bridge, contexts, *, comparison=S.SUPPORTED,
           same_conditions=S.REFUTED):
    assessment = ContextBridgeAssessment(contexts, comparison_supported=ev(comparison),
                                         same_declared_conditions=ev(same_conditions))
    return snapshot_context_bridge_report(change, measurement, bridge, contexts, assessment)


def test_changed_context_can_accompany_lost_access_in_unchanged_space():
    change, measurement, bridge, contexts = case()
    result = report(change, measurement, bridge, contexts)
    assert result['assessed_case']['space_only_mapping_case']['status'] == 'REFUTED_IN_CASE'
    assert result['context_indexed_mapping_case']['status'] == 'NOT_REFUTED_IN_CASE'
    assert result['context_indexed_mapping_case']['same_declared_conditions'] == 'REFUTED'
    assert result['witness_state_changes'] == [
        {'alternative': 'study', 'facet': 'means', 'before': 'SUPPORTED', 'after': 'REFUTED'}]
    assert result['assessed_case']['strict_set_case']['conditional_case_status'] == 'UNKNOWN'
    assert result['context_causal_contribution'] == result['ethical_net_value'] == 'UNKNOWN'
    json.dumps(result)


def test_same_space_and_declared_context_with_different_access_refutes_candidate():
    change, measurement, bridge, contexts = case()
    result = report(change, measurement, bridge, contexts, same_conditions=S.SUPPORTED)
    assert result['context_indexed_mapping_case']['status'] == 'REFUTED_IN_CASE'
    assert result['context_indexed_mapping_case']['before_access'] == ['study']
    assert result['context_indexed_mapping_case']['after_access'] == []
    assert result['native_bridge_status'] == 'UNKNOWN'


def test_refusal_is_a_separate_free_informed_facet():
    change, measurement, bridge, contexts = case(
        after_means=S.SUPPORTED, after_refusal=S.REFUTED, axis='free_informed')
    result = report(change, measurement, bridge, contexts)
    assert result['witness_state_changes'] == [
        {'alternative': 'study', 'facet': 'meaningful_refusal',
         'before': 'SUPPORTED', 'after': 'REFUTED'}]
    assert result['context_indexed_mapping_case']['status'] == 'NOT_REFUTED_IN_CASE'
    assert result['assessed_case']['axis'] == 'free_informed'
    assert result['ethical_net_value'] == 'UNKNOWN'


def test_changed_space_is_not_a_counterexample_to_contextual_mapping():
    change, measurement, bridge, contexts = case(target_space='narrowed-space')
    result = report(change, measurement, bridge, contexts, same_conditions=S.SUPPORTED)
    assert result['context_indexed_mapping_case']['status'] == 'NOT_REFUTED_IN_CASE'
    assert result['context_indexed_mapping_case']['space_changed'] is True
    assert result['context_causal_contribution'] == 'UNKNOWN'


@pytest.mark.parametrize('field,state,expected', (
    ('comparison', S.UNKNOWN, 'UNKNOWN'),
    ('comparison', S.REFUTED, 'UNKNOWN'),
    ('comparison', S.CONFLICTED, 'CONFLICTED'),
    ('same_conditions', S.UNKNOWN, 'UNKNOWN'),
    ('same_conditions', S.CONFLICTED, 'CONFLICTED'),
))
def test_unestablished_context_assessment_cannot_upgrade_mapping(field, state, expected):
    change, measurement, bridge, contexts = case()
    kwargs = {field: state}
    result = report(change, measurement, bridge, contexts, **kwargs)
    assert result['context_indexed_mapping_case']['status'] == expected
    assert result['context_indexed_mapping_case']['blocked_by']


def test_different_context_labels_do_not_establish_changed_conditions():
    change, measurement, bridge, contexts = case()
    result = report(change, measurement, bridge, contexts, same_conditions=S.UNKNOWN)
    assert result['before_context']['key'] != result['after_context']['key']
    assert result['context_indexed_mapping_case']['status'] == 'UNKNOWN'


def test_unknown_access_and_conflict_remain_unknown_and_conflicted():
    change, measurement, bridge, contexts = case(after_means=S.UNKNOWN)
    unknown = report(change, measurement, bridge, contexts)
    assert unknown['context_indexed_mapping_case']['status'] == 'UNKNOWN'
    assert 'after_observation' in unknown['context_indexed_mapping_case']['blocked_by']
    change, measurement, bridge, contexts = case(after_means=S.CONFLICTED)
    conflicted = report(change, measurement, bridge, contexts)
    assert conflicted['context_indexed_mapping_case']['status'] == 'CONFLICTED'


def test_context_pair_rejects_wrong_model_inventory_axis_and_duplicate_keys():
    change, measurement, bridge, contexts = case()
    with pytest.raises(ValueError, match='target model'):
        ContextSnapshotPair(contexts.pair, contexts.access_link, contexts.before,
                            replace(contexts.after, model=replace(
                                contexts.after.model, space_of=tuple(
                                    (mind, 'narrowed-space' if mind == change.history.subject else space)
                                    for mind, space in contexts.after.model.space_of))))
    with pytest.raises(ValueError, match='after inventory'):
        ContextSnapshotPair(contexts.pair, contexts.access_link, contexts.before,
                            replace(contexts.after, inventory=contexts.before.inventory))
    with pytest.raises(ValueError, match='distinct'):
        ContextSnapshotPair(contexts.pair, contexts.access_link, contexts.before,
                            replace(contexts.after, key=contexts.before.key))
    with pytest.raises(ValueError, match='axis'):
        ContextSnapshotPair(contexts.pair, replace(contexts.access_link, axis='free_informed'),
                            contexts.before, contexts.after)


def test_context_evidence_cannot_be_reused_for_changed_pair_or_change():
    change, measurement, bridge, contexts = case()
    assessment = ContextBridgeAssessment(contexts, comparison_supported=ev(),
                                         same_declared_conditions=ev())
    with pytest.raises(ValueError, match='different context pair'):
        snapshot_context_bridge_report(change, measurement, bridge, contexts,
                                       replace(assessment, contexts=replace(
                                           contexts, after=replace(contexts.after,
                                                                   definition='Changed conditions'))))
    with pytest.raises(ValueError, match='different change'):
        snapshot_context_bridge_report(replace(change, context='Different operation scope'),
                                       measurement, bridge, contexts, assessment)
