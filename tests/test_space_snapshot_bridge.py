"""Conditional native-space cases retain exact binding and epistemic limits."""

import json
from dataclasses import replace
from fractions import Fraction

import pytest

from hyperethics import consent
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

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ('synthetic:snapshot-bridge',))


def setup_case(subject='high-tom-mind', before=frozenset({'a'}), after=frozenset()):
    from hyperethics.space_snapshot_bridge import SpaceBridgeAssessment, SpaceSnapshotPair

    source = canonical_model()
    target_space = 'narrowed-space' if subject == 'high-tom-mind' else 'wide-space'
    target = replace(source, space_of=tuple(
        (mind, target_space if mind == subject else space)
        for mind, space in source.space_of))
    history = History(source, subject, 'Synthetic bounded comparison')
    measure = FiniteMeasure('illustrative option unit', (
        AlternativeMass('a', 'First specified option', Fraction(1)),
        AlternativeMass('b', 'Second specified option', Fraction(2)),
    ))
    change = ReachabilityChange(history, 'op-authority', 'Synthetic operation',
                                0, 1, measure, before, after)
    measurement = MeasurementAssessment(change, alternative_identity=ev(),
                                        coverage_complete=ev(), reachability_supported=ev(),
                                        mass_interpretation=ev())
    pair = SpaceSnapshotPair(change, target, 'practical')
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev(),
                                   transition_supported=ev(), representation_supported=ev())
    return change, measurement, pair, bridge


def report(change, measurement, pair, bridge):
    from hyperethics.space_snapshot_bridge import snapshot_bridge_report

    return snapshot_bridge_report(change, measurement, pair, bridge)


def test_valid_snapshots_can_refute_both_conditional_provides_cases():
    change, measurement, pair, bridge = setup_case()
    result = report(change, measurement, pair, bridge)
    assert result['source_space'] == 'wide-space'
    assert result['target_space'] == 'narrowed-space'
    assert result['source_direction'] == 'provides'
    assert result['strict_set_case']['raw_condition'] is False
    assert result['measured_change_case']['raw_condition'] is False
    assert result['strict_set_case']['conditional_case_status'] == 'REFUTED'
    assert result['measured_change_case']['conditional_case_status'] == 'REFUTED'
    assert result['native_bridge_status'] == 'UNKNOWN'
    assert result['ethical_net_value'] == 'UNKNOWN'
    assert result['space_only_mapping_case']['status'] == 'UNKNOWN'
    assert result['space_only_mapping_case']['blocked_by'] == ['source_access']


def test_reduces_has_symmetric_conditional_readings_without_selecting_a_law():
    change, measurement, pair, bridge = setup_case('self-modeling-mind')
    result = report(change, measurement, pair, bridge)
    assert result['source_direction'] == 'reduces'
    assert result['strict_set_case']['raw_condition'] is True
    assert result['measured_change_case']['raw_condition'] is True
    assert result['strict_set_case']['conditional_case_status'] == 'SUPPORTED'
    assert result['measured_change_case']['conditional_case_status'] == 'SUPPORTED'
    assert result['native_bridge_status'] == 'UNKNOWN'


@pytest.mark.parametrize('field', ('snapshot_correspondence', 'transition_supported',
                                   'representation_supported'))
@pytest.mark.parametrize('state,expected', ((S.UNKNOWN, 'UNKNOWN'), (S.REFUTED, 'UNKNOWN'),
                                             (S.CONFLICTED, 'CONFLICTED')))
def test_pair_evidence_never_upgrades_conditional_cases(field, state, expected):
    change, measurement, pair, bridge = setup_case()
    result = report(change, measurement, pair, replace(bridge, **{field: ev(state)}))
    assert result['strict_set_case']['conditional_case_status'] == expected
    assert result['measured_change_case']['conditional_case_status'] == expected
    assert result['strict_set_case']['raw_condition'] is False
    assert result['native_bridge_status'] == 'UNKNOWN'


def test_mass_interpretation_only_gates_the_measured_candidate():
    change, measurement, pair, bridge = setup_case()
    result = report(change, replace(measurement, mass_interpretation=Evidence()), pair, bridge)
    assert result['strict_set_case']['conditional_case_status'] == 'REFUTED'
    assert result['measured_change_case']['conditional_case_status'] == 'UNKNOWN'


