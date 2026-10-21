"""Natural access/capacity pairs do not identify an outcome or causal route."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def experiment():
    path = ROOT / "scripts" / "capacity_opportunity_countermodels.py"
    spec = importlib.util.spec_from_file_location("capacity_opportunity_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_every_natural_history_agrees_across_three_mechanisms():
    model = experiment()
    for background in (False, True):
        traces = [model.run_model(kind, background=background) for kind in model.MODELS]
        assert traces == [
            {"background": background, "learning_access": background,
             "current_access": background, "capacity_flag": background},
        ] * 3


def test_two_separate_access_interventions_identify_different_formulas():
    model = experiment()
    after_learning = {
        kind: model.run_model(kind, background=True, current_access=False)["capacity_flag"]
        for kind in model.MODELS
    }
    during_learning = {
        kind: model.run_model(kind, background=True, learning_access=False)["capacity_flag"]
        for kind in model.MODELS
    }
    assert after_learning == {
        "current_access_proxy": False,
        "access_learned_capacity": True,
        "background_capacity": True,
    }
    assert during_learning == {
        "current_access_proxy": True,
        "access_learned_capacity": False,
        "background_capacity": True,
    }


def test_no_natural_effect_count_or_human_cause_is_inferred():
    result = experiment().run_experiment()
    assert result["natural_traces_identical"] is True
    assert result["effect_identity"] == "UNKNOWN"
    assert result["access_to_capacity_causation"] == "UNKNOWN"
    assert result["ethical_net"] == result["relative_culpability"] == "UNKNOWN"


def test_unrecognized_mechanism_and_nonboolean_intervention_are_rejected():
    model = experiment()
    with pytest.raises(ValueError, match="model"):
        model.run_model("unrecognized")
    with pytest.raises(TypeError, match="Boolean"):
        model.run_model("current_access_proxy", learning_access=1)
