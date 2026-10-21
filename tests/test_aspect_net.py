"""Aspect observations must not become lifetime innocence or causal credit."""

from dataclasses import replace

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Evidence, EvidenceState, History, assess_history
from hyperethics.formation_order import Aspect, Comparison, Snapshot
from hyperethics.formative_case import FormativeCase
from hyperethics.net_formation import (
    AspectComponent,
    ComparisonFrame,
    ComponentDirection,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState
D = ComponentDirection


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:aspect-net",))


def component(left=(S.REFUTED,), right=(S.SUPPORTED,), **changes):
    aspects = tuple(Aspect(str(i), f"Declared aspect {i}") for i in range(len(left)))
    def snapshot(scope, states):
        history = History(canonical_model(), "self-modeling-mind", scope,
                          baseline_uncorrupted=evidence(S.REFUTED), coverage_complete=evidence())
        return Snapshot(history, 1, aspects,
                        tuple((a.key, evidence(s)) for a, s in zip(aspects, states)),
                        tuple((a.key, evidence(S.REFUTED)) for a in aspects))
    a, b = snapshot("left history", left), snapshot("right history", right)
    frame = ComparisonFrame(FormativeCase(a.history, Conduct("act", 2)),
                            FormativeCase(b.history, Conduct("act", 2)), "Declared conditions")
    return replace(AspectComponent(frame, "corruption", "Current declared corruption aspects",
                   D.LOWER_PREFERRED, Comparison(a, b, evidence()), "corruption",
                   evidence(), evidence()), **changes)


def report(item):
    return net_comparison_report(NetComparison(item.frame, (item,), evidence(), evidence()))


def test_current_corruption_order_reaches_net_without_rewriting_history():
    item = component()
    result = report(item)
    assert result["whole_scope_relation"] == "LEFT_NO_WORSE"
    source = result["components"][0]
    assert source["comparison"]["relation"] == "LEFT_LESS"
    assert source["source_report"]["corruption"]["order"] == "LESS_AFFECTED"
    assert source["source_report"]["comparison"]["left"]["position"] == 1
    assert source["source_binding"]["axis"] == "corruption"
    assert assess_history(item.frame.left.history).innocence is S.REFUTED
    assert result["strict_net_benefit"] == result["relative_culpability"] == "UNKNOWN"


@pytest.mark.parametrize("left,right,expected", [
    ((S.SUPPORTED,), (S.REFUTED,), "RIGHT_NO_WORSE"),
    ((S.REFUTED,), (S.REFUTED,), "COMPONENTWISE_EQUAL"),
    ((S.SUPPORTED,S.REFUTED), (S.REFUTED,S.SUPPORTED), "CROSSING"),
    ((S.UNKNOWN,), (S.REFUTED,), "UNKNOWN"),
    ((S.CONFLICTED,), (S.REFUTED,), "CONFLICTED"),
])
def test_aspect_relations_keep_their_meaning(left, right, expected):
    assert report(component(left, right))["whole_scope_relation"] == expected


def test_reduced_exposure_does_not_supply_reduced_corruption():
    item = component(left=(S.SUPPORTED,))
    source = replace(item.source, right=replace(item.source.right,
                     exposure=(("0", evidence()),)))
    item = replace(item, source=source)
    assert report(item)["whole_scope_relation"] == "COMPONENTWISE_EQUAL"
    exposure = replace(item, key="exposure", meaning="Declared exposure aspects", axis="exposure")
    assert report(exposure)["whole_scope_relation"] == "LEFT_NO_WORSE"


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"),
    (S.REFUTED,"NOT_COMPARABLE"), (S.CONFLICTED,"CONFLICTED")])
def test_comparability_is_preserved(state, expected):
    item = component()
    assert report(replace(item, source=replace(item.source, basis=evidence(state))))[
        "whole_scope_relation"] == expected


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"),
    (S.REFUTED,"UNKNOWN"), (S.CONFLICTED,"CONFLICTED")])
def test_interpretation_cannot_be_inferred_from_axis_name(state, expected):
    assert report(component(interpretation=evidence(state)))["whole_scope_relation"] == expected


