"""Positive formative conditions do not imply morally positive conduct."""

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
    PositiveFormationLink,
    positive_conduct_report,
)
from hyperethics.formative_case import FormativeCase, case_report

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:positive-formation",))


def case(source="pleasure_of_order", state=S.SUPPORTED, contribution=S.SUPPORTED):
    episode = Episode("school", 1, "inherited-practice", "open-system", chaos=finding(),
                      unnecessary=finding(), authority_contribution=finding(),
                      pleasure_of_order=finding(), comfort_of_opportunity=finding(),
                      available_opportunity=finding(S.REFUTED))
    episode = replace(episode, **{source: finding(state)})
    history = History(canonical_model(), "self-modeling-mind", "term", episodes=(episode,))
    conduct = Conduct("act", 2, wrongdoing=finding(), harm=finding())
    return history, conduct, PositiveFormationLink(history, conduct, "school", source,
                                                   finding(contribution))


@pytest.mark.parametrize("source", ("pleasure_of_order", "comfort_of_opportunity",
                                    "available_opportunity"))
@pytest.mark.parametrize("state", tuple(S))
def test_each_positive_source_requires_its_own_evidence(source, state):
    result = positive_conduct_report(*case(source, state))
    assert result["condition_shaped_conduct"] == state.value
    assert result["harm"] == "SUPPORTED"
    assert result["morally_good_conduct"] == "UNKNOWN"
    assert result["culpability"] == "UNKNOWN"


def test_positive_condition_without_contribution_does_not_establish_cause():
    assert positive_conduct_report(*case(contribution=S.UNKNOWN))["condition_shaped_conduct"] == "UNKNOWN"


def test_comfort_can_contribute_while_actual_access_is_refuted():
    report = positive_conduct_report(*case("comfort_of_opportunity"))
    assert report["condition_shaped_conduct"] == "SUPPORTED"
    assert report["opportunity_profile"]["profile"] == "COMFORT_WITHOUT_ACCESS"


def test_positive_and_chaos_paths_coexist_without_cancellation():
    history, conduct, positive = case()
    chaos = FormationLink(history, conduct, "school", finding())
    report = case_report(FormativeCase(history, conduct, (chaos,), positive_links=(positive,)))
    assert report["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert report["positive_paths"][0]["condition_shaped_wrongdoing"] == "SUPPORTED"
    assert report["harm"] == "SUPPORTED"
    assert report["net_assessment"] == "UNKNOWN"


def test_cross_act_and_cross_history_reuse_rejected():
    history, conduct, link = case()
    with pytest.raises(ValueError, match="different history or conduct"):
        positive_conduct_report(history, replace(conduct, key="other"), link)
    with pytest.raises(ValueError, match="different history or conduct"):
        positive_conduct_report(replace(history, scope="other"), conduct, link)


def test_positive_source_is_not_an_arbitrary_facet():
    with pytest.raises(ValueError, match="source"):
        replace(case()[2], source="negative_intent")


def test_reverse_formation_rejected():
    history, conduct, link = case()
    with pytest.raises(ValueError, match="earlier"):
        replace(link, conduct=replace(conduct, position=1))


def test_duplicate_positive_path_rejected():
    history, conduct, link = case()
    with pytest.raises(ValueError, match="duplicate"):
        FormativeCase(history, conduct, positive_links=(link, link))
