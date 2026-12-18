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
    "honestConsentHoldsFromTheCorrection",
    "uninformedStepsWereNeverConsented",
    "deceptionStaysVoiding",
    "acceptanceAnswersForThePast",
    "acceptanceNeedsTheInvarianceWill",
    "gameWithdrawalIsProspective",
    "manipulationAgainstAcceptanceVoids",
    "repaintingIsPermanent",
    "rulesEnforceWhatWasAccepted",
    "debasementWithContinuity",
    "deceptionReachesBackToTheStart",
    "acceptanceCarriesTheGame",
    "theGameCanStillBeLeft",
    "rejectionRetrogrades",
    "deceptionVoidsFromTheStart",
    "rejectedCorrectionRetrogrades",
    "bindingNeedsHyperConsent",
    "hyperConsentNeedsTheInvarianceWill",
    "faithfulRulesBindOnlyTrueConsent",
    "enforcedNeedNotBeTrueConsent",
    "rationalAgentEnforcesWhatWasAccepted",
    "allKnowingBenevolentRationalAgentMatchesTheRules",
    "benevolenceWithoutRationalityDeparts",
    "manipulationOfAnotherKindVoids",
    "wantOutlastsConsentInFifthCase",
    "standsWhileUnrefuted",
    "answersSurviveAnEarlierJudgment",
    "judgmentIsSettledWhileUnrefuted",
    "laterJudgmentOnlyNarrowsPermission",
    "laterPermissionWasPermissionThen",
    "honestPermissionIsExact",
    "manipulatedPermissionIsExact",
    "manipulatedJudgmentIsSettledOnceLearned",
    "permissionIsWithdrawnRetroactively",
    "consentNeedsAPresentHolder",
    "aSetWillHoldsNoConsent",
    "reportsChangeNoConsent",
    "withoutConsentTheActIsBarred",
    "mustDoIgnoresConsent",
    "withoutAnUndertakingNothingIsOwed",
    "releaseEndsTheUndertaking",
    "disrespectIsACrossing",
    "honestCrossingIsNotDisrespect",
    "membershipIsTheDefault",
    "withdrawnAgentsAreOutsideTheSystem",
    "noAgentConsentsToItsOwnCreation",
    "creationReachingTheCreatedIsForbidden",
    "actsOnASetWillCrossIt",
    "futurePeopleJudgeWhenReached",
    "reachingEveryoneNeedsEveryone",
    "reachRuleIsNeeded",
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
        "would you accept to this had you known the truth of consent ahead of time",
        "it just repaints the past as having had a lack of consent. Consent retrogrades.",
        "the consent provided from t=0 to t0 was uninformed consent. There was no consent retroactively.",
        "I think we can remove regret, I dont think regret is something we can base laws on down the line.",
        "a system of rules is rigid, while an agent is fluid",
        "even benevolency doesnt excuse irrational decision making",
        "the system of consent as defined by the authority of the system enabled to enforce it",
        "Consent can not given, it can be communicated between two agents on behalf of another agent",
        "Lack of Consent obligates In-action, but presence of consent does not obligate action or in action",
        "meta-consent withdraw removes someone from the system, to the systems view they dont exist",
        "Its an all or nothing",
    ):
        assert statement in flat
    for definition in ("def FullyWillful", "def PartiallyWillfulAllowed", "inductive Cause", "structure Course", "inductive Authority", "def Course.PermittedAsOf", "structure ConsentWorld"):
        block = " ".join(source.split(definition, 1)[0].rsplit("/--", 1)[1].split())
        assert "MODELLING" in block and "Claude's reading" in block and "Tyler's to change" in block


def test_course_reuses_the_will_matrix_true_consent():
    """Section III must read consent over time through Section II's definition,
    not a second one, and keep withdrawal in every judgment."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Course.HeldAsOf", 1)[1].split("\n\n", 1)[0]
    assert "¬ c.WithdrawnBy p n" in body
    assert "c.agent.TrueConsent (fun q => c.StandsAsOf q t n) p" in body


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


def test_consent_is_judged_from_a_later_step_and_regret_is_removed(audit):
    """Tyler: consent on a refuted basis was no consent, retroactively, and
    regret is removed: "I dont think regret is something we can base laws on"."""
    source = MODULE.read_text(encoding="utf-8")
    assert "c.HeldAsOf p n n" in source.split("def Course.TrueConsentAt", 1)[1].split("\n\n", 1)[0]
    code = audit.strip_comments(source)
    assert "regret" not in code.lower()


def test_permission_is_the_consent_judged_from_two_steps():
    """The deontic layer reads permission off Section III's judgment, not a
    second notion, so its laws are laws of the consent model."""
    source = MODULE.read_text(encoding="utf-8")
    body = source.split("def Course.PermittedAsOf", 1)[1].split("\n\n", 1)[0]
    assert body.strip().endswith("c.HeldAsOf p t n")


def test_consent_object_is_the_holders_own_and_the_reach_rule_is_a_premise(audit):
    """Consent counts only for a present holder whose will is its own; an act is
    permitted only when everyone it reaches consents; meta-consent is membership,
    all or nothing. The reach rule is a field the bars take as a hypothesis, so no
    axiom states which acts reach whom."""
    source = MODULE.read_text(encoding="utf-8")
    holds = source.split("def ConsentWorld.Holds", 1)[1].split("\n\n", 1)[0]
    assert "w.present h n ∧ w.writer h n = h" in holds
    consents = source.split("def ConsentWorld.Consents", 1)[1].split("\n\n", 1)[0]
    assert "w.Holds h n ∧ w.allows h g a n" in consents
    permitted = source.split("def ConsentWorld.Permitted", 1)[1].split("\n\n", 1)[0]
    assert "∀ h m, w.reaches g a n h m → w.Consents h g a m" in permitted
    member = source.split("def ConsentWorld.Member", 1)[1].split("\n\n", 1)[0]
    assert "w.present h n ∧ ¬ w.withdrawn h n" in member
    code = audit.strip_comments(source)
    assert "artificial" not in code.lower()
