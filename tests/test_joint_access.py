"""Joint outcomes must not be replaced by a rectangle of marginal endpoints."""

from dataclasses import replace
from fractions import Fraction
from itertools import product

import pytest
from test_access_measurement import S, ev, fixture

from hyperethics.finite_measure import AlternativeMass


def setup_relation(rows, coverage=S.SUPPORTED):
    from hyperethics.joint_access import AccessScenario, JointAccessRelation
    a, link = fixture()
    link = replace(link, before=replace(link.before, candidates=(replace(link.before.candidates[0], means=ev(S.UNKNOWN)),)),
                   after=replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(S.UNKNOWN)),)))
    scenarios = tuple(AccessScenario(frozenset({'study'}) if b else frozenset(),
                                    frozenset({'study'}) if c else frozenset()) for b, c in rows)
    return a, JointAccessRelation(link, 'Admissible access pairs', scenarios, ev(), ev(coverage))


def report(a, relation, **kwargs):
    from hyperethics.joint_access import joint_access_report
    return joint_access_report(a.change, a, relation, **kwargs)


def test_all_singleton_relations_against_direct_outcome_oracle():
    pairs = tuple(product((False, True), repeat=2))
    for mask in range(16):
        rows = tuple(pair for i, pair in enumerate(pairs) if mask & (1 << i))
        a, relation = setup_relation(rows)
        result = report(a, relation)
        expected = sorted({('3/2' if not b and c else '0', '3/2' if b and not c else '0') for b, c in rows})
        assert sorted(tuple(p) for p in result['listed_outcomes']) == expected
        if rows:
            assert result['assessment_status'] == 'SUPPORTED'
            assert result['assessed_outcomes'] == result['listed_outcomes']
        else:
            assert result['computation_status'] == 'EMPTY_COMPATIBLE_RELATION'
            assert result['assessment_status'] == 'CONFLICTED'
            assert result['assessed_outcomes'] is None


