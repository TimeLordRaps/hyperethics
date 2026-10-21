"""Agency findings do not silently define culpability or authority standing."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import (
    Conduct,
    Episode,
    Evidence,
    EvidenceState,
    FormationLink,
    History,
    compare_histories,
)
from hyperethics.formative_case import FormativeCase
from hyperethics.responsibility import ConductAgency, ResponsibilityProfile, responsibility_report

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:responsibility-profile",))


def profile(**changes):
    episode = Episode("formation", 0, "inherited-practice", "open-system", chaos=evidence(),
                      unnecessary=evidence(), authority_contribution=evidence(), corruption=evidence(),
                      chaos_contribution=evidence(), negative_intent=evidence(S.REFUTED))
    history = History(canonical_model(), "self-modeling-mind", "interval", episodes=(episode,))
    conduct = Conduct("act", 1, wrongdoing=evidence(), harm=evidence())
    case = FormativeCase(history, conduct, chaos_links=(FormationLink(history, conduct, "formation", evidence()),))
    agency = ConductAgency(history, conduct, "A named adverse consequence",
                           awareness=evidence(), behavioral_control=evidence())
    return ResponsibilityProfile(case, replace(agency, **changes))


def test_supported_agency_keeps_harm_and_benign_authority_contribution_visible():
    result = responsibility_report(profile())
    assert result["aware_controlled_conduct"] == "SUPPORTED"
    assert result["case"]["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert result["case"]["harm"] == "SUPPORTED"
    assert result["agency"]["history"]["episodes"][0]["negative_intent"]["state"] == "REFUTED"
    assert result["culpability"] == result["exculpation"] == "UNKNOWN"
    assert result["l4_responsibility_from_profile"] == result["l4_standing_from_profile"] == "UNKNOWN"


def test_chaos_and_order_histories_differ_without_erasing_the_same_harm():
    adverse = profile()
    original = adverse.case.history.episodes[0]
    ordered_episode = replace(
        original, chaos=evidence(S.REFUTED), unnecessary=evidence(S.REFUTED),
        authority_contribution=evidence(S.REFUTED),
        corruption=evidence(S.REFUTED), chaos_contribution=evidence(S.REFUTED),
        pleasure_of_order=evidence(), comfort_of_opportunity=evidence(),
    )
    ordered_history = replace(adverse.case.history, episodes=(ordered_episode,))
    ordered_case = replace(
        adverse.case, history=ordered_history,
        chaos_links=(FormationLink(ordered_history, adverse.case.conduct,
                                   "formation", evidence()),),
    )
    ordered = replace(adverse, case=ordered_case,
                      agency=replace(adverse.agency, history=ordered_history))
    left, right = responsibility_report(adverse), responsibility_report(ordered)
    assert (compare_histories(adverse.case.history, ordered_history)[
        "recorded_joint_pattern_difference"] == "PRESENT")
    assert left["case"]["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert right["case"]["chaos"]["chaos_shaped_wrongdoing"] == "REFUTED"
    for result in (left, right):
        assert result["case"]["harm"] == "SUPPORTED"
        assert result["aware_controlled_conduct"] == "SUPPORTED"
        assert result["culpability"] == result["exculpation"] == "UNKNOWN"
        assert result["case"]["net_assessment"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("awareness", "behavioral_control"))
@pytest.mark.parametrize("state", tuple(S))
def test_each_agency_dimension_is_independent_and_retained(field, state):
    result = responsibility_report(profile(**{field:evidence(state)}))
    assert result["agency"][field]["state"] == state.value
    assert result["aware_controlled_conduct"] == state.value
    assert result["culpability"] == result["exculpation"] == "UNKNOWN"


def test_missing_findings_default_to_unknown():
    p = profile()
    agency = ConductAgency(p.case.history, p.case.conduct, "Named consequence")
    result = responsibility_report(replace(p, agency=agency))
    assert result["aware_controlled_conduct"] == "UNKNOWN"


def test_changed_act_or_history_rejects_reuse():
    p = profile()
    with pytest.raises(ValueError, match="different history or conduct"):
        replace(p, agency=replace(p.agency, conduct=replace(p.agency.conduct, key="other")))
    with pytest.raises(ValueError, match="different history or conduct"):
        replace(p, agency=replace(p.agency, history=replace(p.agency.history, scope="other")))


def test_consequence_and_typed_evidence_are_required():
    with pytest.raises(ValueError):
        profile(consequence="")
    with pytest.raises(TypeError, match="Evidence"):
        profile(awareness=True)


def test_no_access_assessment_does_not_mean_no_alternatives():
    result = responsibility_report(profile())
    assert result["case"]["conduct_access"] == []
    assert result["alternatives_exhaustively_assessed"] == "UNKNOWN"


def test_refuted_awareness_does_not_erase_control_or_harm():
    result = responsibility_report(profile(awareness=evidence(S.REFUTED)))
    assert result["agency"]["behavioral_control"]["state"] == "SUPPORTED"
    assert result["case"]["harm"] == "SUPPORTED"
    assert result["exculpation"] == "UNKNOWN"


@pytest.mark.parametrize("refusal,free", [(S.SUPPORTED,"SUPPORTED"), (S.REFUTED,"REFUTED")])
def test_available_informed_option_does_not_supply_consequence_awareness(refusal, free):
    from hyperethics.access import AccessInventory, AccessWitness, ConductAccessLink

    p = profile(awareness=evidence(S.REFUTED))
    candidate = AccessWitness(p.case.history, "formation", "decline", "Decline the act",
                              means=evidence(), constraints_satisfied=evidence(), informed=evidence(),
                              meaningful_refusal=evidence(refusal))
    inventory = AccessInventory(p.case.history, "formation", "Act alternatives", (candidate,), evidence())
    access = ConductAccessLink(inventory, p.case.conduct, evidence(), evidence(), evidence())
    p = replace(p, case=replace(p.case, conduct_access_links=(access,)))
    result = responsibility_report(p)
    assert result["case"]["conduct_access"][0]["free_informed_option_at_act"] == free
    assert result["agency"]["awareness"]["state"] == "REFUTED"
    assert result["agency"]["behavioral_control"]["state"] == "SUPPORTED"
    assert result["culpability"] == result["exculpation"] == "UNKNOWN"
