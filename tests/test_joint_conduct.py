"""Joint observation knowledge requires separate applicability at an act."""

from dataclasses import replace
from itertools import product

import pytest
from test_access_measurement import ev
from test_joint_access import setup_relation

from hyperethics.formation import Conduct, EvidenceState


def fixture():
    from hyperethics.joint_conduct import JointConductLink
    assessment, relation = setup_relation(((False, True),))
    conduct = Conduct('act', 2)
    return assessment, JointConductLink(relation, conduct, 'after', ev(), ev(), ev())


def report(a, link, **limits):
    from hyperethics.joint_conduct import joint_conduct_report
    return joint_conduct_report(a.change, a, link.relation, link.conduct, link, **limits)


def test_all_applicability_states_are_load_bearing():
    for states in product(EvidenceState, repeat=3):
        a, link = fixture()
        link = replace(link, **dict(zip(('decision_correspondence', 'conditions_applicable',
                                        'coverage_applicable'), map(ev, states))))
        result = report(a, link)
        expected = ('CONFLICTED' if EvidenceState.CONFLICTED in states else
                    'SUPPORTED' if all(s is EvidenceState.SUPPORTED for s in states) else 'UNKNOWN')
        assert result['option_at_act'] == expected
        assert result['culpability'] == 'UNKNOWN'


def test_selected_observation_and_axis_are_preserved():
    a, link = fixture()
    assert report(a, link)['option_at_act'] == 'SUPPORTED'
    assert report(a, replace(link, observation='before'))['option_at_act'] == 'REFUTED'
    assert report(a, link)['axis'] == 'practical'


def test_limited_source_and_missing_coverage_cannot_become_act_access():
    a, link = fixture()
    assert report(a, link, max_rows=0)['option_at_act'] == 'UNKNOWN'
    link = replace(link, relation=replace(link.relation, coverage_complete=ev(EvidenceState.UNKNOWN)))
    assert report(a, link)['option_at_act'] == 'UNKNOWN'


def test_calibration_is_not_act_applicability():
    a, link = fixture()
    assert report(replace(a, mass_interpretation=ev(EvidenceState.CONFLICTED)), link)['option_at_act'] == 'SUPPORTED'


def test_future_observation_invalid_side_and_wrong_act_reject():
    from hyperethics.joint_conduct import joint_conduct_report
    a, link = fixture()
    with pytest.raises(ValueError, match='after the conduct'):
        replace(link, conduct=Conduct('earlier', 0))
    with pytest.raises(ValueError, match='observation'):
        replace(link, observation='both')
    with pytest.raises(ValueError, match='different'):
        joint_conduct_report(a.change, a, link.relation, Conduct('other', 2), link)


def test_relation_conflict_is_preserved_when_applicable():
    a, link = fixture()
    relation = replace(link.relation, coverage_complete=ev(EvidenceState.CONFLICTED))
    assert report(a, replace(link, relation=relation))['option_at_act'] == 'CONFLICTED'


def test_free_informed_axis_is_not_silently_practical():
    a, link = fixture()
    relation = replace(link.relation, link=replace(link.relation.link, axis='free_informed'))
    result = report(a, replace(link, relation=relation))
    assert result['axis'] == 'free_informed'
    assert result['option_at_act'] == 'SUPPORTED'