@pytest.mark.parametrize('state', (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_sampled_or_disputed_relation_cannot_establish_exhaustive_outcomes(state):
    a, relation = setup_relation(((False, True),), state)
    assert report(a, relation)['assessed_outcomes'] is None


def test_joint_gain_and_loss_upper_endpoints_are_not_a_possible_pair():
    a, relation = setup_relation(tuple(product((False, True), repeat=2)))
    result = report(a, relation)
    assert ['3/2', '3/2'] not in result['assessed_outcomes']
    assert result['assessed_bounds'] == {'gain': ['0', '3/2'], 'loss': ['0', '3/2']}


def test_relation_can_express_persistence_without_claiming_exact_access():
    a, relation = setup_relation(((False, False), (True, True)))
    result = report(a, relation)
    assert result['assessed_outcomes'] == [['0', '0']]
    assert result['source_report']['source_report']['derived_reachability'] == 'UNKNOWN'


def test_budget_does_not_publish_partial_outcomes():
    a, relation = setup_relation(((False, False), (True, True)))
    result = report(a, relation, max_rows=1)
    assert result['computation_status'] == 'NOT_EVALUATED_LIMIT'
    assert result['listed_outcomes'] is None
    assert result['assessed_outcomes'] is None


def test_changed_measurement_and_duplicate_rows_reject():
    a, relation = setup_relation(((False, True),))
    with pytest.raises(ValueError, match='different change'):
        report(replace(a, change=replace(a.change, context='other')), relation)
    with pytest.raises(ValueError, match='duplicate'):
        replace(relation, scenarios=relation.scenarios * 2)


def test_known_access_filters_incompatible_rows():
    a, relation = setup_relation(tuple(product((False, True), repeat=2)))
    link = relation.link
    link = replace(link, after=replace(link.after, candidates=(replace(link.after.candidates[0], means=ev()),)))
    result = report(a, replace(relation, link=link))
    assert result['compatible_rows'] == [1, 3]
    assert ['0', '3/2'] not in result['listed_outcomes']


@pytest.mark.parametrize('field', ('correspondence', 'coverage_complete'))
def test_relation_conflict_remains_conflicted(field):
    a, relation = setup_relation(((False, True),))
    result = report(a, replace(relation, **{field: ev(S.CONFLICTED)}))
    assert result['assessment_status'] == 'CONFLICTED'
    assert result['assessed_outcomes'] is None


def test_source_calibration_cannot_be_supplied_by_relation():
    a, relation = setup_relation(((False, True),))
    assert report(replace(a, mass_interpretation=ev(S.UNKNOWN)), relation)['assessed_bounds'] is None


def test_empty_sample_is_unknown_not_impossible():
    a, relation = setup_relation((), S.UNKNOWN)
    result = report(a, relation)
    assert result['assessment_status'] == 'UNKNOWN'
    assert result['listed_bounds'] is None


@pytest.mark.parametrize('limits', ({'max_rows': 0}, {'max_alternatives': 0}, {'max_cells': 1}))
def test_limits_precede_source_and_relation_serialization(monkeypatch, limits):
    import hyperethics.joint_access as module
    a, relation = setup_relation(((False, True),))
    def forbidden(*args, **kwargs):
        pytest.fail('over-limit request constructed an expensive report')
    monkeypatch.setattr(module, 'access_measurement_bounds', forbidden)
    monkeypatch.setattr(module, '_json_value', forbidden)
    result = report(a, relation, **limits)
    assert result['computation_status'] == 'NOT_EVALUATED_LIMIT'
    assert result['source_report'] is None
    assert result['relation']['scenarios'] is None
    assert result['binding_checked'] is True
    assert result['assessment_status'] == 'UNKNOWN'


def test_over_limit_still_rejects_wrong_binding():
    a, relation = setup_relation(((False, True),))
    with pytest.raises(ValueError, match='different change'):
        report(replace(a, change=replace(a.change, context='different')), relation, max_rows=0)


@pytest.mark.parametrize('value', (-1, True, 0.5))
def test_noninteger_or_negative_limits_reject(value):
    a, relation = setup_relation(((False, True),))
    with pytest.raises(ValueError):
        report(a, relation, max_cells=value)


def test_exclusive_two_alternative_dependency_with_every_partial_source_profile():
    from hyperethics.joint_access import AccessScenario, JointAccessRelation
    choices = {S.SUPPORTED: {True}, S.REFUTED: {False}, S.UNKNOWN: {False, True}}
    # Exactly one alternative is accessible at each observation.
    rows = tuple(product((frozenset({'study'}), frozenset({'travel'})), repeat=2))
    for states in product(choices, repeat=4):
        a, link = fixture()
        measure = replace(a.change.measure, alternatives=a.change.measure.alternatives + (
            AlternativeMass('travel', 'Travel', Fraction(2, 3)),))
        keys = ('study', 'travel')
        change = replace(a.change, measure=measure,
                         before=frozenset(k for k, s in zip(keys, states[:2]) if s is S.SUPPORTED),
                         after=frozenset(k for k, s in zip(keys, states[2:]) if s is S.SUPPORTED))
        sources = {}
        for side, pair in (('before', states[:2]), ('after', states[2:])):
            original = getattr(link, side)
            sources[side] = replace(original, candidates=tuple(
                replace(original.candidates[0], alternative=k, definition=d, means=ev(s))
                for k, d, s in zip(keys, ('Pursue study', 'Travel'), pair)))
        link = replace(link, change=change, **sources)
        relation = JointAccessRelation(link, 'Exactly one accessible per observation',
                                       tuple(AccessScenario(b, c) for b, c in rows), ev(), ev())
        result = report(replace(a, change=change), relation)
        expected = []
        for i, (before, after) in enumerate(rows):
            bits = tuple(k in subset for subset in (before, after) for k in keys)
            if all(bit in choices[state] for bit, state in zip(bits, states)):
                expected.append(i)
        assert result['compatible_rows'] == expected
        values = sorted({(measure.mass(rows[i][1] - rows[i][0]),
                          measure.mass(rows[i][0] - rows[i][1])) for i in expected})
        assert result['listed_outcomes'] == [[str(gain), str(loss)] for gain, loss in values]
        assert result['assessment_status'] == ('SUPPORTED' if expected else 'CONFLICTED')
        if expected:
            assert result['assessed_option_existence'] == {'before': 'SUPPORTED', 'after': 'SUPPORTED'}
        else:
            assert result['listed_option_existence'] is None


def test_exact_limit_boundary_evaluates():
    a, relation = setup_relation(((False, True),))
    assert report(a, relation, max_rows=1, max_alternatives=1, max_cells=2)['computation_status'] == 'EVALUATED'


def test_derived_support_against_supplied_refutation_remains_conflicted():
    from hyperethics.joint_access import AccessScenario, JointAccessRelation
    a, link = fixture()
    a = replace(a, reachability_supported=ev(S.REFUTED))
    relation = JointAccessRelation(link, 'Exact observed transition',
                                   (AccessScenario(frozenset(), frozenset({'study'})),), ev(), ev())
    result = report(a, relation)
    source = result['source_report']['source_report']['source_measurement']
    assert source['findings']['reachability_supported']['state'] == 'CONFLICTED'
    assert result['assessment_status'] == 'CONFLICTED'
    assert result['assessed_outcomes'] is None


def test_supplied_and_source_state_matrix_preserves_disagreement():
    from hyperethics.joint_access import AccessScenario, JointAccessRelation
    for supplied, observed in product(S, repeat=2):
        a, link = fixture()
        a = replace(a, reachability_supported=ev(supplied))
        link = replace(link, after=replace(link.after, candidates=(replace(
            link.after.candidates[0], means=ev(observed)),)))
        relation = JointAccessRelation(link, 'Candidate gain',
                                       (AccessScenario(frozenset(), frozenset({'study'})),), ev(), ev())
        result = report(a, relation)
        contradictory = (observed in (S.REFUTED, S.CONFLICTED) or supplied is S.CONFLICTED
                         or (observed is S.SUPPORTED and supplied is S.REFUTED))
        expected = 'CONFLICTED' if contradictory else 'UNKNOWN' if supplied is S.REFUTED else 'SUPPORTED'
        assert result['assessment_status'] == expected


def test_all_relation_evidence_pairs_preserve_conflict_and_unknown():
    for correspondence, coverage in product(S, repeat=2):
        a, relation = setup_relation(((False, True),))
        relation = replace(relation, correspondence=ev(correspondence), coverage_complete=ev(coverage))
        result = report(a, relation)
        expected = ('CONFLICTED' if S.CONFLICTED in (correspondence, coverage) else
                    'SUPPORTED' if correspondence is coverage is S.SUPPORTED else 'UNKNOWN')
        assert result['assessment_status'] == expected


def test_existential_option_finding_quantifies_over_compatible_rows():
    cases = [(((False, False),), 'REFUTED', 'REFUTED'),
             (((False, True), (True, True)), 'UNKNOWN', 'SUPPORTED'),
             (((True, False), (True, True)), 'SUPPORTED', 'UNKNOWN')]
    for rows, before, after in cases:
        a, relation = setup_relation(rows)
        result = report(a, relation)
        assert result['assessed_option_existence'] == {'before': before, 'after': after}
        sample = report(a, replace(relation, coverage_complete=ev(S.UNKNOWN)))
        assert sample['listed_option_existence'] == result['listed_option_existence']
        assert sample['assessed_option_existence'] is None


@pytest.mark.parametrize('state', tuple(S))
def test_option_existence_does_not_require_cardinal_calibration(state):
    a, relation = setup_relation(((False, True),))
    result = report(replace(a, mass_interpretation=ev(state)), relation)
    assert result['assessed_option_existence'] == {'before': 'REFUTED', 'after': 'SUPPORTED'}
    assert result['option_assessment_status'] == 'SUPPORTED'
    if state is not S.SUPPORTED:
        assert result['assessed_outcomes'] is None


@pytest.mark.parametrize('state', (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
@pytest.mark.parametrize('gate', ('identity', 'measurement_coverage', 'before_coverage',
                                 'after_coverage', 'before_correspondence', 'after_correspondence',
                                 'relation_correspondence', 'relation_coverage'))
def test_every_nonnumeric_gate_blocks_assessed_option_existence(gate, state):
    a, relation = setup_relation(((False, True),))
    if gate in ('identity', 'measurement_coverage'):
        field = 'alternative_identity' if gate == 'identity' else 'coverage_complete'
        a = replace(a, **{field: ev(state)})
    elif gate in ('before_coverage', 'after_coverage'):
        side = gate.split('_')[0]
        link = relation.link
        relation = replace(relation, link=replace(link, **{
            side: replace(getattr(link, side), coverage_complete=ev(state))}))
    elif gate in ('before_correspondence', 'after_correspondence'):
        relation = replace(relation, link=replace(relation.link, **{gate: ev(state)}))
    else:
        field = 'correspondence' if gate == 'relation_correspondence' else 'coverage_complete'
        relation = replace(relation, **{field: ev(state)})
    result = report(a, relation)
    assert result['listed_option_existence'] == {'before': 'REFUTED', 'after': 'SUPPORTED'}
    assert result['assessed_option_existence'] is None
    assert result['option_blocked_by']


def test_empty_conflicted_and_limited_inputs_never_manufacture_option_existence():
    a, relation = setup_relation(())
    assert report(a, relation)['assessed_option_existence'] is None
    a, relation = setup_relation(((False, True),))
    assert report(a, relation, max_rows=0)['assessed_option_existence'] is None
    link = relation.link
    link = replace(link, after=replace(link.after, candidates=(replace(
        link.after.candidates[0], means=ev(S.CONFLICTED)),)))
    result = report(a, replace(relation, link=link))
    assert result['listed_option_existence'] is None
    assert result['assessed_option_existence'] is None


def test_option_status_distinguishes_conflict_limit_and_empty_relation():
    a, relation = setup_relation(())
    assert report(a, relation)['option_assessment_status'] == 'CONFLICTED'
    assert report(replace(a, mass_interpretation=ev(S.UNKNOWN)), relation)['option_assessment_status'] == 'CONFLICTED'
    a, relation = setup_relation(((False, True),))
    assert report(a, relation, max_rows=0)['option_assessment_status'] == 'UNKNOWN'
    for state in S:
        result = report(a, replace(relation, correspondence=ev(state)))
        assert result['option_assessment_status'] == ('SUPPORTED' if state is S.SUPPORTED else
                                                      'CONFLICTED' if state is S.CONFLICTED else 'UNKNOWN')


def test_supported_interpretation_does_not_mean_definite_option_existence():
    a, relation = setup_relation(((False, False), (True, True)))
    result = report(a, relation)
    assert result['option_assessment_status'] == 'SUPPORTED'
    assert result['assessed_option_existence'] == {'before': 'UNKNOWN', 'after': 'UNKNOWN'}
