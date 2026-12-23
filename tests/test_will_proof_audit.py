"""The Lean will layer states will as time × relation × invariance, and only that.

On 2026-12-13 Tyler directed that `lean4/Hyperethics/L2Will.lean` replace its
six-component will vector (past, present, future, relational, invariant,
variable) with the spectrum dimensions of his note "Knowledge cascades and will
in hyperethics". These tests pin what the kernel cannot: that the audit
inventories every will theorem, that the old components and their role division
are gone from the Lean layer rather than left beside the new axes, that the
user-declared vocabulary is the stated vocabulary, and that the README says what
changed and what the new axes do not carry over.

`L2_will.hm` and `hyperethics.will` now share the declared three axes.
Historical six-slot data is isolated in the explicit legacy interface.
"""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "lean4/Hyperethics/L2Will.lean"
PREFIX = "Hyperethics.Will."
REQUIRED = {
    "willIsTheProduct",
    "temporalChainIsTheTimeAxis",
    "invarianceIsNotFixedByTimeAndRelation",
    "timeIsNotFixedByRelationAndInvariance",
    "progressionIsNotFixedByTimeAndInvariance",
    "representationDoesNotEntailSourcing",
}


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("will_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = MODULE.read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return source, names, {PREFIX + name: ("will", set()) for name in names}


def test_every_will_result_is_reported_by_audit_lean_and_checked(audit):
    _, names, deps = dependencies()
    assert REQUIRED <= names
    report = (ROOT / "lean4/Audit.lean").read_text(encoding="utf-8")
    reported = set(re.findall(r"HE_AXIOMS_BEGIN:will:" + re.escape(PREFIX) + r"(\w+)", report))
    assert reported == names
    audit.check_will_dependencies(deps)


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_will_inventory_rejects_missing_or_misclassified_proof(audit, mutation):
    _, _, deps = dependencies()
    name = PREFIX + "invarianceIsNotFixedByTimeAndRelation"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("will", {"Hyperethics.Seam.willOf"})
    elif mutation == "wrong_kind":
        deps[name] = ("knowledge_cascade", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("will", set())
    with pytest.raises(audit.AuditFailure, match="will"):
        audit.check_will_dependencies(deps)


def test_six_components_and_roles_are_gone_from_the_lean_layer(audit):
    code = audit.strip_comments(MODULE.read_text(encoding="utf-8"))
    for retired in ("Component", "roleOf", "Role", "componentsWithRole",
                    "divisionIsThreeTwoOne", "relational"):
        assert not re.search(rf"\b{retired}\b", code), retired
    assert not re.search(r"(?m)^\s*axiom\s", code)
    for token in audit.ADMISSION_TOKENS:
        assert not re.search(rf"\b{token}\b", code)


def test_user_declared_vocabulary_is_the_stated_vocabulary():
    source = MODULE.read_text(encoding="utf-8")

    def constructors(kind):
        block = source.split(f"inductive {kind} where", 1)[1].split("deriving", 1)[0]
        return tuple(re.findall(r"(?m)^  \| ([\w«»]+)", block))

    assert constructors("TimeAxis") == ("past", "present", "future")
    assert constructors("Progression") == ("ephemeral", "indefinite", "periodic")
    assert constructors("Invariance") == ("invariant", "«variable»")
    assert constructors("Axis") == ("time", "relation", "invariance")
    point = source.split("structure Point (Q : Type) where", 1)[1].split("\n\n", 1)[0]
    assert re.findall(r"(?m)^  (\w+) :", point) == ["time", "relation", "invariance"]


def test_obligations_record_the_retired_role_division():
    source = (ROOT / "lean4/Hyperethics/OpenObligations.lean").read_text(encoding="utf-8")
    entry = source.split('{ id := "GC-4"\n      layer := "L2"', 1)[1].split("},", 1)[0]
    assert "status := .notStatableHere" in entry
    assert "2026-12-13" in entry
    chain = source.split('{ id := "d-temporal-chain"', 1)[1].split("},", 1)[0]
    assert "temporalChainIsTheTimeAxis" in chain


def test_readme_says_what_changed_and_what_has_no_home():
    readme = (ROOT / "lean4/README.md").read_text(encoding="utf-8")
    section = readme.split("## Knowledge cascades and will", 1)[1].split("\n## ", 1)[0]
    change = section.split("### The six components replaced", 1)[1].split("\n### ", 1)[0]
    change = " ".join(change.split())
    for phrase in ("time × relation × invariance", "role", "L2_will.hm", "no home"):
        assert phrase in change, phrase


def test_source_spec_retires_role_and_has_three_axes():
    source = (ROOT / "L2_will.hm").read_text(encoding="utf-8")
    code = "\n".join(line.split("--", 1)[0] for line in source.splitlines())
    assert not re.search(r"(?m)^primitive Role\b", code)
    assert not re.search(r"(?m)^axiom ax-role-division:", code)
    assert "Time × Relation(Q) × Invariance" in source
    assert "supplies no derivative law" in source


def test_l3_descriptions_do_not_reintroduce_retired_will_dynamics():
    """An opaque L3 convergence predicate does not get a law from the L2 product."""
    hm = (ROOT / "L3_consciousness.hm").read_text(encoding="utf-8")
    lean = (ROOT / "lean4/Hyperethics/L3Consciousness.lean").read_text(encoding="utf-8")
    py = (ROOT / "src/hyperethics/consciousness.py").read_text(encoding="utf-8")
    for source in (hm, lean, py):
        assert "derivative order" not in source
        assert "three state components" not in source.lower()
    assert "no convergence law is inherited from L2" in hm
    assert "no convergence\nlaw follows from the product" in lean
    assert "Index carries NO ORDER, NO METRIC" in hm
    assert "Index" in lean and "stays opaque" in lean
