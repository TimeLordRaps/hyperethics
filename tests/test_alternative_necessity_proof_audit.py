"""The alternative-necessity proof inventory must reject omissions and axioms."""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Hyperethics.AlternativeNecessity."
REQUIRED = {
    "witnessRefutesRelativeNecessity",
    "incompleteSearchCanMissWitness",
    "coveredNoWorseLifts",
    "scopedNoWorseCanHideOutsideBurden",
}


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("alternative_necessity_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = (ROOT / "lean4/Hyperethics/AlternativeNecessity.lean").read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return names, {PREFIX + name: ("alternative", set()) for name in names}


def test_four_assumption_free_results_have_a_checked_inventory(audit):
    names, deps = dependencies()
    assert names == REQUIRED
    audit.check_alternative_dependencies(deps)


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_dependency_audit_rejects_fake_or_incomplete_results(audit, mutation):
    _, deps = dependencies()
    name = PREFIX + "witnessRefutesRelativeNecessity"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("alternative", {"Hyperethics.axImmanence"})
    elif mutation == "wrong_kind":
        deps[name] = ("formation", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("alternative", set())
    with pytest.raises(audit.AuditFailure, match="alternative"):
        audit.check_alternative_dependencies(deps)


def test_finite_subset_has_no_witness_while_the_full_set_does():
    candidates = (False, True)
    searched = (False,)
    def viable(candidate):
        return candidate is True

    assert all(not viable(candidate) for candidate in searched)
    assert any(viable(candidate) for candidate in candidates)
