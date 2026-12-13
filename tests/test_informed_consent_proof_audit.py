"""The Lean informed-consent module must be complete, audited and labelled.

`lean4/Hyperethics/InformedConsent.lean` (added 2026-12-13) derives L4's
ax-rescission-is-never-covered from informed consent for knowledge-blind
regimes, proves that informed consent alone does not force it, and models
Tyler's statement that an agent can want something without consenting to it.
These tests pin what the kernel cannot: that the audit inventories every result,
that the module never names the L4 axiom it derives, that the reading of
consent on the will space is marked as Claude's and not Tyler's, and that the
will space is L2's and not redefined.
"""

import importlib.util
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "lean4/Hyperethics/InformedConsent.lean"
PREFIX = "Hyperethics.InformedConsent."
REQUIRED = {
    "informedConsentCanBeOverturned",
    "informedBindingIff",
    "blindBindingIsNeverCovered",
    "informationAloneLeavesCoverageOpen",
    "learningNeedsALink",
    "wantingIsConsentingIff",
    "futureWantIsNotConsent",
    "uninformedWantIsNotConsent",
    "sameWantConsentsThenCannot",
    "wantOutlastsConsentInFifthCase",
}


@pytest.fixture
def audit():
    spec = importlib.util.spec_from_file_location("informed_consent_audit", ROOT / "lean4/audit.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def dependencies():
    source = MODULE.read_text(encoding="utf-8")
    names = set(re.findall(r"(?m)^theorem (\w+)", source))
    return source, names, {PREFIX + name: ("informed_consent", set()) for name in names}


def test_every_result_is_reported_by_audit_lean_and_checked(audit):
    _, names, deps = dependencies()
    assert REQUIRED <= names
    report = (ROOT / "lean4/Audit.lean").read_text(encoding="utf-8")
    reported = set(re.findall(r"HE_AXIOMS_BEGIN:informed_consent:" + re.escape(PREFIX) + r"(\w+)", report))
    assert reported == names
    audit.check_informed_consent_dependencies(deps)


def test_module_is_built_by_the_library():
    library = (ROOT / "lean4/Hyperethics.lean").read_text(encoding="utf-8")
    assert "import Hyperethics.InformedConsent" in library


@pytest.mark.parametrize("mutation", ("missing", "hidden_axiom", "wrong_kind", "extra"))
def test_dependency_inventory_rejects_missing_or_misclassified_proof(audit, mutation):
    _, _, deps = dependencies()
    name = PREFIX + "blindBindingIsNeverCovered"
    if mutation == "missing":
        deps.pop(name)
    elif mutation == "hidden_axiom":
        deps[name] = ("informed_consent", {"Hyperethics.Consent.axRescissionIsNeverCovered"})
    elif mutation == "wrong_kind":
        deps[name] = ("knowledge_cascade", set())
    else:
        deps[PREFIX + "unreportedExtra"] = ("informed_consent", set())
    with pytest.raises(audit.AuditFailure, match="informed_consent"):
        audit.check_informed_consent_dependencies(deps)


def test_module_declares_no_axiom_and_admits_nothing(audit):
    code = audit.strip_comments(MODULE.read_text(encoding="utf-8"))
    assert not re.search(r"(?m)^\s*axiom\s", code)
    for token in audit.ADMISSION_TOKENS:
        assert not re.search(rf"\b{token}\b", code)


def test_the_derived_axiom_is_never_named_in_code(audit):
    """A derivation of ax-rescission-is-never-covered that imported L4 and
    used the axiom would be no derivation."""
    code = audit.strip_comments(MODULE.read_text(encoding="utf-8"))
    assert "axRescissionIsNeverCovered" not in code
    assert "import Hyperethics.L4Consent" not in code


def test_consent_reading_is_marked_as_claudes():
    source = MODULE.read_text(encoding="utf-8")
    block = source.split("def presentAndInformed", 1)[0].rsplit("/--", 1)[1]
    assert "MODELLING" in block and "Claude's reading" in block and "Tyler's to change" in block
    assert "an agent can want\nsomething but not consent to it" in source


def test_will_space_is_l2s_and_not_redefined():
    source = MODULE.read_text(encoding="utf-8")
    assert "Will.Point Q" in source
    for kind in ("TimeAxis", "Progression", "Invariance"):
        assert f"inductive {kind} where" not in source
    assert "structure Point" not in source
