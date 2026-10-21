"""Check consequences of explicitly proposed principles, not their moral truth."""

import importlib.util
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def experiment():
    path = Path(__file__).resolve().parents[1] / "scripts/responsibility_countermodels.py"
    spec = importlib.util.spec_from_file_location("responsibility_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_enumeration_and_intent_independence(experiment):
    assert experiment["assignments_checked"] == 512
    assert experiment["intent_invariance_violations"] == []
    case = experiment["examples"]["nonmalicious_contributor"]
    assert case["inputs"]["negative_intent"] is False
    assert case["proposed"]["answerability_route"] is True
    assert case["malice_only_answerability"] is False


def test_harm_does_not_substitute_for_persons_contribution(experiment):
    case = experiment["examples"]["uninvolved_observer"]
    assert case["harm_only_answerability"] is True
    assert case["inputs"]["contribution"] is False
    assert case["proposed"]["answerability_route"] is False


def test_adverse_formation_does_not_automatically_erase_answerability(experiment):
    case = experiment["examples"]["adversity_shaped_contributor"]
    assert case["inputs"]["adverse_formation_contribution"] is True
    assert case["adversity_erases_answerability"] is False
    assert case["proposed"]["answerability_route"] is True
    assert case["proposed"]["formation_review_required"] is True


def test_comfort_is_not_itself_an_answerability_basis(experiment):
    case = experiment["examples"]["comfortable_noncontributor"]
    assert case["comfort_implies_answerability"] is True
    assert case["proposed"]["answerability_route"] is False


def test_every_repair_prerequisite_is_load_bearing(experiment):
    assert experiment["repair_prerequisite_violations"] == []
    for case in experiment["repair_gate_counterexamples"]:
        assert case["proposed"]["contribution_repair_route"] is False
        assert case["missing_gate"] in ("repair_feasible", "repair_authorized", "repair_proportionate")
    assert len(experiment["repair_gate_counterexamples"]) == 3


def test_capacity_limits_personal_account_without_erasing_contribution(experiment):
    case = experiment["examples"]["unable_to_participate"]
    assert case["inputs"]["contribution"] is True
    assert case["proposed"]["answerability_route"] is False
    assert case["proposed"]["contribution_repair_route"] is True


def test_no_rule_is_a_blame_or_standing_verdict(experiment):
    for case in experiment["examples"].values():
        assert case["proposed"]["culpability"] == "UNDETERMINED"
        assert case["proposed"]["standing_conferred"] is False
