"""A preservation/contact pair does not encode the agency of non-contact."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / "scripts" / "innocence_order_countermodels.py"
    spec = importlib.util.spec_from_file_location("innocence_order_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_accurate_chosen_contact_can_preserve_bounded_innocence():
    contact = experiment()["cases"]["chosen_contact"]
    assert contact["bounded_innocence"] == "SUPPORTED"
    assert contact["decision_relevant_information_contact"] == "SUPPORTED"
    assert contact["direct_condition_contact"] == "REFUTED"
    assert contact["actual_consent"] == "UNKNOWN"


def test_same_preservation_and_noncontact_hide_different_agency_findings():
    cases = experiment()["cases"]
    open_route = cases["noncontact_with_refusal_available"]
    withheld = cases["noncontact_with_authority_withholding"]
    for case in (open_route, withheld):
        assert case["bounded_innocence"] == "SUPPORTED"
        assert case["decision_relevant_information_contact"] == "REFUTED"
        assert case["model_informed_recorded"] == "RECORDED"
        assert case["normative_information_sufficiency"] == "UNKNOWN"
        assert case["ethical_net"] == "UNKNOWN"
    assert open_route["encounter_agency"]["meaningful_refusal"]["state"] == "SUPPORTED"
    assert open_route["encounter_agency"]["revisit_available"]["state"] == "SUPPORTED"
    assert open_route["encounter_agency"]["authority_withholding"]["state"] == "REFUTED"
    assert withheld["encounter_agency"]["meaningful_refusal"]["state"] == "REFUTED"
    assert withheld["encounter_agency"]["revisit_available"]["state"] == "REFUTED"
    assert withheld["encounter_agency"]["authority_withholding"]["state"] == "SUPPORTED"


def test_counterfactual_records_do_not_claim_general_ignorance_or_rank():
    result = experiment()
    assert result["same_two_field_profile"] is True
    assert result["innocence_rank"] == "UNKNOWN"
    assert result["relative_culpability"] == "UNKNOWN"
    assert result["real_world_application"] == "UNKNOWN"
