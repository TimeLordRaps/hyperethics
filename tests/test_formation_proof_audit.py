"""The new theorem audit must reject dropped results and hidden assumptions."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("formation_proof_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = (ROOT / "lean4/Hyperethics/FormationOrder.lean").read_text(encoding="utf-8")
    names = re.findall(r"(?m)^theorem (\w+)", source)
    return {f"Hyperethics.FormationOrder.{name}": ("formation", set()) for name in names}


def test_complete_assumption_free_formation_report_passes(audit):
    assert len(dependencies()) == 20
    audit.check_formation_dependencies(dependencies())


def test_missing_theorem_report_fails(audit):
    deps = dependencies()
    deps.pop(next(iter(deps)))
    with pytest.raises(audit.AuditFailure, match="formation"):
        audit.check_formation_dependencies(deps)


def test_hidden_hyperethics_assumption_fails(audit):
    deps = dependencies()
    first = next(iter(deps))
    deps[first] = ("formation", {"Hyperethics.axImmanence"})
    with pytest.raises(audit.AuditFailure, match="formation"):
        audit.check_formation_dependencies(deps)


def test_wrong_audit_kind_cannot_bypass_assumption_check(audit):
    deps = dependencies()
    first = next(iter(deps))
    deps[first] = ("unrecognized", set())
    with pytest.raises(audit.AuditFailure, match="formation"):
        audit.check_formation_dependencies(deps)


@pytest.mark.parametrize("mutation", ("missing", "wrong_kind", "hidden_axiom", "extra"))
def test_new_product_theorem_inventory_enforcement(audit, mutation):
    deps = dependencies()
    name = "Hyperethics.FormationOrder.productRobustIff"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "wrong_kind":
        deps[name] = ("finite", set())
    elif mutation == "hidden_axiom":
        deps[name] = ("formation", {"Hyperethics.axImmanence"})
    else:
        deps["Hyperethics.FormationOrder.unreportedExtra"] = ("formation", set())
    with pytest.raises(audit.AuditFailure, match="formation"):
        audit.check_formation_dependencies(deps)


@pytest.mark.parametrize("name", (
    "repeatedSameDirectionIff", "repeatedOpposedIff", "opposedRepeatedForcesEquality",
))
def test_repeated_outcome_theorems_remain_in_kernel_inventory(audit, name):
    deps = dependencies()
    deps.pop(f"Hyperethics.FormationOrder.{name}")
    with pytest.raises(audit.AuditFailure, match="formation"):
        audit.check_formation_dependencies(deps)
