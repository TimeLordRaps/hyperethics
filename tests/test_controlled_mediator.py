"""A controlled mediator response needs exact binding and independent gates."""

import importlib.util
import json
from dataclasses import replace
from pathlib import Path

import pytest

from hyperethics.controlled_mediator import (
    ControlledMediatorAssessment,
    ControlledMediatorObservation,
    controlled_mediator_report,
)
from hyperethics.formation import Evidence, EvidenceState

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:controlled-mediator",))


def case_and_dossier(*, authority_cause=S.SUPPORTED):
    path = Path(__file__).with_name("test_causal_evidence_protocol.py")
    spec = importlib.util.spec_from_file_location("causal_fixture", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.dossier(contrast=True, authority_cause=authority_cause)


def assessment(*, restored=False, unrestored=True, competing=Evidence(),
               authority_cause=S.SUPPORTED, **changes):
    case, dossier = case_and_dossier(authority_cause=authority_cause)

    def observation(key, access_lost, outcome):
        return ControlledMediatorObservation(
            key, dossier.target_background, case.change.operation, True,
            access_lost, outcome, f"synthetic:mediator:{key}")

    findings = dict(
        operation_interpretation=ev(), mediator_correspondence=ev(),
        background_stability=ev(), intervention_feasibility=ev(),
        intervention_fidelity=ev(), exclusion=ev(),
        outcome_measurement=ev(), pair_dossier_outcome_correspondence=ev(),
        dossier_act_outcome_correspondence=ev(), causal_standard_applicability=ev(),
        competing_route_assessment=competing,
    )
    findings.update(changes)
    source = ControlledMediatorAssessment(
        dossier, "Restore listed access while the authority operation remains present",
        "Loss of listed access on the exact assessed domain",
        case.authority_link.contexts.pair.axis,
        case.authority_link.contexts.before.inventory.definition,
        observation("restored", False, restored),
        observation("unrestored", True, unrestored),
        "Occurrence of the named later wrongdoing event", **findings)
    return case, source


def test_conditional_controlled_response_preserves_unknown_actual_cause_and_net():
    case, source = assessment()
    report = controlled_mediator_report(case, source)
    assert report["source_dossier"]["recorded_action_contrast"] == "SUPPORTED"
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == "PRESENT"
    assert report["natural_indirect_effect"] == "UNKNOWN"
    assert report["actual_causal_attribution"] == "UNKNOWN"
    assert report["harm"] == "SUPPORTED"
    assert report["source_dossier"]["negative_intent"] == "REFUTED"
    assert report["relative_culpability"] == report["ethical_net"] == "UNKNOWN"
    assert report["authorizes_external_action"] is False
    json.dumps(report)


def test_natural_contrast_and_raw_mediator_difference_cannot_replace_intervention_validity():
    case, source = assessment(intervention_fidelity=Evidence())
    report = controlled_mediator_report(case, source)
    assert report["source_dossier"]["recorded_action_contrast"] == "SUPPORTED"
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == "UNKNOWN"
    assert "intervention_fidelity" in report["unmet_gates"]


def test_refuted_exclusion_blocks_causal_promotion_despite_pair_difference():
    case, source = assessment(exclusion=ev(S.REFUTED))
    report = controlled_mediator_report(case, source)
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == "NOT_COMPARABLE"


def test_competing_route_can_mask_single_restoration_without_refuting_mediation():
    case, source = assessment(restored=True, unrestored=True, competing=ev())
    report = controlled_mediator_report(case, source)
    assert report["raw_pair_relation"] == "EQUAL_TRUE"
    assert report["conditional_controlled_access_response"] == "NOT_DETECTED"
    assert report["competing_route_assessment"]["state"] == "SUPPORTED"
    assert report["access_mediation_absent"] == "UNKNOWN"


def test_controlled_response_does_not_repair_refuted_authority_access_path():
    case, source = assessment(authority_cause=S.REFUTED)
    report = controlled_mediator_report(case, source)
    assert report["conditional_controlled_access_response"] == "PRESENT"
    assert report["source_dossier"]["authority_conduct_case"][
        "authority_access_path"] == "REFUTED"
    assert report["actual_causal_attribution"] == "UNKNOWN"


def test_reverse_response_is_descriptive_not_an_ethical_direction():
    case, source = assessment(restored=True, unrestored=False)
    report = controlled_mediator_report(case, source)
    assert report["raw_pair_relation"] == "RESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == "PRESENT"
    assert report["ethical_net"] == "UNKNOWN"


def test_conflicted_gate_is_not_hidden_by_a_clear_raw_pair():
    case, source = assessment(outcome_measurement=ev(S.CONFLICTED))
    report = controlled_mediator_report(case, source)
    assert report["conditional_controlled_access_response"] == "CONFLICTED"
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"


def test_measured_capacity_event_cannot_silently_become_named_wrongdoing():
    case, source = assessment()
    source = replace(
        source,
        observation_outcome_definition="Specified formative capacity is constricted",
        pair_dossier_outcome_correspondence=Evidence(),
        dossier_act_outcome_correspondence=Evidence(),
    )
    report = controlled_mediator_report(case, source)
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == "UNKNOWN"
    assert "pair_dossier_outcome_correspondence" in report["unmet_gates"]
    assert "dossier_act_outcome_correspondence" in report["unmet_gates"]
    assert report["ethical_net"] == "UNKNOWN"


@pytest.mark.parametrize("finding, state, expected", (
    ("pair_dossier_outcome_correspondence", S.REFUTED, "NOT_COMPARABLE"),
    ("dossier_act_outcome_correspondence", S.CONFLICTED, "CONFLICTED"),
))
def test_outcome_identity_gate_is_independent_of_measurement(finding, state, expected):
    case, source = assessment(**{finding: ev(state)})
    report = controlled_mediator_report(case, source)
    assert report["validity_findings"]["outcome_measurement"]["state"] == "SUPPORTED"
    assert report["raw_pair_relation"] == "UNRESTORED_ONLY"
    assert report["conditional_controlled_access_response"] == expected
    assert finding in report["unmet_gates"]


def test_changed_case_or_mismatched_intervention_coordinates_are_rejected():
    case, source = assessment()
    with pytest.raises(ValueError, match="different authority-conduct case"):
        controlled_mediator_report(replace(case, joint_path_to_conduct=Evidence()), source)
    with pytest.raises(ValueError, match="operation"):
        replace(source, restored=replace(source.restored, operation="other"))
    with pytest.raises(ValueError, match="background"):
        replace(source, unrestored=replace(source.unrestored, background="other"))
    with pytest.raises(ValueError, match="action"):
        replace(source, unrestored=replace(source.unrestored, authority_action=False))
    with pytest.raises(ValueError, match="access settings"):
        replace(source, unrestored=replace(source.unrestored, access_lost=False))
    with pytest.raises(ValueError, match="axis"):
        replace(source, axis="free_informed")
    with pytest.raises(ValueError, match="domain"):
        replace(source, domain="other access domain")
    with pytest.raises(TypeError, match="Boolean"):
        replace(source.restored, outcome=1)
    with pytest.raises(ValueError, match="observation_outcome_definition"):
        replace(source, observation_outcome_definition="")
