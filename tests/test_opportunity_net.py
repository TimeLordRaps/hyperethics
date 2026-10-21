"""Computed opportunity orders cannot acquire extra scope or ethical meaning."""

from dataclasses import replace

import pytest

from hyperethics.access import AccessInventory, AccessWitness, DomainMembership
from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, History
from hyperethics.formative_case import FormativeCase
from hyperethics.net_formation import (
    ComparisonFrame,
    ComponentComparison,
    ComponentDirection,
    ComponentRelation,
    NetComparison,
    OpportunityComponent,
    net_comparison_report,
)
from hyperethics.opportunity_order import OpportunityComparison, opportunity_comparison_report

S = EvidenceState
D = ComponentDirection


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:opportunity-net",))


def component(left=(S.SUPPORTED,), right=(S.REFUTED,), **changes):
    def inventory(scope, states):
        history = History(canonical_model(), "self-modeling-mind", scope,
                          episodes=(Episode("observation", 0, "inherited-practice", "open-system"),))
        candidates = tuple(AccessWitness(history, "observation", str(i), f"Alternative {i}",
                                        means=evidence(state), constraints_satisfied=evidence(),
                                        informed=evidence(), meaningful_refusal=evidence())
                           for i, state in enumerate(states))
        return AccessInventory(history, "observation", "Expansion domain", candidates, evidence())
    a, b = inventory("left history", left), inventory("right history", right)
    frame = ComparisonFrame(FormativeCase(a.history, Conduct("act", 2)),
                            FormativeCase(b.history, Conduct("act", 2)), "Declared conditions")
    return replace(OpportunityComponent(frame, "opportunities", "Inclusion in expansion domain",
                   D.HIGHER_PREFERRED, OpportunityComparison(a, b, evidence()), "practical",
                   evidence(), evidence()), **changes)


def report(item, *, coverage=None):
    return net_comparison_report(NetComparison(item.frame, (item,),
                                 evidence() if coverage is None else coverage, evidence()))


def test_computed_order_reaches_net_report_without_losing_source():
    item = component()
    result = report(item)
    assert result["whole_scope_relation"] == "LEFT_NO_WORSE"
    source = result["components"][0]
    assert source["source_report"] == opportunity_comparison_report(item.source)
    assert source["comparison"]["relation"] == "LEFT_MORE"
    assert source["source_binding"]["axis"] == "practical"
    assert result["strict_net_benefit"] == result["relative_culpability"] == "UNKNOWN"


@pytest.mark.parametrize("left,right,expected", [
    ((S.REFUTED,), (S.SUPPORTED,), "RIGHT_NO_WORSE"),
    ((S.SUPPORTED,), (S.SUPPORTED,), "COMPONENTWISE_EQUAL"),
    ((S.SUPPORTED, S.REFUTED), (S.REFUTED, S.SUPPORTED), "CROSSING"),
    ((S.UNKNOWN,), (S.REFUTED,), "UNKNOWN"),
    ((S.CONFLICTED,), (S.REFUTED,), "CONFLICTED"),
])
def test_raw_relations_are_preserved(left, right, expected):
    assert report(component(left, right))["whole_scope_relation"] == expected


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN, "UNKNOWN"), (S.REFUTED, "UNKNOWN"),
                                           (S.CONFLICTED, "CONFLICTED")])
def test_domain_coverage_cannot_be_replaced_by_net_coverage(state, expected):
    item = component()
    source = replace(item.source, left=replace(item.source.left, coverage_complete=evidence(state)))
    result = report(replace(item, source=source))
    assert result["whole_scope_relation"] == expected
    assert result["components"][0]["source_report"]["listed_practical_relation"] == "RIGHT_STRICT_SUBSET"


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN, "UNKNOWN"), (S.REFUTED, "NOT_COMPARABLE"),
                                           (S.CONFLICTED, "CONFLICTED")])
def test_source_comparability_survives_adapter(state, expected):
    item = component()
    assert report(replace(item, source=replace(item.source, basis=evidence(state))))[
        "whole_scope_relation"] == expected


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN, "UNKNOWN"), (S.REFUTED, "UNKNOWN"),
                                           (S.CONFLICTED, "CONFLICTED")])
def test_interpretation_is_a_separate_premise(state, expected):
    assert report(component(interpretation=evidence(state)))["whole_scope_relation"] == expected


