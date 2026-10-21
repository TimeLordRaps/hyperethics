"""Natural and total-action contrasts can leave access mediation unidentified."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def experiment():
    path = ROOT / "scripts" / "authority_mediation_countermodels.py"
    spec = importlib.util.spec_from_file_location("authority_mediation_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_all_natural_traces_match_at_both_background_values():
    result = experiment().run_experiment()
    for trigger, label in ((False, "trigger_false"), (True, "trigger_true")):
        traces = result["natural_traces"][label]
        assert len({tuple(trace.items()) for trace in traces.values()}) == 1
        assert next(iter(traces.values())) == {
            field: trigger for field in result["visible_fields"]}
    assert result["natural_traces_identical"] is True


def test_equal_total_action_response_does_not_identify_access_mediation():
    cases = experiment().run_experiment()["cases"]
    mediated = cases["mediated_access"]
    direct = cases["direct_conduct"]
    assert mediated["factual"] == direct["factual"]
    assert mediated["without_authority"]["wrongdoing"] is False
    assert direct["without_authority"]["wrongdoing"] is False
    assert mediated["restored_access"]["listed_access_lost"] is False
    assert direct["restored_access"]["listed_access_lost"] is False
    assert mediated["restored_access"]["wrongdoing"] is False
    assert direct["restored_access"]["wrongdoing"] is True
    assert all(case["factual"]["wrongdoing"] is True for case in (mediated, direct))


def test_competing_route_can_mask_a_controlled_mediator_response():
    cases = experiment().run_experiment()["cases"]
    competing = cases["competing_route"]
    assert competing["restored_access"]["wrongdoing"] is True
    assert competing["restored_access_and_other_removed"]["wrongdoing"] is False
    assert competing["without_authority"]["wrongdoing"] is True


def test_model_rejects_undefined_interventions_and_non_boolean_events():
    module = experiment()
    with pytest.raises(ValueError, match="unknown"):
        module.run_model("unknown")
    with pytest.raises(TypeError, match="Boolean"):
        module.run_model("mediated_access", forced_access_lost=1)
    with pytest.raises(ValueError, match="other"):
        module.run_model("direct_conduct", other=False)
