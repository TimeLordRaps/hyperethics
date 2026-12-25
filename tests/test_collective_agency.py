"""Collective moral agency and the independent Hyperlaw boundary."""
from dataclasses import replace
from itertools import product

import pytest

from hyperethics.collective_agency import (
    CollectiveMoralAgency,
    Judgment,
    MoralScope,
    NormOperation,
    Position,
    Proposition,
    Recipient,
    compose,
)
from hyperethics.formation import Evidence, EvidenceState
from hyperethics.law_bridge import Case, Confinement, Rule, assess

YES = Evidence(EvidenceState.SUPPORTED, ("fixture",))
NO = Evidence(EvidenceState.REFUTED, ("fixture",))
CONFLICT = Evidence(EvidenceState.CONFLICTED, ("fixture",))
UNKNOWN = Evidence()


def fixture(annotation=None, coverage=YES, norm=NormOperation.FORBID):
    scope = MoralScope("s", "garden", 1, ("a", "b", "c"),
                       (Recipient("rock", annotation),), YES, coverage, YES)
    p = Proposition("p", "rock", "damage sculpture", "garden", norm)
    return scope, p


def judgment(s, p, a, stance, evidence=YES, commitment=UNKNOWN):
    return Judgment(s, p, a, stance, f"{a} declares a reason", evidence, commitment)


def model(s, p, rows):
    return CollectiveMoralAgency(s, (p,), tuple(rows))


@pytest.mark.parametrize("annotation", [None, UNKNOWN, YES, NO, CONFLICT])
def test_patienthood_never_gates_receiving_protection(annotation):
    s, p = fixture(annotation)
    rows = [judgment(s, p, a, Position.SUPPORT, commitment=YES) for a in s.agents]
    r, = compose(model(s, p, rows))
    assert r.position == "UNANIMOUS_SUPPORT"
    assert r.shared_commitment
    assert r.scope.recipients[0].patienthood == annotation
    assert len(r.judgments) == 3


@pytest.mark.parametrize("coverage", [UNKNOWN, NO, CONFLICT])
def test_unqualified_roster_cannot_produce_unanimity(coverage):
    s, p = fixture(coverage=coverage)
    rows = [judgment(s, p, a, Position.SUPPORT, commitment=YES) for a in s.agents]
    r, = compose(model(s, p, rows))
    assert r.support == s.agents
    assert r.position == "UNSETTLED"
    assert not r.shared_commitment


def test_exhaustive_three_agent_composition():
    s, p = fixture()
    for choices in product(("support", "oppose", "abstain", "missing", "unverified"), repeat=3):
        rows = []
        for a, choice in zip(s.agents, choices):
            if choice == "missing":
                continue
            stance = {"support": Position.SUPPORT, "oppose": Position.OPPOSE,
                      "abstain": Position.ABSTAIN, "unverified": Position.SUPPORT}[choice]
            rows.append(judgment(s, p, a, stance,
                                 evidence=UNKNOWN if choice == "unverified" else YES,
                                 commitment=YES if choice == "support" else UNKNOWN))
        r, = compose(model(s, p, reversed(rows)))
        assert r.support == tuple(a for a, c in zip(s.agents, choices) if c == "support")
        assert r.oppose == tuple(a for a, c in zip(s.agents, choices) if c == "oppose")
        assert r.abstain == tuple(a for a, c in zip(s.agents, choices) if c == "abstain")
        assert r.missing == tuple(a for a, c in zip(s.agents, choices) if c == "missing")
        assert r.unverified == tuple(a for a, c in zip(s.agents, choices) if c == "unverified")
        assert r.shared_commitment == (choices == ("support",) * 3)
        if "support" in choices and "oppose" in choices:
            assert r.position == "DISAGREEMENT"
        elif "missing" in choices or "unverified" in choices:
            assert r.position == "UNSETTLED"
        assert len(r.judgments) + len(r.missing) == 3


def test_agreement_is_not_commitment():
    s, p = fixture()
    rows = [judgment(s, p, a, Position.SUPPORT) for a in s.agents]
    r, = compose(model(s, p, rows))
    assert r.position == "UNANIMOUS_SUPPORT"
    assert not r.shared_commitment


def test_scope_identity_time_and_duplicate_guards():
    s, p = fixture()
    with pytest.raises(ValueError):
        replace(s, agents=("a", "a"))
    with pytest.raises(ValueError):
        replace(s, recipients=(Recipient("rock"), Recipient("rock")))
    with pytest.raises(ValueError):
        judgment(s, p, "outsider", Position.SUPPORT)
    with pytest.raises(ValueError):
        judgment(s, replace(p, context="other"), "a", Position.SUPPORT)
    j = judgment(s, p, "a", Position.SUPPORT)
    with pytest.raises(ValueError):
        model(s, p, [j, j])
    with pytest.raises(ValueError):
        model(replace(s, time=2), p, [j])
    with pytest.raises(ValueError):
        model(s, replace(p, conduct="another act"), [j])
    with pytest.raises(ValueError):
        judgment(s, p, "b", Position.OPPOSE, commitment=YES)


