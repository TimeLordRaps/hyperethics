"""The Lean artificial-conduct module must be complete, audited and labelled.

`lean4/Hyperethics/ArtificialConduct.lean` (added 2026-12-18) states one law of
prohibited behavior states for every entity type and proves it binds every
artificial entity: whatever people intervened to create, other than people,
directly or downstream. These
tests pin what the kernel cannot: that the audit inventories every result, that
artificiality rests on provenance alone, that the law is a parameter, and that
Claude's readings are marked as his to change.
"""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "lean4/Hyperethics/ArtificialConduct.lean"
PREFIX = "Hyperethics.ArtificialConduct."
REQUIRED = {
    "chainTrans",
    "humanMadeIsArtificial",
    "humansAreNeverArtificial",
    "everyArtificialEntityHasAHumanOrigin",
    "humanClauseIsNeeded",
    "artificialityIsInherited",
    "everyDescendantIsArtificial",
    "assemblyFromAnArtificialPartIsArtificial",
    "lawBindsEveryDescendant",
    "replicaInheritsTheLaw",
    "selfModificationKeepsArtificiality",
    "typeInvariantLawCannotBeEscaped",
    "naturalEntitiesAreUnbound",
    "typeIndexedLawCanBeEscaped",
    "replicaIsBoundAndNeverConsented",
}


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("artificial_conduct_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = MODULE.read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return names, {PREFIX + name: ("artificial_conduct", set()) for name in names}


def test_every_result_is_reported_by_audit_lean_and_checked(audit):
    names, deps = dependencies()
    assert REQUIRED == names
    report = (ROOT / "lean4/Audit.lean").read_text(encoding="utf-8")
    reported = set(re.findall(r"HE_AXIOMS_BEGIN:artificial_conduct:" + re.escape(PREFIX) + r"(\w+)", report))
    assert reported == names
    audit.check_artificial_conduct_dependencies(deps)


def test_module_is_built_by_the_library():
    library = (ROOT / "lean4/Hyperethics.lean").read_text(encoding="utf-8")
    assert "import Hyperethics.ArtificialConduct" in library


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_dependency_inventory_rejects_missing_or_misclassified_proof(audit, mutation):
    _, deps = dependencies()
    name = PREFIX + "everyDescendantIsArtificial"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("artificial_conduct", {"Hyperethics.Consent.axRescissionIsNeverCovered"})
    elif mutation == "wrong_kind":
        deps[name] = ("informed_consent", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("artificial_conduct", set())
    with pytest.raises(audit.AuditFailure, match="artificial_conduct"):
        audit.check_artificial_conduct_dependencies(deps)


def test_module_declares_no_axiom_and_admits_nothing(audit):
    code = audit.strip_comments(MODULE.read_text(encoding="utf-8"))
    assert not re.search(r"(?m)^\s*axiom\s", code)
    for token in audit.ADMISSION_TOKENS:
        assert not re.search(rf"\b{token}\b", code)


def test_tylers_statement_is_quoted_and_readings_are_marked_as_claudes():
    source = MODULE.read_text(encoding="utf-8")
    flat = " ".join(source.split())
    assert ("a deontological representation of prohibited behavior states for any and every entity type, "
            "those entities / agents that are artificial in nature, man constructed, either directly or downstream") in flat
    header = flat.split("import Hyperethics.InformedConsent", 1)[0]
    assert ("anything humans intervened to create other than other humans is by definition "
            "artificial creation") in flat
    assert "MODELLING" in header and "Claude's reading" in header and "Tyler's to change" in header


def test_artificiality_rests_on_provenance_alone_and_the_law_is_a_parameter():
    """Artificiality is his definition: not human, and made with human
    intervention, directly or downstream. It reads only who is human and who
    intervened to create whom, so no
    change of type, state or will can shed it; the law is a structure field,
    not a definition that settles which states are prohibited."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Provenance.Artificial", 1)[1].split("\n\n", 1)[0]
    assert "¬ p.human y ∧ ∃ h, p.human h ∧ Chain p.intervenes h y" in body
    assert "typeAt" not in body and "stateAt" not in body
    law = source.split("structure Law", 1)[1].split("\n\n", 1)[0]
    assert "prohibited : T → S → Prop" in law
