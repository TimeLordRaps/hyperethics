"""Counterexamples for comfort/access independence; all findings are synthetic."""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics import consent
from hyperethics.formation import Episode, Evidence, EvidenceState, History, opportunity_report

S = EvidenceState


def make_history(comfort, access, pleasure=S.UNKNOWN):
    def evidence(state):
        return Evidence(state, ("synthetic:opportunity",))
    event = Episode("education", 1, "inherited-practice", "open-system",
                    comfort_of_opportunity=evidence(comfort),
                    available_opportunity=evidence(access),
                    pleasure_of_order=evidence(pleasure))
    return History(consent.canonical_model(), "self-modeling-mind", "education interval",
                   episodes=(event,))


@pytest.mark.parametrize("comfort,access", tuple(product(S, repeat=2)))
def test_all_opportunity_states_preserve_independent_findings(comfort, access):
    history = make_history(comfort, access)
    result = opportunity_report(history, "education")
    assert result["comfort_of_opportunity"]["state"] == comfort.value
    assert result["available_opportunity"]["state"] == access.value
    assert result["culpability"] == "UNKNOWN"
    assert result["deception"] == "UNKNOWN"
    assert result["consent"] == "UNKNOWN"
    if S.CONFLICTED in (comfort, access):
        assert result["profile"] == "CONFLICTED"
    elif S.UNKNOWN in (comfort, access):
        assert result["profile"] == "UNKNOWN"
    else:
        cases = {
            (S.SUPPORTED, S.SUPPORTED): "COMFORT_WITH_ACCESS",
            (S.SUPPORTED, S.REFUTED): "COMFORT_WITHOUT_ACCESS",
            (S.REFUTED, S.SUPPORTED): "ACCESS_WITHOUT_COMFORT",
            (S.REFUTED, S.REFUTED): "NEITHER_COMFORT_NOR_ACCESS",
        }
        assert result["profile"] == cases[comfort, access]


def test_pleasure_cannot_supply_missing_access_or_comfort():
    for pleasure in S:
        result = opportunity_report(make_history(S.UNKNOWN, S.UNKNOWN, pleasure), "education")
        assert result["profile"] == "UNKNOWN"
        assert result["pleasure_of_order"]["state"] == pleasure.value


def test_report_preserves_scope_and_evidence_without_claiming_absence_of_belief():
    history = make_history(S.REFUTED, S.SUPPORTED)
    result = opportunity_report(history, "education")
    assert result["history"]["subject"] == history.subject
    assert result["history"]["scope"] == history.scope
    assert result["episode_key"] == "education"
    assert result["comfort_of_opportunity"]["references"] == ["synthetic:opportunity"]
    assert result["belief_in_opportunity"] == "UNKNOWN"
    assert result["net_order"] == "UNKNOWN"


def test_missing_episode_is_rejected_instead_of_borrowing_another_scope():
    history = make_history(S.SUPPORTED, S.SUPPORTED)
    with pytest.raises(ValueError, match="unknown episode"):
        opportunity_report(replace(history, episodes=()), "education")


def test_invalid_history_is_rejected():
    with pytest.raises(TypeError, match="History"):
        opportunity_report(None, "education")
