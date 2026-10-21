"""Independent completion oracle for conditional access bounds."""

from dataclasses import replace
from fractions import Fraction
from itertools import product

import pytest
from test_access_measurement import S, ev, fixture

from hyperethics.finite_measure import AlternativeMass


def bounds(a, link):
    from hyperethics.access_measurement import access_measurement_bounds
    return access_measurement_bounds(a.change, a, link)


def test_all_partial_singleton_observations_against_completion_oracle():
    choices = {S.SUPPORTED: (True,), S.REFUTED: (False,), S.UNKNOWN: (False, True)}
    for left, right in product(choices, repeat=2):
        a, link = fixture()
        change = replace(a.change, before=frozenset({'study'}) if left is S.SUPPORTED else frozenset(),
                         after=frozenset({'study'}) if right is S.SUPPORTED else frozenset())
        a = replace(a, change=change)
        link = replace(link, change=change,
                       before=replace(link.before, candidates=(replace(link.before.candidates[0], means=ev(left)),)),
                       after=replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(right)),)))
        completions = list(product(choices[left], choices[right]))
        gain = [Fraction(3, 2) * (not b and c) for b, c in completions]
        loss = [Fraction(3, 2) * (b and not c) for b, c in completions]
        assert bounds(a, link)['assessed_bounds'] == {
            'gain': [str(min(gain)), str(max(gain))],
            'loss': [str(min(loss)), str(max(loss))]}