def test_collective_composition_does_not_select_an_action():
    s, p = fixture()
    rows = [judgment(s, p, "a", Position.SUPPORT),
            judgment(s, p, "b", Position.OPPOSE)]
    r, = compose(model(s, p, rows))
    assert r.position == "DISAGREEMENT" and r.missing == ("c",)
    assert not hasattr(r, "permission")
    assert not hasattr(r, "selected_action")


def law_model(positions=(Position.SUPPORT,) * 3, norm=NormOperation.FORBID):
    s, p = fixture(norm=norm)
    rows = [judgment(s, p, a, stance, commitment=YES if stance is Position.SUPPORT else UNKNOWN)
            for a, stance in zip(s.agents, positions)]
    return model(s, p, rows), p


def make_rule(collective, p, **kw):
    op = Confinement(p.operation.value)
    return Rule(collective, p.key, "district", "governed subject", op, p.conduct,
                "declared repair", **kw)


def test_unanimity_does_not_enact_or_authorize_law():
    collective, p = law_model()
    r = make_rule(collective, p)
    result = assess(Case(r, "c", 2, YES, YES, YES))
    assert result.shared_commitment
    assert result.status == "UNSETTLED"


@pytest.mark.parametrize("norm", [NormOperation.REQUIRE, NormOperation.FORBID])
@pytest.mark.parametrize("occurred", [YES, NO, UNKNOWN, CONFLICT])
def test_independent_confinement_findings(norm, occurred):
    collective, p = law_model((Position.SUPPORT, Position.OPPOSE, Position.SUPPORT), norm)
    r = make_rule(collective, p, enactment=YES, authority=YES)
    result = assess(Case(r, "c", 2, YES, YES, occurred))
    assert result.collective_position == "DISAGREEMENT"
    assert not result.shared_commitment
    if occurred in (YES, NO):
        compliant = (occurred == YES) == (norm is NormOperation.REQUIRE)
        assert result.status == ("COMPLIANT" if compliant else "NONCOMPLIANT")
    else:
        assert result.status == "UNSETTLED"
    assert result.consequence_observed == UNKNOWN


@pytest.mark.parametrize("field", ["enactment", "authority", "jurisdiction_applies", "rule_effective"])
@pytest.mark.parametrize("finding", [NO, UNKNOWN, CONFLICT])
def test_missing_or_refuted_legal_gate(field, finding):
    collective, p = law_model()
    r = make_rule(collective, p, enactment=YES, authority=YES)
    case = Case(r, "c", 2, YES, YES, NO)
    if field in ("enactment", "authority"):
        case = replace(case, rule=replace(r, **{field: finding}))
    else:
        case = replace(case, **{field: finding})
    result = assess(case)
    assert result.status == ("NOT_APPLICABLE" if finding == NO else "UNSETTLED")


def test_confinement_cannot_invert_or_replace_norm():
    c, p = law_model()
    r = make_rule(c, p)
    with pytest.raises(ValueError):
        replace(r, operation=Confinement.REQUIRE)
    with pytest.raises(ValueError):
        replace(r, conduct="different action")
    with pytest.raises(ValueError):
        replace(r, proposition_key="unknown")
    c, p = law_model(norm=NormOperation.PERMIT)
    with pytest.raises(ValueError):
        Rule(c, p.key, "district", "subject", Confinement.FORBID, p.conduct, "penalty")


def test_consequence_observed_does_not_prove_noncompliance():
    collective, p = law_model()
    r = make_rule(collective, p, enactment=YES, authority=YES)
    case = Case(r, "c", 2, YES, YES, UNKNOWN, YES)
    result = assess(case)
    assert result.status == "UNSETTLED"
    assert result.consequence_observed == YES




def test_governance_link_preserves_native_authorization_gate():
    from hyperethics.constitutions import appointment_law, audit_branch_law, two_key
    from hyperethics.law_bridge import GovernanceLink, check_governance_link
    from hyperethics.laws import authorization_evidence

    c, p = law_model()
    rule = make_rule(c, p)
    system, law = two_key(), audit_branch_law()
    authorization = authorization_evidence(
        system, law, consent=("A", "B"), authority_id="fixture-authority", checker_id="fixture-checker"
    )
    link = GovernanceLink(rule, system, law, authorization, YES)
    finding = check_governance_link(link)
    assert finding.supported_in_model
    assert finding.native.enacted
    assert rule.enactment == UNKNOWN  # native model is not an actual legal enactment
    assert not check_governance_link(replace(link, correspondence=UNKNOWN)).supported_in_model
    assert not check_governance_link(replace(link, amendment=appointment_law())).supported_in_model
    assert not check_governance_link(
        replace(link, authorization=replace(authorization, consent=("A",)))
    ).supported_in_model
