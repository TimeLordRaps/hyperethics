"""The executable authority/context cases retain independent causal gates."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / 'scripts' / 'authority_context_countermodels.py'
    spec = importlib.util.spec_from_file_location('authority_context_countermodels', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_chaos_context_access_correlation_does_not_supply_causal_steps():
    result = experiment()
    unknown = result['unknown_cause']
    supplied = result['supplied_cause']
    assert unknown['negative_intent'] == supplied['negative_intent'] == 'REFUTED'
    assert unknown['context_changed'] == supplied['context_changed'] == 'SUPPORTED'
    assert unknown['listed_access_contracted'] == supplied['listed_access_contracted'] == 'SUPPORTED'
    assert unknown['path'] == 'UNKNOWN'
    assert unknown['chaos_to_context'] == unknown['context_to_access'] == 'UNKNOWN'
    assert supplied['path'] == 'SUPPORTED'
    assert supplied['chaos_to_context'] == supplied['context_to_access'] == 'SUPPORTED'
    assert unknown['ethical_net_value'] == supplied['ethical_net_value'] == 'UNKNOWN'


def test_refusal_case_is_axis_specific_and_does_not_create_a_net_score():
    practical, free = experiment()['refusal_axis']
    assert practical['axis'] == 'practical' and practical['listed_access_contracted'] == 'REFUTED'
    assert free['axis'] == 'free_informed' and free['listed_access_contracted'] == 'SUPPORTED'
    assert practical['ethical_net_value'] == free['ethical_net_value'] == 'UNKNOWN'
