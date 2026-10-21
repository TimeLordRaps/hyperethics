"""Bounded existence needs a witness; bounded absence also needs coverage."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness, DomainMembership, inventory_report
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:inventory",))


def inventory(states=(), coverage=S.UNKNOWN, correspondence=S.UNKNOWN):
    history = History(canonical_model(), "self-modeling-mind", "term",
                      episodes=(Episode("school", 1, "inherited-practice", "open-system"),))
    candidates = tuple(AccessWitness(history, "school", str(i), f"Course {i} this term",
                                    means=evidence(state), constraints_satisfied=evidence())
                       for i, state in enumerate(states))
    return AccessInventory(history, "school", "Courses during this term", candidates,
                           evidence(coverage), evidence(correspondence))


@pytest.mark.parametrize("coverage", tuple(S))
def test_one_supported_option_establishes_existence_without_complete_inventory(coverage):
    report = inventory_report(inventory((S.REFUTED, S.SUPPORTED), coverage))
    assert report["practical_option_exists"] == "SUPPORTED"
    assert report["all_practical_options_unavailable"] == "REFUTED"


@pytest.mark.parametrize("states", ((), (S.REFUTED,), (S.REFUTED, S.REFUTED)))
@pytest.mark.parametrize("coverage,expected", ((S.UNKNOWN, "UNKNOWN"),
                                              (S.REFUTED, "UNKNOWN"),
                                              (S.CONFLICTED, "CONFLICTED"),
                                              (S.SUPPORTED, "REFUTED")))
def test_absence_requires_supported_coverage(states, coverage, expected):
    assert inventory_report(inventory(states, coverage))["practical_option_exists"] == expected


def test_unknown_and_conflicted_candidates_are_not_absence():
    for state in (S.UNKNOWN, S.CONFLICTED):
        report = inventory_report(inventory((state,), S.SUPPORTED))
        assert report["practical_option_exists"] == state.value


def test_usable_but_coercive_option_is_not_free_informed_option():
    item = inventory((S.SUPPORTED,), S.SUPPORTED)
    candidate = replace(item.candidates[0], informed=evidence(),
                        meaningful_refusal=evidence(S.REFUTED))
    report = inventory_report(replace(item, candidates=(candidate,)))
    assert report["practical_option_exists"] == "SUPPORTED"
    assert report["free_informed_option_exists"] == "REFUTED"
    assert report["consent"] == "UNKNOWN"


@pytest.mark.parametrize("bridge", tuple(S))
def test_episode_projection_requires_supported_semantic_correspondence(bridge):
    report = inventory_report(inventory((S.SUPPORTED,), correspondence=bridge))
    expected = "SUPPORTED" if bridge is S.SUPPORTED else (
        "CONFLICTED" if bridge is S.CONFLICTED else "UNKNOWN")
    assert report["episode_access_from_inventory"] == expected
    assert report["episode_access_supplied"]["state"] == "UNKNOWN"


def test_changed_history_cannot_reuse_candidate():
    item = inventory((S.SUPPORTED,))
    with pytest.raises(ValueError, match="different history"):
        replace(item, history=replace(item.history, scope="other term"))


def test_duplicate_alternatives_are_rejected():
    item = inventory((S.SUPPORTED,))
    with pytest.raises(ValueError, match="duplicate"):
        replace(item, candidates=item.candidates * 2)


def test_order_does_not_change_the_report():
    item = inventory((S.REFUTED, S.SUPPORTED, S.CONFLICTED))
    assert inventory_report(item) == inventory_report(
        replace(item, candidates=tuple(reversed(item.candidates))))


@pytest.mark.parametrize("derived", tuple(S))
@pytest.mark.parametrize("supplied", tuple(S))
def test_episode_consistency_compares_all_evidence_pairs_without_overwriting(derived, supplied):
    item = inventory((derived,), coverage=S.SUPPORTED, correspondence=S.SUPPORTED)
    episode = replace(item.history.episodes[0], available_opportunity=evidence(supplied))
    history = replace(item.history, episodes=(episode,))
    item = replace(item, history=history,
                   candidates=tuple(replace(c, history=history) for c in item.candidates))
    report = inventory_report(item)
    if S.CONFLICTED in (derived, supplied):
        expected = "CONFLICTED"
    elif S.UNKNOWN in (derived, supplied):
        expected = "UNKNOWN"
    elif derived is supplied:
        expected = "AGREEMENT"
    else:
        expected = "DISAGREEMENT"
    assert report["episode_access_consistency"] == expected
    assert report["episode_access_from_inventory"] == derived.value
    assert report["episode_access_supplied"]["state"] == supplied.value


@pytest.mark.parametrize("bridge,expected", ((S.REFUTED, "NOT_COMPARABLE"),
                                             (S.UNKNOWN, "UNKNOWN"),
                                             (S.CONFLICTED, "CONFLICTED")))
def test_consistency_requires_semantic_correspondence(bridge, expected):
    assert inventory_report(inventory((S.SUPPORTED,), correspondence=bridge))[
        "episode_access_consistency"] == expected


@pytest.mark.parametrize("state", tuple(S))
def test_feasible_candidate_needs_domain_membership(state):
    item = inventory((S.SUPPORTED,), coverage=S.SUPPORTED)
    membership = DomainMembership(item, "0", evidence(state))
    report = inventory_report(item, memberships=(membership,))
    assert report["practical_option_exists"] == state.value
    assert report["membership_mode"] == "ASSESSED"
    assert report["memberships"][0]["finding"]["state"] == state.value


def test_missing_membership_never_defaults_to_supported():
    item = inventory((S.SUPPORTED,), coverage=S.SUPPORTED)
    with pytest.raises(ValueError, match="every candidate"):
        inventory_report(item, memberships=())
    assert inventory_report(item)["membership_mode"] == "STIPULATED"


def test_changed_domain_cannot_reuse_membership():
    item = inventory((S.SUPPORTED,))
    membership = DomainMembership(item, "0", evidence())
    with pytest.raises(ValueError, match="different inventory"):
        inventory_report(replace(item, definition="Different opportunities"),
                         memberships=(membership,))


def test_changed_candidate_cannot_reuse_membership():
    item = inventory((S.SUPPORTED,))
    membership = DomainMembership(item, "0", evidence())
    changed = replace(item, candidates=(replace(item.candidates[0], definition="Other course"),))
    with pytest.raises(ValueError, match="different inventory"):
        inventory_report(changed, memberships=(membership,))


def test_duplicate_membership_rejected():
    item = inventory((S.SUPPORTED,))
    membership = DomainMembership(item, "0", evidence())
    with pytest.raises(ValueError, match="duplicate"):
        inventory_report(item, memberships=(membership, membership))


def test_unknown_membership_of_unavailable_candidate_cannot_create_opportunity():
    item = inventory((S.REFUTED,), coverage=S.SUPPORTED)
    report = inventory_report(item, memberships=(DomainMembership(item, "0", evidence(S.UNKNOWN)),))
    assert report["practical_option_exists"] == "REFUTED"


def test_membership_rejects_nonexistent_candidate():
    with pytest.raises(ValueError, match="unknown alternative"):
        DomainMembership(inventory(), "missing", evidence())
