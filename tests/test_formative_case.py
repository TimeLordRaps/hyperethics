"""Integrated comparisons must preserve the different causal propositions."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, OpportunityFormationLink
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, FormationLink, History
from hyperethics.formative_case import FormativeCase, case_report, compare_cases

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:paired-formation",))


def case():
    episode = Episode("school", 1, "inherited-practice", "open-system",
                      chaos=evidence(), unnecessary=evidence(), authority_contribution=evidence(),
                      corruption=evidence(), chaos_contribution=evidence(),
                      comfort_of_opportunity=evidence(), available_opportunity=evidence(S.REFUTED))
    history = History(canonical_model(), "self-modeling-mind", "term", episodes=(episode,))
    conduct = Conduct("act", 2, wrongdoing=evidence(), harm=evidence())
    chaos = FormationLink(history, conduct, "school", evidence())
    inventory = AccessInventory(history, "school", "Educational options",
                                coverage_complete=evidence(), episode_correspondence=evidence())
    opportunity = OpportunityFormationLink(inventory, conduct, evidence())
    return FormativeCase(history, conduct, (chaos,), (opportunity,))


def test_two_supported_paths_do_not_become_exclusive_or_cancel_harm():
    result = case_report(case())
    assert result["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert result["opportunity_paths"][0]["opportunity_absence_shaped_wrongdoing"] == "SUPPORTED"
    assert result["harm"] == "SUPPORTED"
    assert result["culpability"] == "UNKNOWN"
    assert result["exclusive_cause"] == "UNKNOWN"
    assert result["net_assessment"] == "UNKNOWN"


def test_comfort_without_access_survives_integration():
    report = case_report(case())["opportunity_profiles"][0]
    assert report["profile"] == "COMFORT_WITHOUT_ACCESS"


def test_unequal_recorded_formation_with_same_harm_state_is_not_equal_harm():
    left = case()
    history = replace(left.history, scope="different formative interval", episodes=())
    right = FormativeCase(history, left.conduct)
    result = compare_cases(left, right)
    assert result["left"]["harm"] == result["right"]["harm"] == "SUPPORTED"
    assert "chaos" in result["histories"]["different_recorded_facets"]
    assert result["equal_harm"] == "UNKNOWN"
    assert result["relative_culpability"] == "UNKNOWN"


def test_missing_paths_are_not_absent_formation():
    source = case()
    report = case_report(FormativeCase(source.history, source.conduct))
    assert report["chaos"]["chaos_shaped_wrongdoing"] == "UNKNOWN"
    assert report["opportunity_paths"] == []
    assert report["causal_coverage"] == "UNKNOWN"


def test_cross_history_opportunity_link_rejected():
    source = case()
    with pytest.raises(ValueError, match="different history"):
        FormativeCase(replace(source.history, scope="other"), source.conduct,
                      opportunity_links=source.opportunity_links)


def test_cross_conduct_chaos_link_rejected():
    source = case()
    with pytest.raises(ValueError, match="different history or conduct"):
        replace(source, conduct=replace(source.conduct, key="other"))


def test_cross_conduct_opportunity_link_rejected():
    source = case()
    with pytest.raises(ValueError, match="different inventory or conduct"):
        FormativeCase(source.history, replace(source.conduct, key="other"),
                      opportunity_links=source.opportunity_links)


def test_duplicate_opportunity_path_rejected():
    source = case()
    with pytest.raises(ValueError, match="duplicate"):
        replace(source, opportunity_links=source.opportunity_links * 2)
