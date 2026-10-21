"""The worked example must separate formation from conditional access arithmetic."""

import importlib.util
from pathlib import Path


def example():
    path = Path(__file__).parents[1] / 'scripts' / 'dependent_opportunity_example.py'
    spec = importlib.util.spec_from_file_location('dependent_opportunity_example', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_example()


def test_dependency_changes_bounds_without_changing_marginal_findings():
    result = example()
    for case in result['cases']:
        assert case['persistent']['assessed_outcomes'] == [['0', '0']]
        assert case['unrestricted']['assessed_outcomes'] == [['0', '0'], ['0', '1'], ['1', '0']]
        assert case['sample_only']['assessed_outcomes'] is None
        assert case['sample_only']['listed_outcomes'] == [['0', '0']]
        assert case['marginal_bounds'] == {'gain': ['0', '1'], 'loss': ['0', '1']}


def test_adverse_effect_does_not_require_negative_intent_or_establish_guilt():
    result = example()
    adverse, ordered = result['cases']
    assert adverse['formation']['episodes'][0]['authority_corruption'] == 'SUPPORTED'
    assert adverse['formation']['episodes'][0]['effect_with_negative_intent'] == 'REFUTED'
    assert ordered['formation']['episodes'][0]['authority_corruption'] == 'REFUTED'
    for case in result['cases']:
        assert case['opportunity']['available_opportunity']['state'] == 'UNKNOWN'
        assert case['opportunity']['culpability'] == 'UNKNOWN'
        assert case['formation']['net_assessment'] == 'UNKNOWN'
    assert ordered['opportunity']['comfort_of_opportunity']['state'] == 'SUPPORTED'
    assert result['synthetic'] is True


def test_harm_and_agency_survive_every_act_applicability_variant():
    for case in example()['cases']:
        for state, expected in (('SUPPORTED', 'SUPPORTED'), ('UNKNOWN', 'UNKNOWN'),
                                ('REFUTED', 'UNKNOWN'), ('CONFLICTED', 'CONFLICTED')):
            joined = case['conduct_variants'][state]
            assert joined['option_at_act'] == expected
            assert joined['harm'] == 'SUPPORTED'
            assert joined['awareness'] == joined['behavioral_control'] == 'UNKNOWN'
            assert joined['culpability'] == joined['exculpation'] == 'UNKNOWN'
            assert joined['causal_contribution'] == 'UNKNOWN'
