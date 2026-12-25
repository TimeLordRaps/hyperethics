"""Native L4 bridge tests use the existing verified finite models."""
from dataclasses import replace

import pytest

from hyperethics import consent
from hyperethics.collective_agency import (
    CollectiveMoralAgency,
    Judgment,
    MoralScope,
    NormOperation,
    Position,
    Proposition,
    Recipient,
)
from hyperethics.collective_consent import CollectiveConsentLink, ProvisionLink, project
from hyperethics.formation import Evidence, EvidenceState
from hyperethics.law_bridge import Case, Confinement, Rule, assess_with_consent

YES = Evidence(EvidenceState.SUPPORTED, ("fixture",))
NO = Evidence(EvidenceState.REFUTED, ("fixture",))
UNKNOWN = Evidence()
CONFLICT = Evidence(EvidenceState.CONFLICTED, ("fixture",))


def collective(positions=(Position.SUPPORT, Position.SUPPORT)):
    s = MoralScope("collective", "forest", 1, ("a", "b"), (Recipient("forest"),),
                   YES, YES, YES)
    p = Proposition("p", "forest", "cut trees", s.context, NormOperation.FORBID)
    rows = tuple(Judgment(s, p, a, stance, "declared reason", YES,
                          YES if stance is Position.SUPPORT else UNKNOWN)
                 for a, stance in zip(s.agents, positions))
    return CollectiveMoralAgency(s, (p,), rows)


def fixture(provision="withheld-provision", **kwargs):
    m = consent.canonical_model()
    c = collective()
    links = (ProvisionLink("a", "high-tom-mind", "self-modeling-mind", provision, YES),
             ProvisionLink("b", "self-modeling-mind", "high-tom-mind", provision, YES))
    arguments = dict(collective=c, proposition_key="p", native=m,
                     system=m.system(provision), links=links,
                     frame_correspondence=YES, collective_authorship=YES)
    arguments.update(kwargs)
    return CollectiveConsentLink(**arguments)


def test_native_meta_consent_and_group_unanimity_do_not_grant_consent():
    r = project(fixture())
    assert r.collective.shared_commitment
    a, b = r.rungs
    assert a.meta_consent and a.sufficient and a.converged and a.bridge
    assert not a.given and not a.rescinds
    assert a.present_state == "NOT_GIVEN_IN_MODEL"
    assert not b.given and not b.meta_consent
    assert not hasattr(r, "permission")


def test_native_authorship_and_responsibility_do_not_imply_standing():
    r = project(fixture())
    assert r.authority == "unnamed-default"
    assert r.native_hyper_consent and r.native_responsible
    assert r.collective_authorship_supported
    assert not r.native_standing
    assert consent.is_model(r.binding.native)


def test_native_documented_consent_and_rescission_are_not_chronology():
    r = project(fixture("given-provision"))
    a, _ = r.rungs
    assert a.given and a.rescinds and not a.meta_consent
    assert a.present_state == "BOTH_RECORDED_ORDER_UNRESOLVED"


def test_rescission_only_and_current_gift_separately_represented():
    link = fixture("given-provision")
    m = link.native
    r = project(replace(link, native=replace(m, consent=frozenset())))
    assert not r.rungs[0].given and r.rungs[0].rescinds
    assert r.rungs[0].present_state == "RESCISSION_RECORDED"
    r = project(replace(link, native=replace(m, rescinds=frozenset())))
    assert r.rungs[0].given and not r.rungs[0].rescinds
    assert r.rungs[0].present_state == "GIVEN_IN_MODEL"


@pytest.mark.parametrize("finding", [UNKNOWN, NO, CONFLICT])
def test_unknown_or_refuted_correspondence_cannot_attribute_native_rungs(finding):
    link = fixture()
    r = project(replace(link, frame_correspondence=finding))
    assert not r.frame_attribution_supported and not r.collective_authorship_supported
    assert r.native_hyper_consent  # raw model fact, not collective attribution
    assert all(a.attribution == "UNBOUND" and a.meta_consent is None for a in r.rungs)
    r = project(replace(link, links=(replace(link.links[0], correspondence=finding),)))
    assert r.rungs[0].attribution == "UNBOUND" and r.rungs[0].given is None
    assert r.rungs[1].link is None and r.rungs[1].present_state == "UNBOUND"


def test_collective_authorship_not_inferred_even_from_unanimity():
    r = project(fixture(collective_authorship=UNKNOWN))
    assert r.collective.shared_commitment
    assert r.native_hyper_consent and not r.collective_authorship_supported


def test_group_disagreement_leaves_native_consent_fixed():
    link = fixture()
    r1 = project(link)
    r2 = project(replace(link, collective=collective((Position.OPPOSE, Position.SUPPORT))))
    assert r2.collective.position == "DISAGREEMENT"
    assert r1.rungs == r2.rungs
    assert r1.native_standing == r2.native_standing


def test_native_standing_is_independent_positive_case():
    r = project(fixture("rescinded-provision"))
    assert r.authority == "inherited-practice"
    assert r.native_standing and r.native_responsible and r.native_hyper_consent
    assert not r.rungs[0].given and not r.rungs[0].meta_consent


def test_native_mapping_rejects_alias_duplicate_nonmind_and_cross_frame():
    link = fixture()
    with pytest.raises(ValueError, match="alias"):
        replace(link, links=(link.links[0], replace(link.links[1], giver=link.links[0].giver)))
    with pytest.raises(ValueError, match="duplicate"):
        replace(link, links=(link.links[0], link.links[0]))
    with pytest.raises(ValueError, match="minds"):
        replace(link, links=(replace(link.links[0], grantee="unconverged-medium"),))
    with pytest.raises(ValueError, match="different native system"):
        replace(link, system="closed-system")
    with pytest.raises(ValueError, match="outside"):
        replace(link, links=(replace(link.links[0], agent="outsider"),))
    with pytest.raises(ValueError, match="unknown provision"):
        replace(link, links=(replace(link.links[0], provision="other"),))
    with pytest.raises(ValueError, match="valid native"):
        replace(link, native=consent.without_standing_is_from_responsibility())
    with pytest.raises(ValueError, match="unknown proposition"):
        replace(link, proposition_key="other")


def test_law_compliance_cannot_substitute_for_consent_or_standing():
    link = fixture()
    p, = link.collective.propositions
    rule = Rule(link.collective, p.key, "district", "subject", Confinement.FORBID, p.conduct,
                "repair", YES, YES)
    case = Case(rule, "case", 2, YES, YES, NO)
    r = assess_with_consent(case, link, YES)
    assert r.law.status == "COMPLIANT"
    assert r.consent.rungs[0].meta_consent and not r.consent.rungs[0].given
    assert not r.native_standing_for_bound_frame
    with pytest.raises(ValueError, match="different collective"):
        assess_with_consent(case, replace(link, collective=collective((Position.OPPOSE,
                                                                   Position.SUPPORT))), YES)


def test_standing_projection_requires_jurisdiction_correspondence():
    link = fixture("rescinded-provision")
    p, = link.collective.propositions
    rule = Rule(link.collective, p.key, "district", "subject", Confinement.FORBID, p.conduct,
                "repair", YES, YES)
    case = Case(rule, "case", 2, YES, YES, UNKNOWN)
    assert assess_with_consent(case, link, YES).native_standing_for_bound_frame
    assert not assess_with_consent(case, link, UNKNOWN).native_standing_for_bound_frame
    assert not assess_with_consent(case, replace(link, frame_correspondence=NO),
                                   YES).native_standing_for_bound_frame
