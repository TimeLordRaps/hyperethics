"""The compassion proof inventory must reject omitted or altered reports."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("weakDominanceTrans", "dominanceIrrefl", "dominanceTrans",
         "refuseExcludes", "floorExcludes", "unknownConsentNotSupported",
         "authorityNotSufficient", "observedDoesNotChangeSupport", "fixtureMarginalsNotJoint")


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("compassion_proof_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    return {f"Hyperethics.Compassion.{name}": ("compassion", set()) for name in NAMES}


def test_complete_report(audit):
    audit.check_compassion_dependencies(dependencies())


@pytest.mark.parametrize("mutation", ("missing", "wrong_kind", "hidden_axiom", "extra"))
@pytest.mark.parametrize("theorem", NAMES)
def test_proof_inventory_mutations(audit, mutation, theorem):
    deps = dependencies()
    name = f"Hyperethics.Compassion.{theorem}"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "wrong_kind":
        deps[name] = ("measure", set())
    elif mutation == "hidden_axiom":
        deps[name] = ("compassion", {"Hyperethics.hiddenMoralAxiom"})
    else:
        deps["Hyperethics.Compassion.unreported"] = ("compassion", set())
    with pytest.raises(audit.AuditFailure, match="compassion"):
        audit.check_compassion_dependencies(deps)
