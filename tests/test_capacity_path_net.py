"""A named formative-capacity contrast needs its own source and transfer gates."""

import importlib.util
from dataclasses import replace
from pathlib import Path

import pytest

from hyperethics.capacity_outcome import FormativeCapacityObservation
from hyperethics.formation import Evidence, EvidenceState
from hyperethics.net_formation import (
    CapacityPathComponent,
    ComponentDirection,
    ComponentRelation,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState
R = ComponentRelation
D = ComponentDirection


def ev(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:capacity-path",))


def paired():
    path = Path(__file__).with_name("test_historical_path_net.py")
    spec = importlib.util.spec_from_file_location("historical_path_fixture", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    frame, _, historical = module.paired()
    effect = replace(
        historical.effect, key="named-capacity",
        meaning="Ability to pursue a named course under stated conditions",
        direction=D.HIGHER_PREFERRED, relation=R.LEFT_LESS,
    )
    historical = replace(historical, effect=effect)
    left = FormativeCapacityObservation(
        frame.left.history, "course-pursuit", "Can pursue the named course",
        "Specified resources and refusal conditions", 1, False,
        "synthetic:capacity:left",
    )
    right = FormativeCapacityObservation(
        frame.right.history, "course-pursuit", "Can pursue the named course",
        "Specified resources and refusal conditions", 1, True,
        "synthetic:capacity:right",
    )
    component = CapacityPathComponent(
        historical, left, right,
        left_measurement=ev(), right_measurement=ev(), outcome_alignment=ev(),
        temporal_alignment=ev(), transportability=ev(),
        effect_correspondence=ev(), path_capacity_contribution=ev(),
    )
    return frame, component


def report(component, *, coverage=Evidence(), monotonicity=Evidence()):
    return net_comparison_report(NetComparison(
        component.frame, (component,), coverage, monotonicity))


def test_matched_capacity_can_conditionally_inform_one_historical_component():
    frame, component = paired()
    result = report(component)
    capacity = result["components"][0]
    assert capacity["raw_capacity_relation"] == "LEFT_LESS"
    assert capacity["source_report"]["comparable_joint_facet_difference"] == "PRESENT"
    assert capacity["oriented_relation"] == "RIGHT"
    assert result["listed_component_relation"] == "RIGHT_NO_WORSE"
    assert result["whole_scope_relation"] == "UNKNOWN"
    assert result["cases"]["left"]["harm"] == result["cases"]["right"]["harm"] == (
        "SUPPORTED")
    assert result["relative_culpability"] == result["strict_net_benefit"] == "UNKNOWN"
    assert component.frame == frame


def test_reversed_capacity_difference_reverses_only_declared_component_order():
    _, component = paired()
    effect = replace(component.historical.effect, relation=R.LEFT_MORE)
    component = replace(
        component, historical=replace(component.historical, effect=effect),
        left=replace(component.left, present=True),
        right=replace(component.right, present=False),
    )
    result = report(component)
    assert result["components"][0]["raw_capacity_relation"] == "LEFT_MORE"
    assert result["components"][0]["oriented_relation"] == "LEFT"
    assert result["listed_component_relation"] == "LEFT_NO_WORSE"
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_unknown_preference_keeps_matched_capacity_difference_descriptive():
    _, component = paired()
    effect = replace(component.historical.effect, direction_basis=Evidence())
    result = report(replace(component, historical=replace(
        component.historical, effect=effect)))
    assert result["components"][0]["raw_capacity_relation"] == "LEFT_LESS"
    assert result["components"][0]["oriented_relation"] == "UNKNOWN"
    assert result["supplied_difference_witness_components"] == ["named-capacity"]
    assert result["whole_scope_relation"] == "UNKNOWN"


@pytest.mark.parametrize("field", (
    "left_measurement", "right_measurement", "outcome_alignment",
    "temporal_alignment", "transportability", "effect_correspondence",
))
def test_missing_outcome_or_transfer_gate_blocks_capacity_use(field):
    _, component = paired()
    result = report(replace(component, **{field: Evidence()}))
    capacity = result["components"][0]
    assert capacity["raw_capacity_relation"] == "LEFT_LESS"
    assert capacity["oriented_relation"] == "UNKNOWN"
    assert field in capacity["unmet_capacity_gates"]
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_capacity_observed_but_path_cause_unknown_stays_out_of_order():
    _, component = paired()
    historical = replace(component.historical, causal_contribution=Evidence())
    result = report(replace(component, historical=historical))
    assert result["components"][0]["raw_capacity_relation"] == "LEFT_LESS"
    assert result["components"][0]["oriented_relation"] == "UNKNOWN"
    assert result["supplied_difference_witness_components"] == []


def test_generic_historical_cause_cannot_supply_named_capacity_cause():
    _, component = paired()
    result = report(replace(component, path_capacity_contribution=Evidence()))
    assert component.historical.causal_contribution.state is S.SUPPORTED
    assert result["components"][0]["oriented_relation"] == "UNKNOWN"
    assert "path_capacity_contribution" in result["components"][0][
        "unmet_capacity_gates"]


@pytest.mark.parametrize("field, state, expected", (
    ("outcome_alignment", S.REFUTED, "NOT_COMPARABLE"),
    ("transportability", S.CONFLICTED, "CONFLICTED"),
))
def test_refuted_or_conflicted_transfer_remains_visible(field, state, expected):
    _, component = paired()
    result = report(replace(component, **{field: ev(state)}))
    assert result["components"][0]["oriented_relation"] == expected
    assert result["listed_component_relation"] == expected
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_observed_capacity_opposes_claimed_component_relation():
    _, component = paired()
    effect = replace(component.historical.effect, relation=R.LEFT_MORE)
    historical = replace(component.historical, effect=effect)
    result = report(replace(component, historical=historical))
    assert result["components"][0]["raw_capacity_relation"] == "LEFT_LESS"
    assert result["components"][0]["oriented_relation"] == "CONFLICTED"


def test_unknown_ethic_direction_does_not_hide_capacity_relation_disagreement():
    _, component = paired()
    effect = replace(component.historical.effect, relation=R.LEFT_MORE,
                     direction_basis=Evidence())
    historical = replace(component.historical, effect=effect)
    result = report(replace(component, historical=historical))
    assert result["components"][0]["raw_capacity_relation"] == "LEFT_LESS"
    assert result["components"][0]["oriented_relation"] == "CONFLICTED"
    assert result["whole_scope_relation"] == "UNKNOWN"


def test_equal_named_capacity_does_not_support_declared_difference():
    _, component = paired()
    result = report(replace(component, left=replace(component.left, present=True)))
    assert result["components"][0]["raw_capacity_relation"] == "EQUAL"
    assert result["components"][0]["oriented_relation"] == "CONFLICTED"


def test_changed_history_key_or_early_observation_is_rejected():
    _, component = paired()
    with pytest.raises(ValueError, match="histories"):
        replace(component, right=replace(component.right, history=component.left.history))
    with pytest.raises(ValueError, match="capacity key"):
        replace(component, right=replace(component.right, key="different"))
    with pytest.raises(ValueError, match="follow"):
        replace(component.left, position=0)
    with pytest.raises(TypeError, match="Boolean"):
        replace(component.left, present=1)
