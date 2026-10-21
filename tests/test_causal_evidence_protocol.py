"""Observational support and rival screens must not certify a causal claim."""

import importlib.util
import json
from dataclasses import replace
from pathlib import Path

import pytest

from hyperethics.causal_protocol import (
    CausalEvidenceDossier,
    CausalObservation,
    RivalMechanism,
    causal_evidence_report,
)
from hyperethics.formation import Evidence, EvidenceState

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ('synthetic:causal-protocol',))


def authority_case(*, authority_cause=S.SUPPORTED, joint_cause=S.SUPPORTED):
    path = Path(__file__).with_name('test_authority_conduct_case.py')
    spec = importlib.util.spec_from_file_location('authority_case_fixture', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.case(authority_cause=authority_cause, joint_cause=joint_cause)


def observation(key, background, action, outcome):
    return CausalObservation(key, background, action, outcome,
                             f'synthetic:observation:{key}')


def dossier(*, contrast=False, rivals=None, authority_cause=S.SUPPORTED,
            joint_cause=S.SUPPORTED, **findings):
    case = authority_case(authority_cause=authority_cause, joint_cause=joint_cause)
    rows = (observation('low', 'trigger_false', False, False),
            observation('high', 'trigger_true', True, True))
    if contrast:
        rows += (observation('high-no-action', 'trigger_true', False, False),)
    if rivals is None:
        rivals = (RivalMechanism('common-cause', 'Trigger drives context and conduct', ev()),)
    supplied = dict(observation_correspondence=ev(), background_comparability=ev(),
                    background_sufficiency=ev(), measurement_validity=ev(),
                    intervention_applicability=ev(), causal_standard_applicability=ev(),
                    rival_search_coverage=ev())
    supplied.update(findings)
    return case, CausalEvidenceDossier(
        case, 'Declared trigger strata', 'trigger_true',
        'Later specified act occurred', 'Set authority action absent, hold trigger fixed',
        'Declared single-removal contrast, without a general actual-cause claim',
        rows, rivals, **supplied)


def test_supported_joint_path_and_natural_traces_lack_action_contrast():
    case, source = dossier()
    report = causal_evidence_report(case, source)
    assert report['joint_path_supplied'] == 'SUPPORTED'
    assert report['recorded_action_contrast'] == 'REFUTED'
    assert report['target_action_counts'] == {'false': 0, 'true': 1}
    assert 'recorded_action_contrast' in report['unmet_review_gates']
    assert report['compatible_rivals'] == ['common-cause']
    assert report['real_world_causal_attribution'] == 'UNKNOWN'
    assert report['culpability'] == report['ethical_net_value'] == 'UNKNOWN'
    json.dumps(report)


def test_recorded_contrast_with_compatible_rival_remains_unidentified():
    case, source = dossier(contrast=True)
    report = causal_evidence_report(case, source)
    assert report['recorded_action_contrast'] == 'SUPPORTED'
    assert report['target_action_counts'] == {'false': 1, 'true': 1}
    assert report['descriptive_outcomes_by_action'] == {'false': [False], 'true': [True]}
    assert report['named_rival_screen'] == 'COMPATIBLE_RIVAL_PRESENT'
    assert report['real_world_causal_attribution'] == 'UNKNOWN'


def test_refuted_named_rivals_and_supported_review_findings_are_still_not_proof():
    rivals = (RivalMechanism('common-cause', 'Trigger drives both', ev(S.REFUTED)),
              RivalMechanism('other-authority', 'Another intervention drives change',
                             ev(S.REFUTED)))
    case, source = dossier(contrast=True, rivals=rivals)
    report = causal_evidence_report(case, source)
    assert report['named_rival_screen'] == 'NO_COMPATIBLE_NAMED_RIVAL_IN_SUPPLIED_SET'
    assert report['unmet_review_gates'] == []
    assert report['causal_identification_gate'] == 'UNKNOWN'
    assert report['real_world_causal_attribution'] == 'UNKNOWN'
    assert report['authorizes_external_action'] is False


def test_empty_records_and_rival_set_keep_the_support_gap_visible():
    case, source = dossier(contrast=True, rivals=())
    source = replace(source, observations=())
    report = causal_evidence_report(case, source)
    assert report['target_action_counts'] == {'false': 0, 'true': 0}
    assert report['recorded_action_contrast'] == 'REFUTED'
    assert report['named_rival_screen'] == 'NO_RIVALS_NAMED'
    assert {'recorded_action_contrast', 'named_rivals'} <= set(report['unmet_review_gates'])
    assert report['causal_identification_gate'] == 'UNKNOWN'


@pytest.mark.parametrize('state,expected', (
    (S.UNKNOWN, 'UNRESOLVED'), (S.CONFLICTED, 'CONFLICTED'),
))
def test_unknown_and_conflicted_rival_evidence_remain_visible(state, expected):
    case, source = dossier(contrast=True, rivals=(
        RivalMechanism('competing', 'Other intervention could drive change', ev(state)),))
    report = causal_evidence_report(case, source)
    assert report['named_rival_screen'] == expected
    assert report['rivals'][0]['compatible']['state'] == state.value
    assert report['real_world_causal_attribution'] == 'UNKNOWN'


def test_changed_exact_case_and_malformed_observations_rejected():
    case, source = dossier()
    with pytest.raises(ValueError, match='different authority-conduct case'):
        causal_evidence_report(replace(case, joint_path_to_conduct=Evidence()), source)
    with pytest.raises(TypeError, match='Boolean'):
        observation('invalid', 'trigger_true', 1, True)
    with pytest.raises(ValueError, match='duplicate observation'):
        replace(source, observations=source.observations + (source.observations[0],))
    with pytest.raises(ValueError, match='duplicate rival'):
        replace(source, rivals=source.rivals * 2)


@pytest.mark.parametrize('field', ('background_sufficiency',
                                    'causal_standard_applicability'))
def test_unassessed_scope_and_causal_standard_block_review_completeness(field):
    case, source = dossier(contrast=True, **{field: Evidence()})
    report = causal_evidence_report(case, source)
    assert field in report['unmet_review_gates']
    assert report['real_world_causal_attribution'] == 'UNKNOWN'


@pytest.mark.parametrize('cause,gate', (
    ({'authority_cause': S.UNKNOWN}, 'authority_access_path'),
    ({'joint_cause': S.UNKNOWN}, 'joint_path_to_conduct'),
))
def test_underlying_authority_or_joint_path_cannot_disappear_from_review(cause, gate):
    case, source = dossier(contrast=True, rivals=(
        RivalMechanism('common-cause', 'Trigger drives both', ev(S.REFUTED)),), **cause)
    report = causal_evidence_report(case, source)
    assert gate in report['unmet_review_gates']
    assert report['real_world_causal_attribution'] == 'UNKNOWN'


def test_refuted_prerequisite_and_supported_joint_claim_stay_in_dossier_receipt():
    case, source = dossier(contrast=True, authority_cause=S.REFUTED)
    report = causal_evidence_report(case, source)
    assert 'authority_access_path' in report['unmet_review_gates']
    assert report['authority_conduct_case']['dependency_tensions'] == [
        'joint_path_support_vs_refuted_authority_access_path'
    ]
    assert report['causal_identification_gate'] == 'UNKNOWN'
