"""Matched observations do not imply that the intervention caused the change."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.consent import canonical_model
from hyperethics.formation import Episode, Evidence, EvidenceState, History
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.opportunity_order import OpportunityComparison
from hyperethics.shielding import (
    ShieldingIntervention,
    ShieldingOpportunityLink,
    shielding_opportunity_report,
)

S = EvidenceState


def finding(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:shielding-opportunity",))


def link():
    history = History(canonical_model(), "self-modeling-mind", "interval",
                      episodes=(Episode("before", 0, "inherited-practice", "open-system"),
                                Episode("after", 2, "inherited-practice", "open-system")))
    aspect = Aspect("trust", "Trust-related exposure and corruption")
    def snapshot(position):
        return Snapshot(history, position, (aspect,), (("trust", finding(S.REFUTED)),),
                        (("trust", finding(S.REFUTED)),))
    shielding = ShieldingIntervention("shield", "inherited-practice", 1,
        Comparison(snapshot(0), snapshot(2), finding()), occurred=finding())
    def inventory(key, state):
        candidate = AccessWitness(history, key, "course", "Specified course",
                                  means=finding(state), constraints_satisfied=finding())
        return AccessInventory(history, key, "Courses", (candidate,), finding())
    opportunities = OpportunityComparison(inventory("before", S.SUPPORTED),
                                           inventory("after", S.REFUTED), finding())
    return ShieldingOpportunityLink(shielding, opportunities, "practical", finding())


def test_observed_restriction_is_not_causal_evidence():
    report = shielding_opportunity_report(link())
    assert report["restriction_from_comparison"] == "SUPPORTED"
    assert report["caused_restriction_from_comparison"] == "UNKNOWN"
    assert report["shielding"]["opportunity_restricted"]["state"] == "UNKNOWN"


def test_separate_contribution_can_support_causal_assessment():
    source = link()
    source = replace(source, intervention=replace(source.intervention,
                                                  restriction_contribution=finding()))
    assert shielding_opportunity_report(source)["caused_restriction_from_comparison"] == "SUPPORTED"


def test_opposed_supplied_finding_is_preserved_and_blocks_unqualified_support():
    source = link()
    source = replace(source, intervention=replace(source.intervention,
        opportunity_restricted=finding(S.REFUTED), restriction_contribution=finding()))
    report = shielding_opportunity_report(source)
    assert report["restriction_consistency"] == "DISAGREEMENT"
    assert report["caused_restriction_from_comparison"] == "CONFLICTED"
    assert report["shielding"]["opportunity_restricted"]["state"] == "REFUTED"


@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_correspondence_is_not_inferred_from_coordinates(state):
    report = shielding_opportunity_report(replace(link(), correspondence=finding(state)))
    assert report["restriction_from_comparison"] == (
        "CONFLICTED" if state is S.CONFLICTED else "UNKNOWN")


def test_reversed_opportunity_coordinates_rejected():
    source = link()
    with pytest.raises(ValueError, match="position"):
        replace(source, opportunities=replace(source.opportunities,
            left=source.opportunities.right, right=source.opportunities.left))


def test_different_history_rejected():
    source = link()
    comparison = source.intervention.comparison
    history = replace(comparison.left.history, scope="other interval")
    shielding = replace(source.intervention, comparison=replace(comparison,
        left=replace(comparison.left, history=history), right=replace(comparison.right, history=history)))
    with pytest.raises(ValueError, match="history"):
        replace(source, intervention=shielding)


def test_invalid_axis_rejected():
    with pytest.raises(ValueError, match="axis"):
        replace(link(), axis="net-benefit")


def test_incomplete_coverage_cannot_supply_restriction():
    source = link()
    comparison = replace(source.opportunities,
                         right=replace(source.opportunities.right, coverage_complete=Evidence()))
    report = shielding_opportunity_report(replace(source, opportunities=comparison))
    assert report["restriction_from_comparison"] == "UNKNOWN"
