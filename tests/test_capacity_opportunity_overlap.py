"""Two scoped differences cannot identify how many formative effects occurred."""

import importlib.util
from dataclasses import replace
from pathlib import Path

from hyperethics.access import AccessInventory, AccessWitness
from hyperethics.formation import Evidence, EvidenceState
from hyperethics.net_formation import (
    ComponentDirection,
    NetComparison,
    OpportunityComponent,
    net_comparison_report,
)
from hyperethics.opportunity_order import OpportunityComparison


def finding(state=EvidenceState.SUPPORTED):
    return Evidence(state, ("synthetic:cross-component-overlap",))


def pair(*, opportunity_favors_right=True):
    path = Path(__file__).with_name("test_capacity_path_net.py")
    spec = importlib.util.spec_from_file_location("capacity_path_fixture", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    frame, capacity = module.paired()

    def inventory(history, has_access):
        witness = AccessWitness(
            history, "formation", "named-course", "Pursuing the named course",
            means=finding() if has_access else finding(EvidenceState.REFUTED),
            constraints_satisfied=finding(), informed=finding(),
            meaningful_refusal=finding(),
        )
        return AccessInventory(
            history, "formation", "Named-course practical options", (witness,),
            coverage_complete=finding(),
        )

    left = inventory(frame.left.history, not opportunity_favors_right)
    right = inventory(frame.right.history, opportunity_favors_right)
    opportunity = OpportunityComponent(
        frame, "named-opportunity", "Practical access to the named course",
        ComponentDirection.HIGHER_PREFERRED,
        OpportunityComparison(left, right, finding()), "practical",
        interpretation=finding(), direction_basis=finding(),
    )
    return frame, capacity, opportunity


def test_capacity_and_opportunity_keys_do_not_establish_two_effects():
    frame, capacity, opportunity = pair()
    report = net_comparison_report(NetComparison(frame, (capacity, opportunity)))
    assert report["supplied_difference_witness_components"] == [
        "named-capacity", "named-opportunity",
    ]
    assert [part["oriented_relation"] for part in report["components"]] == [
        "RIGHT", "RIGHT",
    ]
    assert report["listed_component_relation"] == "RIGHT_NO_WORSE"
    assert report["whole_scope_relation"] == "UNKNOWN"
    assert report["strict_net_benefit"] == report["cardinal_net_difference"] == "UNKNOWN"
    assert report["relative_culpability"] == "UNKNOWN"
    assert any("witness count is not benefit magnitude" in item for item in report["limitations"])


def test_opportunity_difference_cannot_supply_missing_capacity_transport():
    frame, capacity, opportunity = pair()
    capacity = replace(capacity, transportability=Evidence())
    report = net_comparison_report(NetComparison(frame, (capacity, opportunity)))
    assert report["supplied_difference_witness_components"] == ["named-opportunity"]
    assert report["listed_component_relation"] == "UNKNOWN"
    assert report["whole_scope_relation"] == "UNKNOWN"


def test_opposed_components_are_crossing_without_an_overlap_verdict():
    frame, capacity, opportunity = pair(opportunity_favors_right=False)
    report = net_comparison_report(NetComparison(frame, (capacity, opportunity)))
    assert report["crossing_witness_components"] == [
        "named-capacity", "named-opportunity",
    ]
    assert report["listed_component_relation"] == "CROSSING"
    assert report["whole_scope_relation"] == "UNKNOWN"
    assert report["strict_net_benefit"] == report["relative_culpability"] == "UNKNOWN"
