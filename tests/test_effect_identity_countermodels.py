"""Two reports do not identify one target versus dependent distinct targets."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def experiment():
    path = ROOT / "scripts" / "effect_identity_countermodels.py"
    spec = importlib.util.spec_from_file_location("effect_identity_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_natural_and_upstream_traces_cannot_count_outcome_targets():
    model = experiment()
    for access in (False, True):
        alias = model.observe("one_target_two_labels", access=access)
        dependent = model.observe("two_dependent_targets", access=access)
        assert alias == dependent == {
            "access_label": access, "ability_label": access,
        }
    assert model.observe("one_target_two_labels", access=False) == model.observe(
        "two_dependent_targets", access=False)


def test_changing_only_a_report_does_not_establish_a_second_target():
    model = experiment()
    for kind in model.MODELS:
        assert model.observe(kind, access=True, ability_report_override=False) == {
            "access_label": True, "ability_label": False,
        }
    assert model.target_coordinates("one_target_two_labels") == ("course_access",)
    assert model.target_coordinates("two_dependent_targets") == (
        "course_access", "retained_ability")


def test_target_intervention_is_defined_only_for_the_distinct_target_model():
    model = experiment()
    with pytest.raises(ValueError, match="no independent ability target"):
        model.observe("one_target_two_labels", access=True, ability_target_override=False)
    assert model.observe(
        "two_dependent_targets", access=True, ability_target_override=False,
    ) == {"access_label": True, "ability_label": False}
    with pytest.raises(TypeError, match="Boolean"):
        model.observe("two_dependent_targets", access=1)
    with pytest.raises(ValueError, match="model"):
        model.observe("unknown", access=True)


def test_experiment_does_not_promote_formal_probe_to_human_identification():
    result = experiment().run_experiment()
    assert result["natural_reports_identical"] is True
    assert result["access_target_probe_identical"] is True
    assert result["report_only_probe_identical"] is True
    assert result["independent_ability_target_defined"]["one_target_two_labels"] is False
    assert result["independent_ability_target_defined"]["two_dependent_targets"] is True
    assert result["actual_effect_identity"] == "UNKNOWN"
    assert result["actual_effect_count"] == "UNKNOWN"
    assert result["ethical_net"] == result["relative_culpability"] == "UNKNOWN"
    assert result["authorizes_external_action"] is False


def test_recorded_countermodel_is_exactly_reproducible():
    recorded = json.loads((ROOT / "validation/effect-identity-countermodels.json")
                          .read_text(encoding="utf-8"))
    assert recorded == experiment().run_experiment()