@pytest.mark.parametrize('field', ('alternative_identity', 'coverage_complete',
                                   'reachability_supported'))
@pytest.mark.parametrize('state,expected', ((S.UNKNOWN, 'UNKNOWN'), (S.REFUTED, 'UNKNOWN'),
                                             (S.CONFLICTED, 'CONFLICTED')))
def test_measurement_source_gates_both_conditional_cases(field, state, expected):
    change, measurement, pair, bridge = setup_case()
    result = report(change, replace(measurement, **{field: ev(state)}), pair, bridge)
    assert result['strict_set_case']['conditional_case_status'] == expected
    assert result['measured_change_case']['conditional_case_status'] == expected


def test_mass_conflict_does_not_erase_separate_set_case():
    change, measurement, pair, bridge = setup_case()
    result = report(change, replace(measurement, mass_interpretation=ev(S.CONFLICTED)), pair, bridge)
    assert result['strict_set_case']['conditional_case_status'] == 'REFUTED'
    assert result['measured_change_case']['conditional_case_status'] == 'CONFLICTED'
    assert result['source_report']['conflicted_findings'] == ['mass_interpretation']


def test_invalid_target_model_rejects_and_report_retains_reproducible_target():
    from hyperethics.space_snapshot_bridge import SpaceSnapshotPair

    change, measurement, pair, bridge = setup_case()
    invalid = replace(pair.target_model,
                      standing=frozenset({('outside-stewardship', 'closed-system')}))
    assert consent.failed_axioms(invalid)
    with pytest.raises(consent.NotAConsentModel):
        SpaceSnapshotPair(change, invalid, 'practical')
    result = report(change, measurement, pair, bridge)
    assert result['target_model']['space_of']
    assert len(result['target_sha256']) == 64
    json.dumps(result)


@pytest.mark.parametrize('changed', ('target', 'operation', 'subject', 'measurement'))
def test_evidence_rejects_changed_snapshot_or_measurement_binding(changed):
    change, measurement, pair, bridge = setup_case()
    if changed == 'target':
        pair = replace(pair, target_model=change.history.base)
    elif changed == 'operation':
        change = replace(change, operation='op-badness')
    elif changed == 'subject':
        change = replace(change, history=replace(change.history, subject='self-modeling-mind'))
    else:
        measurement = replace(measurement, change=replace(change, context='Other context'))
    with pytest.raises(ValueError, match='different'):
        report(change, measurement, pair, bridge)


def sourced_provides_case(before, after):
    from hyperethics.space_snapshot_bridge import SpaceBridgeAssessment, SpaceSnapshotPair

    source = canonical_model()
    subject = 'high-tom-mind'
    target = replace(source, space_of=tuple(
        (mind, 'narrowed-space' if mind == subject else space)
        for mind, space in source.space_of))
    episodes = (Episode('before', 0, 'inherited-practice', 'open-system'),
                Episode('after', 1, 'inherited-practice', 'open-system'))
    history = History(source, subject, 'Synthetic candidate-law case', episodes=episodes)
    measure = FiniteMeasure('illustrative option unit', (
        AlternativeMass('a', 'First option', Fraction(1)),
        AlternativeMass('b', 'Second option', Fraction(2)),
        AlternativeMass('c', 'Zero-mass option', Fraction(0)),
    ))
    change = ReachabilityChange(history, 'op-authority', 'Synthetic operation',
                                0, 1, measure, before, after)
    measurement = MeasurementAssessment(change, alternative_identity=ev(),
                                        coverage_complete=ev(), mass_interpretation=ev())

    def inventory(key, present):
        candidates = tuple(AccessWitness(history, key, item.key, item.definition,
                                         means=ev(S.SUPPORTED if item.key in present else S.REFUTED),
                                         constraints_satisfied=ev(), informed=ev(),
                                         meaningful_refusal=ev())
                           for item in measure.alternatives)
        return AccessInventory(history, key, 'Three illustrative options', candidates, ev())

    link = AccessMeasurementLink(change, inventory('before', before),
                                 inventory('after', after), 'practical',
                                 before_correspondence=ev(), after_correspondence=ev())
    pair = SpaceSnapshotPair(change, target, 'practical')
    bridge = SpaceBridgeAssessment(pair, snapshot_correspondence=ev(),
                                   transition_supported=ev(), representation_supported=ev())
    return change, measurement, pair, bridge, link


