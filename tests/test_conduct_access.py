"""Past opportunity is neither present choice nor evidence of culpability."""

from dataclasses import replace

import pytest

from hyperethics.access import (
    AccessInventory,
    AccessWitness,
    ConductAccessLink,
    DomainMembership,
    conduct_access_report,
)
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, History
from hyperethics.formative_case import FormativeCase, case_report

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:conduct-access",))


def link(*, available=S.SUPPORTED, coverage=S.SUPPORTED, **changes):
    history = History(canonical_model(), "self-modeling-mind", "interval", episodes=(
        Episode("observation", 1, "inherited-practice", "open-system"),))
    candidate = AccessWitness(history, "observation", "decline", "Decline the proposed act",
                              means=evidence(available), constraints_satisfied=evidence(),
                              informed=evidence(), meaningful_refusal=evidence())
    inventory = AccessInventory(history, "observation", "Alternatives to this act",
                                (candidate,), evidence(coverage))
    return replace(ConductAccessLink(inventory, Conduct("act", 2, harm=evidence()),
                   decision_correspondence=evidence(), conditions_applicable=evidence(),
                   coverage_applicable=evidence()), **changes)


def report(item):
    return conduct_access_report(item.inventory, item.conduct, item)


def test_bound_applicability_projects_access_without_consent_or_blame():
    result = report(link())
    assert result["practical_option_at_act"] == result["free_informed_option_at_act"] == "SUPPORTED"
    assert result["harm"] == "SUPPORTED"
    assert result["culpability"] == result["consent"] == result["causal_contribution"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("decision_correspondence", "conditions_applicable"))
@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.REFUTED,"UNKNOWN"),
                                           (S.CONFLICTED,"CONFLICTED")])
def test_past_access_cannot_replace_missing_bridge(field, state, expected):
    result = report(link(**{field:evidence(state)}))
    assert result["inventory"]["practical_option_exists"] == "SUPPORTED"
    assert result["practical_option_at_act"] == expected


def test_one_live_candidate_does_not_need_exhaustive_coverage():
    result = report(link(coverage=S.UNKNOWN, coverage_applicable=Evidence()))
    assert result["practical_option_at_act"] == "SUPPORTED"
    assert result["all_practical_options_unavailable_at_act"] == "REFUTED"


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.REFUTED,"UNKNOWN"),
                                           (S.CONFLICTED,"CONFLICTED"), (S.SUPPORTED,"REFUTED")])
def test_past_exhaustive_absence_needs_current_coverage(state, expected):
    result = report(link(available=S.REFUTED, coverage_applicable=evidence(state)))
    assert result["inventory"]["practical_option_exists"] == "REFUTED"
    assert result["practical_option_at_act"] == expected


def test_missing_original_coverage_cannot_be_repaired_by_transport_claim():
    assert report(link(available=S.REFUTED, coverage=S.UNKNOWN))["practical_option_at_act"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("informed", "meaningful_refusal"))
def test_practical_choice_is_not_a_free_informed_choice(field):
    item = link()
    candidate = replace(item.inventory.candidates[0], **{field:evidence(S.REFUTED)})
    item = replace(item, inventory=replace(item.inventory, candidates=(candidate,)))
    result = report(item)
    assert result["practical_option_at_act"] == "SUPPORTED"
    assert result["free_informed_option_at_act"] == "REFUTED"
    assert result["culpability"] == "UNKNOWN"


def test_membership_uncertainty_and_exact_inventory_binding_are_retained():
    item = link()
    member = DomainMembership(item.inventory, "decline")
    item = replace(item, memberships=(member,))
    assert report(item)["practical_option_at_act"] == "UNKNOWN"
    with pytest.raises(ValueError, match="different inventory"):
        replace(item, inventory=replace(item.inventory, definition="Other domain"))


def test_future_observation_rejected_and_same_position_still_needs_bridge():
    item = link()
    with pytest.raises(ValueError, match="after"):
        replace(item, conduct=replace(item.conduct, position=0))
    same = replace(item, conduct=replace(item.conduct, position=1), conditions_applicable=Evidence())
    assert report(same)["practical_option_at_act"] == "UNKNOWN"


def test_reused_evidence_for_changed_act_is_rejected():
    item = link()
    with pytest.raises(ValueError, match="different inventory or conduct"):
        conduct_access_report(item.inventory, replace(item.conduct, key="other"), item)


def test_case_retains_act_access_separately_from_formation_and_harm():
    item = link()
    case = FormativeCase(item.inventory.history, item.conduct, conduct_access_links=(item,))
    result = case_report(case)
    assert result["conduct_access"][0]["practical_option_at_act"] == "SUPPORTED"
    assert result["opportunity_paths"] == []
    assert result["harm"] == "SUPPORTED"
    assert result["culpability"] == "UNKNOWN"
    with pytest.raises(ValueError, match="different inventory or conduct"):
        replace(case, conduct=replace(case.conduct, key="changed"))
    with pytest.raises(ValueError, match="duplicate conduct access"):
        replace(case, conduct_access_links=(item,item))


def test_default_link_does_not_assume_any_applicability():
    item = link()
    result = report(ConductAccessLink(item.inventory, item.conduct))
    assert result["practical_option_at_act"] == "UNKNOWN"


def test_conflicting_corresponding_episode_blocks_projection_without_overwrite():
    item = link()
    episode = replace(item.inventory.history.episodes[0], available_opportunity=evidence(S.REFUTED))
    history = replace(item.inventory.history, episodes=(episode,))
    candidate = replace(item.inventory.candidates[0], history=history)
    inventory = replace(item.inventory, history=history, candidates=(candidate,),
                        episode_correspondence=evidence())
    result = report(replace(item, inventory=inventory))
    assert result["inventory"]["practical_option_exists"] == "SUPPORTED"
    assert result["inventory"]["episode_access_consistency"] == "DISAGREEMENT"
    assert result["practical_option_at_act"] == "CONFLICTED"


def test_past_deprivation_can_shape_conduct_despite_later_available_choice():
    from hyperethics.access import OpportunityFormationLink

    item = link()
    history = replace(item.inventory.history, episodes=(
        Episode("earlier", 0, "inherited-practice", "open-system"),
        *item.inventory.history.episodes))
    candidate = replace(item.inventory.candidates[0], history=history)
    item = replace(item, inventory=replace(item.inventory, history=history, candidates=(candidate,)),
                   conduct=replace(item.conduct, wrongdoing=evidence()))
    deprived = AccessInventory(history, "earlier", "Earlier options", coverage_complete=evidence())
    cause = OpportunityFormationLink(deprived, item.conduct, evidence())
    case = FormativeCase(history, item.conduct, opportunity_links=(cause,), conduct_access_links=(item,))
    result = case_report(case)
    assert result["opportunity_paths"][0]["opportunity_absence_shaped_wrongdoing"] == "SUPPORTED"
    assert result["conduct_access"][0]["free_informed_option_at_act"] == "SUPPORTED"
    assert result["harm"] == "SUPPORTED"
    assert result["culpability"] == "UNKNOWN"
