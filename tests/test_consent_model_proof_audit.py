"""The first Layer 4 finite witness must be checked without theory axioms."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "lean4/Hyperethics/ConsentModels.lean"


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("consent_model_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    assert SOURCE.is_file(), "Layer 4 finite-model source is absent"
    names = re.findall(r"(?m)^theorem (\w+)", SOURCE.read_text(encoding="utf-8"))
    return {f"Hyperethics.ConsentModels.{name}": ("consent_model", set())
            for name in names}


def test_full_layer_model_and_responsibility_converse_are_inventoried(audit):
    deps = dependencies()
    assert "Hyperethics.ConsentModels.canonicalIsModel" in deps
    assert "Hyperethics.ConsentModels.responsibilityDoesNotGrantStanding" in deps
    assert "Hyperethics.ConsentModels.standingRouteIsNonvacuous" in deps
    assert "Hyperethics.ConsentModels.standingAxiomIsIndependent" in deps
    assert "Hyperethics.ConsentModels.operationsDistinctnessIsIndependent" in deps
    audit.check_consent_model_dependencies(deps)


@pytest.mark.parametrize("mutation", ("missing", "wrong_kind", "hidden_axiom", "extra"))
def test_consent_model_inventory_rejects_missing_or_assumed_witness(audit, mutation):
    deps = dependencies()
    name = "Hyperethics.ConsentModels.responsibilityDoesNotGrantStanding"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "wrong_kind":
        deps[name] = ("causal", set())
    elif mutation == "hidden_axiom":
        deps[name] = ("consent_model", {"Hyperethics.Consent.axStandingIsFromResponsibility"})
    else:
        deps["Hyperethics.ConsentModels.unreported"] = ("consent_model", set())
    with pytest.raises(audit.AuditFailure, match="consent_model"):
        audit.check_consent_model_dependencies(deps)
