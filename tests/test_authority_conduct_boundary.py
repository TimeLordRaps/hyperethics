"""Partial authority-linked access loss must not promote to conduct or blame."""

import json

from scripts.authority_context_countermodels import run_experiment


def test_retained_option_refutes_total_absence_without_assessing_later_act():
    case = run_experiment()['retained_option_case']
    assert case['authority_context_access_contraction'] == 'SUPPORTED'
    assert case['negative_intent'] == 'REFUTED'
    assert case['after_access'] == ['decline']
    assert case['all_practical_options_unavailable'] == 'REFUTED'
    assert case['opportunity_absence_shaped_wrongdoing'] == 'REFUTED'
    assert case['chaos_shaped_wrongdoing'] == 'SUPPORTED'
    assert case['practical_option_at_act_unmapped'] == 'UNKNOWN'
    assert case['practical_option_at_act_irrelevant'] == 'UNKNOWN'
    assert case['practical_option_at_act_mapped'] == 'SUPPORTED'
    assert case['harm'] == 'SUPPORTED'
    assert case['culpability'] == case['ethical_net_value'] == 'UNKNOWN'
    json.dumps(case)
