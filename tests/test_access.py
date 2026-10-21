"""Synthetic practical-access counterexamples, independent of moral verdicts."""

from dataclasses import replace

import pytest

from hyperethics import consent
from hyperethics.access import AccessWitness, access_report
from hyperethics.formation import Episode, Evidence, EvidenceState, History

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:access",))


def witness(**changes):
    history = History(consent.canonical_model(), "self-modeling-mind", "school term",
                      episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
    return replace(AccessWitness(
        history, "school", "attend", "Attend the specified course during this term",
        means=finding(), constraints_satisfied=finding(),
        informed=finding(), meaningful_refusal=finding(),
    ), **changes)


def test_formal_permission_without_means_is_not_practical_access():
    report = access_report(witness(formal_permission=finding(), means=finding(S.REFUTED)))
    assert report["practical_access"] == "REFUTED"
    assert report["formal_permission"]["state"] == "SUPPORTED"


def test_usable_coercive_option_is_not_a_supported_free_informed_option():
    report = access_report(witness(meaningful_refusal=finding(S.REFUTED)))
    assert report["practical_access"] == "SUPPORTED"
    assert report["free_informed_option"] == "REFUTED"
    assert report["consent"] == "UNKNOWN"


@pytest.mark.parametrize("state", tuple(S))
def test_permission_is_independent_of_assessed_practical_constraints(state):
    report = access_report(witness(formal_permission=finding(state)))
    assert report["practical_access"] == "SUPPORTED"
    assert report["consent"] == "UNKNOWN"
    assert report["culpability"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("means", "constraints_satisfied"))
@pytest.mark.parametrize("state", (S.UNKNOWN, S.CONFLICTED, S.REFUTED))
def test_each_practical_requirement_is_load_bearing(field, state):
    report = access_report(witness(**{field: finding(state)}))
    assert report["practical_access"] == state.value


def test_failed_candidate_does_not_refute_all_opportunity():
    report = access_report(witness(means=finding(S.REFUTED)))
    assert report["episode_opportunity"]["state"] == "UNKNOWN"
    assert report["all_alternatives_unavailable"] == "UNKNOWN"
    assert report["witness"]["means"]["references"] == ["synthetic:access"]


def test_missing_episode_rejected_at_construction():
    with pytest.raises(ValueError, match="unknown episode"):
        witness(episode_key="different")


def test_witness_retains_exact_history_and_scope():
    original = witness()
    report = access_report(original)
    assert report["witness"]["history"]["scope"] == "school term"
    assert report["witness"]["history"]["subject"] == original.history.subject
    assert report["witness"]["alternative"] == "attend"


@pytest.mark.parametrize("field,value", (("means", True), ("definition", ""),
                                       ("history", None)))
def test_invalid_witness_inputs_rejected(field, value):
    with pytest.raises((TypeError, ValueError)):
        witness(**{field: value})
