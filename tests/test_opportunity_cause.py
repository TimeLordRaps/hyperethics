"""Opportunity absence and causal contribution are different propositions."""

from dataclasses import replace

import pytest

from hyperethics.access import (
    AccessInventory,
    OpportunityFormationLink,
    opportunity_conduct_report,
)
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, History

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:opportunity-cause",))


def case(contribution=S.UNKNOWN, coverage=S.SUPPORTED):
    history = History(canonical_model(), "self-modeling-mind", "term",
                      episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
    inventory = AccessInventory(history, "school", "Specified educational alternatives",
                                coverage_complete=finding(coverage))
    conduct = Conduct("act", 2, wrongdoing=finding(), harm=finding())
    link = OpportunityFormationLink(inventory, conduct, contribution=finding(contribution))
    return inventory, conduct, link


@pytest.mark.parametrize("contribution", tuple(S))
def test_absence_never_supplies_its_own_causal_contribution(contribution):
    result = opportunity_conduct_report(*case(contribution))
    assert result["opportunity_absence_shaped_wrongdoing"] == contribution.value
    assert result["harm"] == "SUPPORTED"
    assert result["culpability"] == "UNKNOWN"
    assert result["authority_contribution"] == "UNKNOWN"


@pytest.mark.parametrize("coverage", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_causal_finding_cannot_fill_missing_absence_evidence(coverage):
    result = opportunity_conduct_report(*case(S.SUPPORTED, coverage))
    assert result["opportunity_absence_shaped_wrongdoing"] == (
        "CONFLICTED" if coverage is S.CONFLICTED else "UNKNOWN")


@pytest.mark.parametrize("position", (0, 1))
def test_formative_cause_requires_earlier_episode(position):
    inventory, conduct, link = case()
    with pytest.raises(ValueError, match="earlier"):
        replace(link, conduct=replace(conduct, position=position))


def test_causal_evidence_cannot_transfer_to_another_act():
    inventory, conduct, link = case(S.SUPPORTED)
    with pytest.raises(ValueError, match="different inventory or conduct"):
        opportunity_conduct_report(inventory, replace(conduct, key="other"), link)


def test_causal_evidence_cannot_transfer_to_changed_domain():
    inventory, conduct, link = case(S.SUPPORTED)
    with pytest.raises(ValueError, match="different inventory or conduct"):
        opportunity_conduct_report(replace(inventory, definition="Other domain"), conduct, link)


def test_refuted_wrongdoing_does_not_erase_reported_harm():
    inventory, conduct, link = case(S.SUPPORTED)
    conduct = replace(conduct, wrongdoing=finding(S.REFUTED))
    result = opportunity_conduct_report(inventory, conduct, replace(link, conduct=conduct))
    assert result["opportunity_absence_shaped_wrongdoing"] == "REFUTED"
    assert result["harm"] == "SUPPORTED"


def test_conflicting_episode_access_cannot_silently_support_causal_path():
    inventory, conduct, link = case(S.SUPPORTED)
    episode = replace(inventory.history.episodes[0], available_opportunity=finding())
    inventory = replace(inventory, history=replace(inventory.history, episodes=(episode,)),
                        episode_correspondence=finding())
    result = opportunity_conduct_report(inventory, conduct, replace(link, inventory=inventory))
    assert result["opportunity_absence_shaped_wrongdoing"] == "CONFLICTED"
    assert result["inventory"]["all_practical_options_unavailable"] == "SUPPORTED"
