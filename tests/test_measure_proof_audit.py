"""Measure proofs must be reported completely without hidden assumptions."""

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("massEmptyDomain", "massEmpty", "massDisjointUnion", "massMono",
         "massPartition", "massPositiveIff", "gainPositiveIff",
         "includedMassBalance", "includedStrictIncreaseIff", "gainLossBalance", "gainBounds", "lossBounds",
         "jointOutcomeContained", "jointOutcomeExistsIff", "emptyRelationNoOutcome")


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("measure_proof_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    return {f"Hyperethics.FiniteMeasure.{name}": ("measure", set()) for name in NAMES}


def test_complete_measure_report_passes(audit):
    audit.check_measure_dependencies(dependencies())


@pytest.mark.parametrize("mutation", ("missing", "wrong_kind", "hidden_axiom", "extra"))
@pytest.mark.parametrize("theorem", NAMES)
def test_measure_report_mutations_reject(audit, mutation, theorem):
    deps = dependencies()
    name = f"Hyperethics.FiniteMeasure.{theorem}"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "wrong_kind":
        deps[name] = ("formation", set())
    elif mutation == "hidden_axiom":
        deps[name] = ("measure", {"Hyperethics.hiddenCalibration"})
    else:
        deps["Hyperethics.FiniteMeasure.unreported"] = ("measure", set())
    with pytest.raises(audit.AuditFailure, match="measure"):
        audit.check_measure_dependencies(deps)
