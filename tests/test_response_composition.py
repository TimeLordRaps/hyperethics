"""Independent finite counterexamples to composing sufficient response routes."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / "scripts" / "responsibility_countermodels.py"
    spec = importlib.util.spec_from_file_location("composition_experiment", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_composition_experiment()


def test_all_support_and_selection_assignments_match_independent_set_oracle():
    result = experiment()
    rows = result["rows"]
    assert len(rows) == 64
    assert len({(tuple(r["supported"]), tuple(r["selected"])) for r in rows}) == 64
    for row in rows:
        supported, selected = set(row["supported"]), set(row["selected"])
        assert row["individually_supported"] == (selected <= supported)
        assert row["joint_resource_feasible"] == (selected != {"a", "b", "c"})
        assert row["passes_resource_screen"] == (selected <= supported and len(selected) <= 2)
        assert row["external_action_authorized"] is False
        assert row["joint_permission"] == "UNASSESSED"


def test_pairwise_feasibility_does_not_establish_whole_set_feasibility():
    rows = experiment()["rows"]
    supported = [r for r in rows if r["supported"] == ["a", "b", "c"]]
    pairs = [r for r in supported if len(r["selected"]) == 2]
    assert len(pairs) == 3 and all(r["passes_resource_screen"] for r in pairs)
    triple = next(r for r in supported if len(r["selected"]) == 3)
    assert triple["individually_supported"] and not triple["passes_resource_screen"]


def test_duplicate_target_does_not_create_additional_harm_or_complete_repair():
    example = experiment()["overlapping_targets"]
    assert example["proposal_target_occurrences"] == 3
    assert example["distinct_targets"] == ["loss-x", "loss-y"]
    assert example["duplicate_target"] == "loss-x"
    assert example["repair_completed"] == "UNASSESSED"
    assert example["harm_magnitude"] == "UNASSESSED"


def test_alternatives_are_retained_without_automatic_selection():
    result = experiment()
    assert result["selected_plan"] is None
    assert result["normative_validity"] == "UNASSESSED"
    assert result["all_supported_maximal_resource_subsets"] == [["a", "b"], ["a", "c"], ["b", "c"]]
