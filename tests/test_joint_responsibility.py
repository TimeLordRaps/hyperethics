"""Evidence joins preserve agency findings and require exact history/act identity."""

from dataclasses import replace
from itertools import product

import pytest
from test_access_measurement import S, ev
from test_joint_conduct import fixture

from hyperethics.formative_case import FormativeCase
from hyperethics.responsibility import ConductAgency, ResponsibilityProfile, responsibility_report


def profile(link):
    history = link.relation.link.change.history
    return ResponsibilityProfile(FormativeCase(history, link.conduct),
                                 ConductAgency(history, link.conduct, 'Specified consequence'))


def joined(p, a, link, **limits):
    from hyperethics.responsibility import responsibility_joint_access_report
    return responsibility_joint_access_report(p, a, link, **limits)


def test_access_does_not_upgrade_any_agency_finding():
    a, link = fixture()
    base = profile(link)
    for awareness, control in product(S, repeat=2):
        p = replace(base, agency=replace(base.agency, awareness=ev(awareness), behavioral_control=ev(control)))
        result = joined(p, a, link)
        assert result['responsibility'] == responsibility_report(p)
        assert result['joint_act_access']['option_at_act'] == 'SUPPORTED'
        assert result['culpability'] == result['exculpation'] == 'UNKNOWN'
        assert result['alternatives_exhaustively_assessed'] == 'UNKNOWN'


@pytest.mark.parametrize('kind', ('history', 'conduct'))
def test_changed_binding_rejects_join(kind):
    a, link = fixture()
    p = profile(link)
    history, conduct = p.case.history, p.case.conduct
    if kind == 'history':
        history = replace(history, scope='Other context')
    else:
        conduct = replace(conduct, key='Other act')
    changed = ResponsibilityProfile(FormativeCase(history, conduct), ConductAgency(history, conduct, 'Risk'))
    with pytest.raises(ValueError, match='different history or conduct'):
        joined(changed, a, link)


def test_limits_keep_profile_and_withhold_access():
    a, link = fixture()
    p = profile(link)
    result = joined(p, a, link, max_rows=0)
    assert result['responsibility'] == responsibility_report(p)
    assert result['joint_act_access']['option_at_act'] == 'UNKNOWN'