@pytest.mark.parametrize('state', (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_incomplete_coverage_never_supports_exhaustive_bounds(state):
    a, link = fixture()
    link = replace(link, after=replace(link.after, coverage_complete=ev(state)))
    assert bounds(a, link)['assessed_bounds'] is None


def test_conflict_is_not_a_boolean_completion():
    a, link = fixture()
    link = replace(link, after=replace(link.after, candidates=(replace(link.after.candidates[0], means=ev(S.CONFLICTED)),)))
    result = bounds(a, link)
    assert result['listed_bounds'] is None
    assert result['assessed_bounds'] is None
    assert result['listed_endpoint_sets'] is None


@pytest.mark.parametrize('field', ('alternative_identity', 'mass_interpretation', 'coverage_complete'))
def test_interpretive_gates_remain_independent(field):
    a, link = fixture()
    result = bounds(replace(a, **{field: ev(S.UNKNOWN)}), link)
    assert result['listed_bounds']['gain'] == ['3/2', '3/2']
    assert result['assessed_bounds'] is None
    assert result['listed_endpoint_sets']['gain']['guaranteed'] == ['study']
    assert result['assessed_endpoint_sets'] is None


def test_two_alternatives_match_exhaustive_joint_completions():
    choices = {S.SUPPORTED: (True,), S.REFUTED: (False,), S.UNKNOWN: (False, True)}
    for states in product(choices, repeat=4):
        a, link = fixture()
        measure = replace(a.change.measure, alternatives=a.change.measure.alternatives + (
            AlternativeMass('travel', 'Travel', Fraction(2, 3)),))
        keys = ('study', 'travel')
        change = replace(a.change, measure=measure,
                         before=frozenset(k for k, s in zip(keys, states[:2]) if s is S.SUPPORTED),
                         after=frozenset(k for k, s in zip(keys, states[2:]) if s is S.SUPPORTED))
        inventories = []
        for inventory, pair in ((link.before, states[:2]), (link.after, states[2:])):
            candidates = tuple(replace(inventory.candidates[0], alternative=k, definition=d, means=ev(s))
                               for k, d, s in zip(keys, ('Pursue study', 'Travel'), pair))
            inventories.append(replace(inventory, candidates=candidates))
        result = bounds(replace(a, change=change), replace(link, change=change,
                        before=inventories[0], after=inventories[1]))
        outcomes = []
        completed_sets = {'gain': [], 'loss': []}
        for b0, b1, a0, a1 in product(*(choices[s] for s in states)):
            before = frozenset(k for k, present in zip(keys, (b0, b1)) if present)
            after = frozenset(k for k, present in zip(keys, (a0, a1)) if present)
            outcomes.append((measure.mass(after - before), measure.mass(before - after)))
            completed_sets['gain'].append(after - before)
            completed_sets['loss'].append(before - after)
        assert result['assessed_bounds'] == {
            name: [str(min(row[i] for row in outcomes)), str(max(row[i] for row in outcomes))]
            for i, name in enumerate(('gain', 'loss'))}
        expected_sets = {
            name: {'guaranteed': sorted(set.intersection(*(set(s) for s in sets))),
                   'possible': sorted(set.union(*(set(s) for s in sets)))}
            for name, sets in completed_sets.items()}
        assert result['listed_endpoint_sets'] == expected_sets
        assert result['assessed_endpoint_sets'] == expected_sets
        for name in ('gain', 'loss'):
            assert result['listed_bounds'][name] == [
                str(measure.mass(frozenset(expected_sets[name][kind])))
                for kind in ('guaranteed', 'possible')]


@pytest.mark.parametrize('side', ('before', 'after'))
@pytest.mark.parametrize('known', (S.SUPPORTED, S.REFUTED))
def test_unknown_neighbor_cannot_hide_known_declared_set_disagreement(side, known):
    a, link = fixture()
    measure = replace(a.change.measure, alternatives=a.change.measure.alternatives + (
        AlternativeMass('travel', 'Travel', Fraction(2, 3)),))
    declared = frozenset({'study'}) if known is S.REFUTED else frozenset()
    change = replace(a.change, measure=measure, **{side: declared})
    inventories = {}
    for name in ('before', 'after'):
        original = getattr(link, name)
        candidate = original.candidates[0]
        if name == side:
            candidate = replace(candidate, means=ev(known))
        inventories[name] = replace(original, candidates=(candidate, replace(
            original.candidates[0], alternative='travel', definition='Travel', means=ev(S.UNKNOWN))))
    result = bounds(replace(a, change=change), replace(link, change=change, **inventories))
    assert result['source_report']['derived_reachability'] == 'CONFLICTED'
    assert result['assessed_bounds'] is None
    assert result['listed_bounds'] is not None
    observation = result['source_report'][side + '_observation']
    assert observation['declared_set_disagreements'] == ['study']


@pytest.mark.parametrize('side', ('before', 'after'))
@pytest.mark.parametrize('state', (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_bounds_require_each_correspondence(side, state):
    a, link = fixture()
    result = bounds(a, replace(link, **{side + '_correspondence': ev(state)}))
    assert result['assessed_bounds'] is None
    assert side + '_correspondence' in result['blocked_by']


@pytest.mark.parametrize('state', (S.REFUTED, S.CONFLICTED))
def test_bounds_retain_supplied_opposition(state):
    a, link = fixture()
    result = bounds(replace(a, reachability_supported=ev(state)), link)
    assert result['assessed_bounds'] is None
    assert 'supplied_reachability_opposition' in result['blocked_by']


def test_empty_domain_has_zero_bounds_without_implying_worldwide_absence():
    a, link = fixture()
    change = replace(a.change, measure=replace(a.change.measure, alternatives=()),
                     before=frozenset(), after=frozenset())
    link = replace(link, change=change, before=replace(link.before, candidates=()),
                   after=replace(link.after, candidates=()))
    assert bounds(replace(a, change=change), link)['assessed_bounds'] == {
        'gain': ['0', '0'], 'loss': ['0', '0']}
    assert bounds(replace(a, change=change, coverage_complete=ev(S.UNKNOWN)), link)['assessed_bounds'] is None


def test_zero_mass_does_not_resolve_access_uncertainty():
    a, link = fixture()
    measure = replace(a.change.measure, alternatives=(replace(a.change.measure.alternatives[0], mass=Fraction(0)),))
    change = replace(a.change, measure=measure)
    link = replace(link, change=change, after=replace(link.after, candidates=(
        replace(link.after.candidates[0], means=ev(S.UNKNOWN)),)))
    result = bounds(replace(a, change=change), link)
    assert result['assessed_bounds'] == {'gain': ['0', '0'], 'loss': ['0', '0']}
    assert result['source_report']['derived_reachability'] == 'UNKNOWN'


def test_bounds_do_not_upgrade_practical_access_to_free_informed_access():
    a, link = fixture()
    link = replace(link, after=replace(link.after, candidates=(replace(
        link.after.candidates[0], meaningful_refusal=ev(S.UNKNOWN)),)))
    assert bounds(a, link)['assessed_bounds']['gain'] == ['3/2', '3/2']
    assert bounds(a, replace(link, axis='free_informed'))['assessed_bounds']['gain'] == ['0', '3/2']
