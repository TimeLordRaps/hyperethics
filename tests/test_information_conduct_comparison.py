"""Two conditional formative paths do not settle net impact or relative blame."""

import importlib.util
from dataclasses import replace
from pathlib import Path

import pytest

from hyperethics.formation import Evidence, EvidenceState
from hyperethics.net_formation import (
    ComparisonFrame,
    ComponentComparison,
    ComponentDirection,
    ComponentRelation,
    NetComparison,
    net_comparison_report,
)

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:information-conduct-comparison",))


def _individual_case(*, scope, retained=False):
    path = Path(__file__).with_name("test_information_conduct.py")
    spec = importlib.util.spec_from_file_location("individual_information_case", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.case(scope=scope, retained=retained, joint=S.SUPPORTED)


def paired(*, retained_left=False, covered=False):
    left = _individual_case(scope="left bounded formation", retained=retained_left)
    right = _individual_case(scope="right bounded formation")
    frame = ComparisonFrame(left.profile.case, right.profile.case,
                            "Two declared bounded formative histories")
    components = (
        ComponentComparison(frame, "ability-record", "Named ability under stated conditions",
                            ComponentDirection.HIGHER_PREFERRED, ComponentRelation.LEFT_MORE,
                            evidence(), evidence()),
        ComponentComparison(frame, "same-ability-again",
                            "Second label for the stipulated ability outcome",
                            ComponentDirection.HIGHER_PREFERRED, ComponentRelation.LEFT_MORE,
                            evidence(), evidence()),
    )
    net = NetComparison(frame, components, evidence() if covered else Evidence(), evidence())
    return left, right, net


def test_existing_component_report_does_not_bind_information_paths_or_count_effects():
    """Characterize the current component contract before adding a case join."""
    left, right, net = paired()
    raw = net_comparison_report(net)
    assert left.profile.case == net.frame.left and right.profile.case == net.frame.right
    assert raw["supplied_difference_witness_components"] == [
        "ability-record", "same-ability-again"]
    assert raw["listed_component_relation"] == "LEFT_NO_WORSE"
    assert raw["whole_scope_relation"] == "UNKNOWN"
    assert raw["cases"]["equal_harm"] == raw["relative_culpability"] == "UNKNOWN"
    assert "information" not in raw
    assert any("witness count is not benefit magnitude" in item for item in raw["limitations"])


def test_exact_join_keeps_two_supported_paths_and_unknown_net_separate():
    from hyperethics.information_conduct import (
        InformationConductComparison,
        information_conduct_comparison_report,
    )

    left, right, net = paired()
    report = information_conduct_comparison_report(
        InformationConductComparison(left, right, net))
    assert report["left"]["withholding_shaped_wrongdoing"] == "SUPPORTED"
    assert report["right"]["withholding_shaped_wrongdoing"] == "SUPPORTED"
    assert report["left"]["harm"] == report["right"]["harm"] == "SUPPORTED"
    assert report["declared_net"]["whole_scope_relation"] == "UNKNOWN"
    assert report["distinct_effects_from_witnesses"] == "UNKNOWN"
    assert report["net_components_from_information_paths"] == "UNKNOWN"
    assert report["equal_harm"] == report["relative_culpability"] == "UNKNOWN"
    assert report["actual_lifetime_net"] == "UNKNOWN"


def test_supported_declared_weak_order_does_not_become_strict_lifetime_benefit():
    from hyperethics.information_conduct import (
        InformationConductComparison,
        information_conduct_comparison_report,
    )

    left, right, net = paired(covered=True)
    report = information_conduct_comparison_report(
        InformationConductComparison(left, right, net))
    assert report["declared_net"]["whole_scope_relation"] == "LEFT_NO_WORSE"
    assert report["declared_net"]["strict_net_benefit"] == "UNKNOWN"
    assert report["distinct_effects_from_witnesses"] == "UNKNOWN"
    assert report["actual_lifetime_net"] == report["relative_culpability"] == "UNKNOWN"


def test_swapped_or_foreign_net_frame_cannot_be_reused():
    from hyperethics.information_conduct import InformationConductComparison

    left, right, net = paired()
    with pytest.raises(ValueError, match="exact left and right"):
        InformationConductComparison(right, left, net)
    other_left = _individual_case(scope="foreign left interval")
    foreign_frame = ComparisonFrame(other_left.profile.case, right.profile.case,
                                    net.frame.scope)
    foreign_components = tuple(replace(item, frame=foreign_frame)
                               for item in net.components)
    foreign_net = replace(net, frame=foreign_frame, components=foreign_components)
    with pytest.raises(ValueError, match="exact left and right"):
        InformationConductComparison(left, right, foreign_net)


def test_retained_claim_changes_the_named_path_without_erasing_harm():
    from hyperethics.information_conduct import (
        InformationConductComparison,
        information_conduct_comparison_report,
    )

    left, right, net = paired(retained_left=True)
    report = information_conduct_comparison_report(
        InformationConductComparison(left, right, net))
    assert report["left"]["withholding_shaped_wrongdoing"] == "REFUTED"
    assert report["right"]["withholding_shaped_wrongdoing"] == "SUPPORTED"
    assert report["left"]["harm"] == report["right"]["harm"] == "SUPPORTED"
    assert report["declared_net"]["whole_scope_relation"] == "UNKNOWN"
    assert report["relative_culpability"] == "UNKNOWN"