def test_preference_and_coverage_are_separate_premises():
    assert report(component(direction_basis=Evidence()))["whole_scope_relation"] == "UNKNOWN"
    assert report(component(direction=D.HIGHER_PREFERRED))["whole_scope_relation"] == "RIGHT_NO_WORSE"
    item = component()
    result = net_comparison_report(NetComparison(item.frame, (item,), Evidence(), evidence()))
    assert result["listed_component_relation"] == "LEFT_NO_WORSE"
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_aspect_difference_survives_unknown_preference_but_not_missing_comparability():
    item = component(direction_basis=Evidence())
    result = report(item)
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["supplied_difference_witness_components"] == ["corruption"]
    source = replace(item.source, basis=Evidence())
    result = report(replace(item, source=source))
    assert result["supplied_difference_witness_components"] == []


def test_swapped_histories_and_changed_frames_reject_reuse():
    item = component()
    with pytest.raises(ValueError, match="histories"):
        replace(item, source=replace(item.source, left=item.source.right, right=item.source.left))
    with pytest.raises(ValueError, match="different frame"):
        NetComparison(replace(item.frame, scope="Other scope"), (item,))


def test_duplicate_source_axis_alias_is_rejected():
    item = component()
    with pytest.raises(ValueError, match="duplicate aspect source"):
        NetComparison(item.frame, (item, replace(item, key="alias", meaning="Another label")))


def test_invalid_axis_and_source_are_rejected():
    with pytest.raises(ValueError, match="axis"):
        component(axis="innocence")
    with pytest.raises(TypeError, match="Comparison"):
        component(source=None)


def test_unknown_completions_remain_visible():
    result = report(component(left=(S.UNKNOWN,), right=(S.UNKNOWN,)))
    possibilities = result["components"][0]["source_report"]["corruption"]["possible"]
    assert set(possibilities) == {"EQUAL", "LESS_AFFECTED", "MORE_AFFECTED"}


@pytest.mark.parametrize("axis,expected", [("corruption", "CONFLICTED"),
                                           ("exposure", "COMPONENTWISE_EQUAL")])
def test_historical_preservation_conflict_is_visible_and_blocks_corruption_order(axis, expected):
    item = component(axis=axis)
    right = item.source.right
    history = replace(right.history, baseline_uncorrupted=evidence())
    assert assess_history(history).innocence is S.SUPPORTED
    source = replace(item.source, right=replace(right, history=history))
    frame = replace(item.frame, right=replace(item.frame.right, history=history))
    result = report(replace(item, source=source, frame=frame))
    assert result["components"][0]["source_report"]["right_history_consistency"] == "CONFLICTED"
    assert result["whole_scope_relation"] == expected
    assert result["supplied_difference_witness_components"] == []


def test_opportunity_gain_and_corruption_burden_do_not_cancel():
    from hyperethics.access import AccessInventory, AccessWitness
    from hyperethics.formation import Episode
    from hyperethics.net_formation import OpportunityComponent
    from hyperethics.opportunity_order import OpportunityComparison

    item = component(left=(S.SUPPORTED,), right=(S.REFUTED,))
    def with_episode(snapshot):
        history = replace(snapshot.history, episodes=(
            Episode("options", 0, "inherited-practice", "open-system"),))
        return replace(snapshot, history=history)
    source = replace(item.source, left=with_episode(item.source.left), right=with_episode(item.source.right))
    frame = replace(item.frame, left=replace(item.frame.left, history=source.left.history),
                    right=replace(item.frame.right, history=source.right.history))
    item = replace(item, frame=frame, source=source)
    def inventory(history, state):
        witness = AccessWitness(history, "options", "study", "Pursue study",
                                means=evidence(state), constraints_satisfied=evidence())
        return AccessInventory(history, "options", "Study access", (witness,), evidence())
    opportunities = OpportunityComparison(inventory(frame.left.history, S.SUPPORTED),
                                         inventory(frame.right.history, S.REFUTED), evidence())
    option = OpportunityComponent(frame, "options", "Study access by inclusion",
                                  D.HIGHER_PREFERRED, opportunities, "practical", evidence(), evidence())
    result = net_comparison_report(NetComparison(frame, (item, option), evidence(), evidence()))
    assert result["whole_scope_relation"] == "CROSSING"
    assert result["supplied_difference_witness_components"] == ["corruption", "options"]
    assert result["cardinal_net_difference"] == "UNKNOWN"