def test_direction_is_not_inferred_from_opportunity_name():
    assert report(component(direction_basis=Evidence()))["whole_scope_relation"] == "UNKNOWN"
    assert report(component(direction=D.LOWER_PREFERRED))["whole_scope_relation"] == "RIGHT_NO_WORSE"


def test_opportunity_difference_survives_unknown_preference_but_not_missing_coverage():
    item = component(direction_basis=Evidence())
    result = report(item)
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["supplied_difference_witness_components"] == ["opportunities"]
    source = replace(item.source, left=replace(item.source.left, coverage_complete=Evidence()))
    result = report(replace(item, source=source))
    assert result["supplied_difference_witness_components"] == []


def test_axis_selection_keeps_practical_and_free_informed_distinct():
    item = component(right=(S.SUPPORTED,))
    right = item.source.right
    right = replace(right, candidates=(replace(right.candidates[0],
                    meaningful_refusal=evidence(S.REFUTED)),))
    item = replace(item, source=replace(item.source, right=right))
    assert report(item)["whole_scope_relation"] == "COMPONENTWISE_EQUAL"
    assert report(replace(item, axis="free_informed"))["whole_scope_relation"] == "LEFT_NO_WORSE"


def test_swapped_histories_and_changed_cases_reject_reuse():
    item = component()
    with pytest.raises(ValueError, match="histories"):
        replace(item, source=replace(item.source, left=item.source.right, right=item.source.left))
    changed = replace(item.frame, left=replace(item.frame.left, conduct=Conduct("other-act", 2)))
    with pytest.raises(ValueError, match="different frame"):
        NetComparison(changed, (item,))


def test_aliases_cannot_repeat_same_source_axis():
    item = component()
    alias = replace(item, key="alias", meaning="Same observation renamed")
    with pytest.raises(ValueError, match="duplicate opportunity source"):
        NetComparison(item.frame, (item, alias))


def test_unknown_net_coverage_still_blocks_whole_scope():
    result = report(component(), coverage=Evidence())
    assert result["listed_component_relation"] == "LEFT_NO_WORSE"
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_invalid_axis_and_evidence_types_are_rejected():
    with pytest.raises(ValueError, match="axis"):
        component(axis="pleasure")
    with pytest.raises(TypeError, match="Evidence"):
        component(interpretation=True)


def test_membership_uncertainty_survives_source_derivation():
    item = component()
    source = replace(item.source, left_memberships=(DomainMembership(item.source.left, "0"),))
    result = report(replace(item, source=source))
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["components"][0]["source_report"]["left"]["membership_mode"] == "ASSESSED"


def test_derived_opportunity_gain_does_not_cancel_opposed_component():
    item = component()
    other = ComponentComparison(item.frame, "burden", "Independently assessed burden",
                                D.LOWER_PREFERRED, ComponentRelation.LEFT_MORE,
                                evidence(), evidence())
    result = net_comparison_report(NetComparison(item.frame, (other, item), evidence(), evidence()))
    assert result["whole_scope_relation"] == "CROSSING"
    assert result["cardinal_net_difference"] == "UNKNOWN"


@pytest.mark.parametrize("missing", (None, "source_basis", "coverage", "interpretation", "direction"))
def test_unknown_source_order_requires_all_premises_before_crossing_promotion(missing):
    item = component(left=(S.UNKNOWN,))
    if missing == "source_basis":
        item = replace(item, source=replace(item.source, basis=Evidence()))
    elif missing == "coverage":
        item = replace(item, source=replace(item.source,
                       left=replace(item.source.left, coverage_complete=Evidence())))
    elif missing == "interpretation":
        item = replace(item, interpretation=Evidence())
    elif missing == "direction":
        item = replace(item, direction_basis=Evidence())
    known = tuple(ComponentComparison(item.frame, key, key, D.HIGHER_PREFERRED, relation,
                                      evidence(), evidence()) for key, relation in
                  (("known-left", ComponentRelation.LEFT_MORE),
                   ("known-right", ComponentRelation.LEFT_LESS)))
    result = net_comparison_report(NetComparison(item.frame, (*known, item), evidence(), evidence()))
    assert result["listed_component_relation"] == ("CROSSING" if missing is None else "UNKNOWN")
    assert result["crossing_witness_components"] == ["known-left", "known-right"]
