"""FRAME: finite countermodels for authority-to-conduct causal identification.

Run with ``python scripts/authority_causal_countermodels.py``. Boolean values
mark events only; they are dimensionless and assign no moral magnitude. The
models are hypothetical mechanisms, not findings about an actual person.
"""

import json

MODELS = (
    'authority_chain',
    'common_cause',
    'competing_intervention',
    'redundant_interventions',
)

VISIBLE = (
    'authority_action', 'authority_chaos', 'context_changed',
    'listed_access_lost', 'wrongdoing',
)


def run_model(kind, *, trigger=True, authority=None, other=None):
    """Evaluate an acyclic Boolean mechanism under optional interventions.

    trigger is a held-fixed background event. Setting authority or other is a
    hypothetical intervention replacing that variable's natural equation;
    downstream equations are then recomputed. It is not a proposed live test.
    """
    if kind not in MODELS:
        raise ValueError('unknown causal model')
    natural_authority = trigger
    natural_other = trigger if kind in ('competing_intervention',
                                        'redundant_interventions') else False
    action = natural_authority if authority is None else authority
    second = natural_other if other is None else other
    if type(trigger) is not bool or type(action) is not bool or type(second) is not bool:
        raise TypeError('events and interventions must be Boolean')
    chaos = action
    if kind == 'authority_chain':
        context = chaos
    elif kind == 'common_cause':
        context = trigger
    elif kind == 'competing_intervention':
        context = second
    else:
        context = chaos or second
    access_lost = context
    wrongdoing = trigger if kind == 'common_cause' else access_lost
    return {
        'trigger': trigger,
        'authority_action': action,
        'other_intervention': second,
        'authority_chaos': chaos,
        'context_changed': context,
        'listed_access_lost': access_lost,
        'wrongdoing': wrongdoing,
    }


def run_experiment():
    cases = {}
    for kind in MODELS:
        factual = run_model(kind)
        cases[kind] = {
            'observed': {name: factual[name] for name in VISIBLE},
            'without_authority': run_model(kind, authority=False),
            'without_other': run_model(kind, other=False),
            'without_both': run_model(kind, authority=False, other=False),
        }
    traces = [tuple(case['observed'].items()) for case in cases.values()]
    natural_traces = {
        ('trigger_true' if trigger else 'trigger_false'): {
            kind: {name: run_model(kind, trigger=trigger)[name] for name in VISIBLE}
            for kind in MODELS
        }
        for trigger in (False, True)
    }
    authority_varies_at_fixed_background = any(
        len({trace['authority_action'] for trace in family.values()}) > 1
        for family in natural_traces.values()
    )
    return {
        'classification': 'FRAME synthetic structural countermodels',
        'cases': cases,
        'visible_fields': list(VISIBLE),
        'observationally_equivalent': len(set(traces)) == 1,
        'natural_traces': natural_traces,
        'authority_varies_within_fixed_background': authority_varies_at_fixed_background,
        'limitations': [
            'The same visible trace does not identify the authority-linked causal path.',
            'The natural authority rule equals the trigger in all four declared models, so '
            'the displayed family has no authority-action contrast at fixed trigger.',
            'The other intervention and background trigger are hidden in the visible trace.',
            'A null effect of removing one intervention does not rule out redundant causation.',
            'These hypothetical interventions are not ethical permission to manipulate people.',
            'No real causal evidence, culpability or ethical net value is established.',
        ],
    }


if __name__ == '__main__':
    print(json.dumps(run_experiment(), indent=2), flush=True)
