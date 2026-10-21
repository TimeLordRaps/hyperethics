"""Native Space and assessed access can vary independently."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / 'scripts' / 'space_context_countermodels.py'
    spec = importlib.util.spec_from_file_location('space_context_countermodels', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_four_space_access_combinations_have_supported_source_observations():
    result = experiment()
    rows = result['four_cases']
    assert {(r['space_changed'], r['access_changed']) for r in rows} == {
        (False, False), (False, True), (True, False), (True, True)}
    assert all(r['source_direction'] == 'provides' for r in rows)
    assert all(r['derived_reachability'] == 'SUPPORTED' for r in rows)
    assert all(r['before_observation'] == r['after_observation'] == 'SUPPORTED' for r in rows)
    assert all(r['transition_supported'] == r['representation_supported'] == 'UNKNOWN' for r in rows)
    assert all(r['strict_set_case'] == 'UNKNOWN' for r in rows)
    assert all(r['native_bridge_status'] == r['ethical_net_value'] == 'UNKNOWN' for r in rows)


def test_same_space_can_have_different_practical_access():
    rows = experiment()['four_cases']
    witness = next(r for r in rows if not r['space_changed'] and r['access_changed'])
    assert witness['source_space'] == witness['target_space'] == 'wide-space'
    assert witness['before_access'] == ['study']
    assert witness['after_access'] == []
    assert witness['static_space_only_reading'] == 'REFUTED_IN_CASE'
    assert witness['context_contribution'] == 'UNKNOWN'


def test_changed_space_can_leave_access_unchanged():
    rows = experiment()['four_cases']
    witness = next(r for r in rows if r['space_changed'] and not r['access_changed'])
    assert witness['source_space'] == 'wide-space'
    assert witness['target_space'] == 'narrowed-space'
    assert witness['before_access'] == witness['after_access'] == ['study']
    assert witness['static_space_only_reading'] == 'NOT_REFUTED_IN_CASE'
    assert witness['transition_supported'] == 'UNKNOWN'


def test_unknown_source_does_not_falsify_static_mapping():
    row = experiment()['unknown_source']
    assert row['raw_declared_access_changed'] is True
    assert row['derived_reachability'] == 'UNKNOWN'
    assert row['after_observation'] == 'UNKNOWN'
    assert row['static_space_only_reading'] == 'UNKNOWN'
    assert 'after_observation' in row['static_mapping_blocked_by']
    assert row['ethical_net_value'] == 'UNKNOWN'


def test_free_informed_change_need_not_be_practical_change():
    rows = experiment()['axis_cases']
    practical = next(r for r in rows if r['axis'] == 'practical')
    free = next(r for r in rows if r['axis'] == 'free_informed')
    assert practical['source_space'] == free['source_space'] == 'wide-space'
    assert practical['target_space'] == free['target_space'] == 'wide-space'
    assert practical['before_access'] == practical['after_access'] == ['study']
    assert free['before_access'] == ['study'] and free['after_access'] == []
    assert practical['static_space_only_reading'] == 'NOT_REFUTED_IN_CASE'
    assert free['static_space_only_reading'] == 'REFUTED_IN_CASE'
    assert practical['native_bridge_status'] == free['native_bridge_status'] == 'UNKNOWN'


def test_conflicted_access_and_unknown_correspondence_block_mapping_claim():
    spec = importlib.util.spec_from_file_location(
        'space_context_countermodels',
        Path(__file__).parents[1] / 'scripts' / 'space_context_countermodels.py',
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    kwargs = dict(changed_space=False, axis='practical',
                  before=frozenset({'study'}), after=frozenset())
    conflicted = module._case(
        **kwargs, after_means=module.EvidenceState.CONFLICTED)
    unknown_pair = module._case(
        **kwargs, after_means=module.EvidenceState.REFUTED,
        snapshot_correspondence=module.EvidenceState.UNKNOWN)
    assert conflicted['static_space_only_reading'] == 'CONFLICTED'
    assert 'after_observation' in conflicted['static_mapping_blocked_by']
    assert unknown_pair['before_observation'] == unknown_pair['after_observation'] == 'SUPPORTED'
    assert unknown_pair['static_space_only_reading'] == 'UNKNOWN'
    assert 'snapshot_correspondence' in unknown_pair['static_mapping_blocked_by']


def test_declared_context_countermodels_preserve_richer_representation_options():
    result = experiment()
    same, different, unknown = result['contextual_cases']
    assert same['space_changed'] is different['space_changed'] is unknown['space_changed'] is False
    assert all(row['static_space_only_reading'] == 'REFUTED_IN_CASE'
               for row in (same, different, unknown))
    assert same['context_indexed_mapping_case'] == 'REFUTED_IN_CASE'
    assert different['context_indexed_mapping_case'] == 'NOT_REFUTED_IN_CASE'
    assert unknown['context_indexed_mapping_case'] == 'UNKNOWN'
    assert all(row['witness_state_changes'] == [
        {'alternative': 'study', 'facet': 'means',
         'before': 'SUPPORTED', 'after': 'REFUTED'}]
               for row in (same, different, unknown))
    assert all(row['context_causal_contribution'] == row['ethical_net_value'] == 'UNKNOWN'
               for row in (same, different, unknown))


def test_context_labels_alone_do_not_upgrade_four_way_cases():
    rows = experiment()['four_cases']
    assert all(row['context_indexed_mapping_case'] == 'UNKNOWN' for row in rows)
