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
    "fullyWillfulIsTheSamePoint",
    "trueConsentIff",
    "invarianceGapIsNeverAllowed",
    "everyFormCanBeTrue",
    "wantingWithoutConsenting",
    "shortfallWithoutAllowanceIsNotTrueConsent",
    "allowedShortfallIsTrueConsent",
    "withdrawalIsAlwaysOpen",
    "honestEndorsedConsentContinues",
    "unendorsedHonestConsentLapses",
    "deceptionVoidsByDefault",
    "manipulationWithinScopeContinues",
    "metaConsentNeedsTheInvarianceWill",
    "gameWithdrawalEndsTheCover",
    "manipulationAgainstMetaConsentVoids",
    "trueConsentAtAntitone",
    "lapsedConsentStaysLapsed",
    "debasementWithContinuity",
    "deceptionReachesBackToTheStart",
    "metaConsentCarriesTheGame",
    "theGameCanStillBeLeft",
    "withdrawalNeedsNoRegret",
    "honestMistakeVoidsNothing",
    "deceptionVoidsFromTheStart",
    "rejectedCorrectionIsProspective",
    "regretVoidsTheGame",
    "bindingNeedsHyperConsent",
    "hyperConsentNeedsTheInvarianceWill",
    "faithfulAuthorityBindsOnlyTrueConsent",
    "enforcedNeedNotBeTrueConsent",
    "manipulationOfAnotherKindVoids",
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


def test_tylers_statements_are_quoted_and_readings_are_marked_as_claudes():
    source = MODULE.read_text(encoding="utf-8")
    flat = " ".join(source.split())
    for statement in (
        "an agent can want something but not consent to it",
        "consent has different forms parallel to the will matrix",
        "true consent is informed and fully willful",
        "or within allowance of partial will components if invariance will is willful of that distinction",
        "a happenstance of misunderstanding and the true understanding is still available for consent",
        "Deception / manipulation still seems like a reason to revoke",
        "consent should retroactively be withdrawn from the beginning of the thing being consented to",
        "accepting a correction does not need to be permanent",
        "would you accept to this had you known the truth of consent ahead of time, paired with a regret feature",
        "the system of consent as defined by the authority of the system enabled to enforce it",
    ):
        assert statement in flat
    for definition in ("def FullyWillful", "def PartiallyWillfulAllowed", "inductive Cause", "structure Course", "structure Authority"):
        block = " ".join(source.split(definition, 1)[0].rsplit("/--", 1)[1].split())
        assert "MODELLING" in block and "Claude's reading" in block and "Tyler's to change" in block


def test_course_reuses_the_will_matrix_true_consent():
    """Section III must read consent over time through Section II's definition,
    not a second one, and keep withdrawal in every step."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Course.TrueConsentAt", 1)[1].split("\n\n", 1)[0]
    assert "¬ c.WithdrawnBy p n" in body
    assert "c.agent.TrueConsent (fun q => c.BasisStands q n) p" in body


def test_true_consent_keeps_both_branches():
    """Tyler stated a disjunction; the definition must keep it, even though
    trueConsentIff shows the first branch is a case of the second."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Agent.TrueConsent", 1)[1].split("\n\n", 1)[0]
    assert "FullyWillful w f ∨ PartiallyWillfulAllowed a p w f" in body


def test_will_space_is_l2s_and_not_redefined():
    source = MODULE.read_text(encoding="utf-8")
    assert "Will.Point Q" in source
    for kind in ("TimeAxis", "Progression", "Invariance"):
        assert f"inductive {kind} where" not in source
    assert "structure Point" not in source


def test_deception_is_judged_retroactively():
    """Tyler: deception withdraws consent back to the beginning. HeldAsOf must
    void every step once a deception is known, not only later steps."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Course.HeldAsOf", 1)[1].split("\n\n", 1)[0]
    assert "¬ c.DeceivedBy p t ∧ c.TrueConsentAt p n" in body
