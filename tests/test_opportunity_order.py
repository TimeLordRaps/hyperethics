"""Restriction can leave options; crossing sets have no inclusion ranking."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness, DomainMembership
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.opportunity_order import OpportunityComparison, opportunity_comparison_report

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:opportunity-order",))


def inventory(states, *, episode_key="before", coverage=S.SUPPORTED):
    history = History(canonical_model(), "self-modeling-mind", "interval",
                      episodes=(Episode("before", 0, "inherited-practice", "open-system"),
                                Episode("after", 2, "inherited-practice", "open-system")))
    candidates = tuple(AccessWitness(history, episode_key, str(i), f"Alternative {i}",
                                    means=finding(state), constraints_satisfied=finding(),
                                    informed=finding(), meaningful_refusal=finding())
                       for i, state in enumerate(states))
    return AccessInventory(history, episode_key, "Matched domain", candidates, finding(coverage))


def compare(left, right, **kwargs):
    return opportunity_comparison_report(OpportunityComparison(left, right, finding(), **kwargs))


def test_partial_restriction_leaves_an_available_option():
    report = compare(inventory((S.SUPPORTED, S.SUPPORTED)),
                     inventory((S.SUPPORTED, S.REFUTED), episode_key="after"))
    assert report["domain_practical_relation"] == "RIGHT_STRICT_SUBSET"
    assert report["right"]["practical_option_exists"] == "SUPPORTED"
    assert report["net_value"] == "UNKNOWN"


def test_crossing_sets_are_not_ranked_by_counts():
    report = compare(inventory((S.SUPPORTED, S.REFUTED)),
                     inventory((S.REFUTED, S.SUPPORTED), episode_key="after"))
    assert report["domain_practical_relation"] == "INCOMPARABLE"


@pytest.mark.parametrize("coverage", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_incomplete_domain_does_not_inherit_listed_restriction(coverage):
    report = compare(inventory((S.SUPPORTED,), coverage=coverage),
                     inventory((S.REFUTED,), episode_key="after"))
    assert report["listed_practical_relation"] == "RIGHT_STRICT_SUBSET"
    assert report["domain_practical_relation"] == (
        "CONFLICTED" if coverage is S.CONFLICTED else "UNKNOWN")


def test_unknown_membership_blocks_feasible_option_from_deciding_order():
    left = inventory((S.SUPPORTED,))
    right = inventory((S.REFUTED,), episode_key="after")
    report = compare(left, right, left_memberships=(DomainMembership(left, "0"),))
    assert report["listed_practical_relation"] == "UNKNOWN"
    assert set(report["possible_listed_practical_relations"]) == {"EQUAL", "RIGHT_STRICT_SUBSET"}


def test_self_comparison_is_reflexive_with_unknown_membership():
    item = inventory((S.UNKNOWN,))
    assert compare(item, item)["listed_practical_relation"] == "EQUAL"


@pytest.mark.parametrize("basis,expected", ((S.UNKNOWN, "UNKNOWN"),
                                           (S.REFUTED, "NOT_COMPARABLE"),
                                           (S.CONFLICTED, "CONFLICTED")))
def test_matching_labels_do_not_supply_comparability(basis, expected):
    item = inventory((S.SUPPORTED,))
    report = opportunity_comparison_report(OpportunityComparison(item, item, finding(basis)))
    assert report["listed_practical_relation"] == expected


def test_unmatched_definitions_are_rejected():
    left = inventory((S.SUPPORTED,))
    with pytest.raises(ValueError, match="domain"):
        OpportunityComparison(left, replace(left, definition="Other domain"), finding())
    with pytest.raises(ValueError, match="alternative meanings"):
        OpportunityComparison(left, replace(left, candidates=(replace(
            left.candidates[0], definition="Other meaning"),)), finding())


def test_coercion_changes_free_options_without_changing_practical_options():
    left = inventory((S.SUPPORTED,))
    right = inventory((S.SUPPORTED,), episode_key="after")
    right = replace(right, candidates=(replace(right.candidates[0],
                    meaningful_refusal=finding(S.REFUTED)),))
    report = compare(left, right)
    assert report["domain_practical_relation"] == "EQUAL"
    assert report["domain_free_informed_relation"] == "RIGHT_STRICT_SUBSET"