def falsification_report(change, measurement, pair, bridge, link, candidate,
                         asserted=None, translation=None):
    from hyperethics.space_snapshot_bridge import (
        CandidateLawHypothesis,
        snapshot_law_falsification_report,
    )

    hypothesis = CandidateLawHypothesis(pair, candidate,
                                        asserted_as_native=ev() if asserted is None else asserted,
                                        translation_supported=ev() if translation is None else translation)
    return snapshot_law_falsification_report(change, measurement, pair, bridge, link, hypothesis)


def test_tradeoff_falsifies_strict_set_reading_but_not_measured_reading():
    args = sourced_provides_case(frozenset({'a'}), frozenset({'b'}))
    set_case = falsification_report(*args, 'strict_set')
    mass_case = falsification_report(*args, 'measured_change')
    assert set_case['assessed_case']['source_access_report']['derived_reachability'] == 'SUPPORTED'
    assert set_case['case_falsification_status'] == 'SUPPORTED'
    assert set_case['blocked_by'] == []
    assert mass_case['case_falsification_status'] == 'REFUTED'
    assert set_case['assessed_case']['measured_change_case']['before_mass'] == '1'
    assert set_case['assessed_case']['measured_change_case']['after_mass'] == '2'
    assert set_case['native_law_status'] == mass_case['native_law_status'] == 'UNKNOWN'
    json.dumps(set_case)


def test_zero_mass_expansion_falsifies_measured_reading_but_not_set_reading():
    args = sourced_provides_case(frozenset(), frozenset({'c'}))
    set_case = falsification_report(*args, 'strict_set')
    mass_case = falsification_report(*args, 'measured_change')
    assert set_case['case_falsification_status'] == 'REFUTED'
    assert mass_case['case_falsification_status'] == 'SUPPORTED'
    assert mass_case['assessed_case']['measured_change_case']['before_mass'] == '0'
    assert mass_case['assessed_case']['measured_change_case']['after_mass'] == '0'
    assert mass_case['native_law_status'] == 'UNKNOWN'


@pytest.mark.parametrize('gate', ('asserted', 'translation'))
@pytest.mark.parametrize('state,expected', ((S.UNKNOWN, 'UNKNOWN'),
                                             (S.REFUTED, 'UNKNOWN'),
                                             (S.CONFLICTED, 'CONFLICTED')))
def test_unestablished_or_conflicted_native_hypothesis_cannot_be_falsified(gate, state, expected):
    args = sourced_provides_case(frozenset({'a'}), frozenset({'b'}))
    kwargs = {gate: ev(state)}
    result = falsification_report(*args, 'strict_set', **kwargs)
    assert result['assessed_case']['strict_set_case']['conditional_case_status'] == 'REFUTED'
    assert result['case_falsification_status'] == expected
    assert result['native_law_status'] == 'UNKNOWN'


def test_source_disagreement_prevents_falsification_despite_raw_tradeoff():
    change, measurement, pair, bridge, link = sourced_provides_case(
        frozenset({'a'}), frozenset({'b'}))
    after = replace(link.after, candidates=tuple(
        replace(c, means=ev(S.SUPPORTED)) if c.alternative == 'a' else c
        for c in link.after.candidates))
    result = falsification_report(change, measurement, pair, bridge,
                                  replace(link, after=after), 'strict_set')
    assert result['assessed_case']['strict_set_case']['raw_condition'] is False
    assert result['assessed_case']['strict_set_case']['conditional_case_status'] == 'CONFLICTED'
    assert result['case_falsification_status'] == 'CONFLICTED'


def test_hypothesis_rejects_wrong_pair_or_candidate():
    from hyperethics.space_snapshot_bridge import CandidateLawHypothesis

    change, measurement, pair, bridge, link = sourced_provides_case(
        frozenset({'a'}), frozenset({'b'}))
    with pytest.raises(ValueError, match='candidate'):
        CandidateLawHypothesis(pair, 'ethical_net')
    other = replace(pair, target_model=change.history.base)
    hypothesis = CandidateLawHypothesis(other, 'strict_set', ev(), ev())
    from hyperethics.space_snapshot_bridge import snapshot_law_falsification_report

    with pytest.raises(ValueError, match='different snapshot pair'):
        snapshot_law_falsification_report(change, measurement, pair, bridge, link, hypothesis)
