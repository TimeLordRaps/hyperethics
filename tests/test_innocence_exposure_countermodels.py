"""World contact, bounded innocence and shielding effects are distinct."""

import importlib.util
from pathlib import Path


def experiment():
    path = Path(__file__).parents[1] / "scripts" / "innocence_exposure_countermodels.py"
    spec = importlib.util.spec_from_file_location("innocence_exposure_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_experiment()


def test_difficult_reality_contact_does_not_refute_bounded_preservation():
    case = experiment()["difficult_reality_without_authority_corruption"]
    assert case["external_world_contact_stipulation"] == "SUPPORTED"
    assert case["history"]["innocence"] == "SUPPORTED"
    assert case["history"]["episodes"][0]["authority_corruption"] == "REFUTED"
    assert case["world_contact_inferred_by_history"] == "UNKNOWN"


def test_protection_can_preserve_innocence_and_restrict_practical_access():
    case = experiment()["protective_shielding_with_access_loss"]
    assert case["history"]["innocence"] == "SUPPORTED"
    assert case["shielding"]["caused_exposure_reduction"] == "SUPPORTED"
    assert case["shielding"]["caused_opportunity_restriction"] == "SUPPORTED"
    assert case["opportunities"]["restriction_from_comparison"] == "SUPPORTED"
    assert case["opportunities"]["restriction_consistency"] == "AGREEMENT"
    assert case["opportunities"]["net_assessment"] == "UNKNOWN"


def test_same_protection_without_access_loss_changes_only_access_conclusion():
    result = experiment()
    restricted = result["protective_shielding_with_access_loss"]
    retained = result["protective_shielding_with_access_retained"]
    assert restricted["history"]["innocence"] == retained["history"]["innocence"]
    assert restricted["shielding"]["caused_exposure_reduction"] == "SUPPORTED"
    assert retained["shielding"]["caused_exposure_reduction"] == "SUPPORTED"
    assert retained["opportunities"]["restriction_from_comparison"] == "REFUTED"
    assert retained["opportunities"]["restriction_consistency"] == "AGREEMENT"
    assert retained["opportunities"]["net_assessment"] == "UNKNOWN"
