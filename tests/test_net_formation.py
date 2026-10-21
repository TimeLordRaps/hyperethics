"""Net comparison must expose all extra premises and reject evidence transfer."""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Evidence, EvidenceState, History
from hyperethics.formative_case import FormativeCase
from hyperethics.net_formation import (
    ComparisonFrame,
    ComponentComparison,
    ComponentDirection,
    ComponentRelation,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState
R = ComponentRelation
D = ComponentDirection


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:net-formation",))


def frame():
    history = History(canonical_model(), "self-modeling-mind", "left interval")
    left = FormativeCase(history, Conduct("act", 1))
    right = FormativeCase(replace(history, scope="right interval"), Conduct("act", 1))
    return ComparisonFrame(left, right, "Formative conditions during declared intervals")


def comparison(relations=(R.LEFT_MORE,), **changes):
    pair = frame()
    components = tuple(ComponentComparison(pair, str(i), f"Declared dimension {i}",
                       D.HIGHER_PREFERRED, relation, evidence(), evidence())
                       for i, relation in enumerate(relations))
    return replace(NetComparison(pair, components, evidence(), evidence()), **changes)


def test_strict_component_gain_only_yields_weak_net_dominance():
    report = net_comparison_report(comparison())
    assert report["whole_scope_relation"] == "LEFT_NO_WORSE"
    assert report["strict_net_benefit"] == "UNKNOWN"
    assert report["relative_culpability"] == "UNKNOWN"


def test_crossing_is_not_a_tie_or_a_score():
    report = net_comparison_report(comparison((R.LEFT_MORE, R.LEFT_LESS)))
    assert report["whole_scope_relation"] == "CROSSING"
    assert report["cardinal_net_difference"] == "UNKNOWN"


def test_decisive_crossing_survives_unknown_order_with_supported_premises():
    result = net_comparison_report(comparison((R.LEFT_MORE, R.LEFT_LESS, R.UNKNOWN)))
    assert result["whole_scope_relation"] == "CROSSING"
    assert result["crossing_witness_components"] == ["0", "1"]


def test_missing_interpretation_retains_witness_without_promoting_whole_relation():
    item = comparison((R.LEFT_MORE, R.LEFT_LESS, R.UNKNOWN))
    unknown = replace(item.components[2], comparison_basis=Evidence())
    result = net_comparison_report(replace(item, components=item.components[:2] + (unknown,)))
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["crossing_witness_components"] == ["0", "1"]


def test_descriptive_difference_survives_unknown_preference_and_other_missing_evidence():
    item = comparison((R.LEFT_MORE, R.UNKNOWN))
    changed_direction = replace(item.components[0], direction_basis=Evidence())
    result = net_comparison_report(replace(item, components=(changed_direction, item.components[1])))
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["supplied_difference_witness_components"] == ["0"]
    assert result["strict_net_benefit"] == "UNKNOWN"


def test_unsupported_component_comparison_cannot_be_a_difference_witness():
    item = comparison((R.LEFT_MORE, R.EQUAL))
    unsupported = replace(item.components[0], comparison_basis=Evidence())
    result = net_comparison_report(replace(item, components=(unsupported, item.components[1])))
    assert result["supplied_difference_witness_components"] == []
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_completion_oracle_for_all_three_component_order_profiles():
    concrete = (R.LEFT_LESS, R.EQUAL, R.LEFT_MORE, R.CROSSING)
    def classify(values):
        left_le_right = all(v in (R.LEFT_LESS, R.EQUAL) for v in values)
        right_le_left = all(v in (R.LEFT_MORE, R.EQUAL) for v in values)
        if left_le_right and right_le_left:
            return "COMPONENTWISE_EQUAL"
        if left_le_right:
            return "RIGHT_NO_WORSE"
        if right_le_left:
            return "LEFT_NO_WORSE"
        return "CROSSING"
    for profile in product((*concrete, R.UNKNOWN), repeat=3):
        outcomes = {classify(p) for p in product(*(concrete if v is R.UNKNOWN else (v,)
                                                  for v in profile))}
        expected = next(iter(outcomes)) if len(outcomes) == 1 else "UNKNOWN"
        assert net_comparison_report(comparison(profile))["listed_component_relation"] == expected, profile


@pytest.mark.parametrize("relation,expected", [(R.CONFLICTED,"CONFLICTED"),
                                               (R.NOT_COMPARABLE,"NOT_COMPARABLE")])
def test_invalid_component_still_blocks_crossing_promotion(relation, expected):
    result = net_comparison_report(comparison((R.LEFT_MORE, R.LEFT_LESS, relation)))
    assert result["whole_scope_relation"] == expected
    assert result["crossing_witness_components"] == ["0", "1"]


@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_missing_coverage_blocks_whole_scope_promotion(state):
    report = net_comparison_report(comparison(coverage=evidence(state)))
    assert report["listed_component_relation"] == "LEFT_NO_WORSE"
    assert report["whole_scope_relation"] == ("CONFLICTED" if state is S.CONFLICTED else "UNKNOWN")


def test_lower_preferred_reverses_component_direction_only_with_justification():
    original = comparison()
    component = replace(original.components[0], direction=D.LOWER_PREFERRED)
    report = net_comparison_report(replace(original, components=(component,)))
    assert report["listed_component_relation"] == "RIGHT_NO_WORSE"
    component = replace(component, direction_basis=Evidence())
    assert net_comparison_report(replace(original, components=(component,)))[
        "listed_component_relation"] == "UNKNOWN"


@pytest.mark.parametrize("relation,expected", ((R.EQUAL, "COMPONENTWISE_EQUAL"),
    (R.UNKNOWN, "UNKNOWN"), (R.CONFLICTED, "CONFLICTED"), (R.CROSSING, "CROSSING")))
def test_comparison_states_remain_distinct(relation, expected):
    assert net_comparison_report(comparison((relation,)))["listed_component_relation"] == expected


def test_refuted_comparison_does_not_supply_opposite_order():
    original = comparison()
    component = replace(original.components[0], comparison_basis=evidence(S.REFUTED))
    assert net_comparison_report(replace(original, components=(component,)))[
        "listed_component_relation"] == "UNKNOWN"


def test_changed_cases_invalidate_component_reuse():
    original = comparison()
    changed_frame = replace(original.frame, scope="Other comparison purpose")
    with pytest.raises(ValueError, match="different frame"):
        replace(original, frame=changed_frame)


def test_duplicate_keys_or_meanings_rejected():
    original = comparison()
    with pytest.raises(ValueError, match="duplicate"):
        replace(original, components=original.components * 2)
    with pytest.raises(ValueError, match="duplicate"):
        replace(original, components=original.components + (replace(original.components[0], key="alias"),))


def test_empty_components_cannot_establish_equality():
    with pytest.raises(ValueError, match="nonempty"):
        comparison(())


def test_evidence_state_is_not_a_component_magnitude():
    with pytest.raises(TypeError, match="ComponentRelation"):
        replace(comparison().components[0], relation=S.SUPPORTED)


def test_monotonicity_must_be_explicit():
    report = net_comparison_report(comparison(monotonicity=Evidence()))
    assert report["listed_component_relation"] == "LEFT_NO_WORSE"
    assert report["whole_scope_relation"] == "UNKNOWN"
