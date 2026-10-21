"""Finite countermodels for what component directions can and cannot establish."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).resolve().parents[1] / "scripts/net_formation_countermodels.py"
    spec = importlib.util.spec_from_file_location("net_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_exhaustive_three_binary_component_domain():
    result = experiment()
    assert result["profiles"] == 8
    assert result["candidate_valuations"] == 256
    assert result["monotone_valuations"] == 20
    assert result["ordered_pairs_checked"] == 64
    assert result["robust_order_mismatches"] == []


def test_crossing_profiles_allow_opposite_monotone_rankings():
    result = experiment()
    assert result["crossing_example"]["left"] == [1, 0, 0]
    assert result["crossing_example"]["right"] == [0, 1, 0]
    assert result["crossing_example"]["left_preferred_witness"] is not None
    assert result["crossing_example"]["right_preferred_witness"] is not None


def test_strict_component_improvement_does_not_force_strict_value_improvement():
    result = experiment()
    assert result["strictness_counterexample"]["lower"] == [0, 0, 0]
    assert result["strictness_counterexample"]["upper"] == [1, 0, 0]
    assert result["strictness_counterexample"]["tie_witness"] == [0] * 8


def test_same_component_count_does_not_establish_indifference():
    result = experiment()
    assert result["crossing_example"]["equal_counts"] is True
    assert result["crossing_example"]["universally_indifferent"] is False
