"""Conduct and formative capacity are not interchangeable outcomes."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def experiment():
    path = ROOT / "scripts" / "conduct_capacity_countermodels.py"
    spec = importlib.util.spec_from_file_location("conduct_capacity_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_natural_traces_and_total_action_contrasts_agree():
    run = experiment().run_model
    for trigger in (False, True):
        for action in (None, False, True):
            conduct = run("conduct_mediated", trigger=trigger, authority=action)
            capacity = run("capacity_mediated", trigger=trigger, authority=action)
            assert conduct == capacity


def test_controlled_access_restoration_separates_conduct_and_capacity():
    run = experiment().run_model
    conduct = run("conduct_mediated", forced_access_lost=False)
    capacity = run("capacity_mediated", forced_access_lost=False)
    assert conduct["authority_action"] == capacity["authority_action"] is True
    assert conduct["listed_access_lost"] == capacity["listed_access_lost"] is False
    assert conduct["wrongdoing"] is False
    assert conduct["capacity_constricted"] is True
    assert capacity["wrongdoing"] is True
    assert capacity["capacity_constricted"] is False
    result = experiment().run_experiment()
    assert result["natural_traces_identical"] is True
    assert result["total_action_traces_identical"] is True
    assert result["capacity_from_conduct_gate"] == "UNKNOWN"
    assert result["ethical_net"] == result["relative_culpability"] == "UNKNOWN"


def test_invalid_models_and_interventions_rejected():
    run = experiment().run_model
    with pytest.raises(ValueError, match="model"):
        run("unknown")
    with pytest.raises(TypeError, match="Boolean"):
        run("conduct_mediated", forced_access_lost=1)
