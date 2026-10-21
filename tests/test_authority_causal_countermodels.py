"""Identical observations can hide different authority interventions."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / 'scripts' / 'authority_causal_countermodels.py'
    spec = importlib.util.spec_from_file_location('authority_causal_countermodels', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_same_observed_trace_does_not_identify_authority_effect():
    result = experiment()
    cases = result['cases']
    observations = [case['observed'] for case in cases.values()]
    assert observations == [observations[0]] * 4
    assert all(observations[0].values())
    assert result['observationally_equivalent'] is True
    assert cases['authority_chain']['without_authority']['wrongdoing'] is False
    assert cases['common_cause']['without_authority']['wrongdoing'] is True
    assert cases['competing_intervention']['without_authority']['wrongdoing'] is True
    assert cases['redundant_interventions']['without_authority']['wrongdoing'] is True


def test_competing_and_redundant_interventions_need_different_tests():
    cases = experiment()['cases']
    assert cases['competing_intervention']['without_other']['wrongdoing'] is False
    assert cases['redundant_interventions']['without_other']['wrongdoing'] is True
    assert cases['redundant_interventions']['without_both']['wrongdoing'] is False
    assert cases['common_cause']['without_both']['wrongdoing'] is True
    assert cases['redundant_interventions']['observed']['wrongdoing'] is True


def test_both_natural_background_values_still_fail_to_distinguish_mechanisms():
    result = experiment()
    for trigger, name in ((False, 'trigger_false'), (True, 'trigger_true')):
        traces = result['natural_traces'][name]
        assert len({tuple(trace.items()) for trace in traces.values()}) == 1
        assert next(iter(traces.values())) == {
            field: trigger for field in result['visible_fields']}
    assert result['authority_varies_within_fixed_background'] is False
    assert result['cases']['authority_chain']['without_authority']['wrongdoing'] is False
    assert result['cases']['common_cause']['without_authority']['wrongdoing'] is True
