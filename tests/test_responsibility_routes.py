"""Conditional proposed routes must not turn into blame or action authority."""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Evidence, EvidenceState, History
from hyperethics.formative_case import FormativeCase
from hyperethics.responsibility import (
    ConductAgency,
    ResponsibilityProfile,
    ResponsibilityProposal,
    RouteAssessment,
    responsibility_route_report,
)

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:responsibility-route",))


def assessment(kind="repair", **changes):
    history = History(canonical_model(), "self-modeling-mind", "interval")
    conduct = Conduct("act", 1, harm=evidence())
    profile = ResponsibilityProfile(FormativeCase(history, conduct),
                                    ConductAgency(history, conduct, "Named consequence"))
    proposal = ResponsibilityProposal(profile, "proposal", kind, "Named assessed party",
                                     "Specific loss", "A bounded proposed response")
    return replace(RouteAssessment(proposal, normative_applicability=evidence(),
        harm_occurrence=evidence(), harm_contribution=evidence(), participation_capacity=evidence(),
        feasibility=evidence(), authorization=evidence(), proportionality=evidence()), **changes)


def report(item):
    return responsibility_route_report(item.proposal, item)


def test_supported_route_is_conditional_and_never_action_authority():
    result = report(assessment())
    assert result["conditional_route"] == "SUPPORTED"
    assert result["principle_status"] == "PROPOSED"
    assert result["authorizes_external_action"] is False
    assert result["culpability"] == result["standing"] == "UNKNOWN"


@pytest.mark.parametrize("field", ("harm_occurrence", "harm_contribution", "feasibility",
                                    "authorization", "proportionality"))
@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_repair_prerequisites_retain_all_four_states(field, state):
    result = report(assessment(**{field:evidence(state)}))
    assert result["conditional_route"] == state.value
    assert result["findings"][field]["state"] == state.value
    assert result["all_responsibility_absent"] == "UNKNOWN"


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.REFUTED,"NOT_APPLICABLE"),
                                           (S.CONFLICTED,"CONFLICTED")])
def test_normative_applicability_is_not_supplied_by_facts(state, expected):
    result = report(assessment(normative_applicability=evidence(state)))
    assert result["factual_prerequisites"] == "SUPPORTED"
    assert result["conditional_route"] == expected


def test_answerability_and_repair_have_different_capacity_requirements():
    assert report(assessment("answerability", participation_capacity=evidence(S.REFUTED)))[
        "conditional_route"] == "REFUTED"
    assert report(assessment("repair", participation_capacity=evidence(S.REFUTED)))[
        "conditional_route"] == "SUPPORTED"
    assert report(assessment("answerability", feasibility=Evidence(), authorization=Evidence(),
                             proportionality=Evidence()))["conditional_route"] == "SUPPORTED"


@pytest.mark.parametrize("field,value", [("key","other"), ("party","Other party"),
    ("harm_definition","Other harm"), ("description","Different response"), ("kind","answerability")])
def test_changed_proposal_cannot_reuse_evidence(field, value):
    item = assessment()
    with pytest.raises(ValueError, match="different proposal"):
        responsibility_route_report(replace(item.proposal, **{field:value}), item)


def test_changed_profile_cannot_reuse_evidence():
    item = assessment()
    profile = item.proposal.profile
    changed = replace(profile, agency=replace(profile.agency, awareness=evidence()))
    with pytest.raises(ValueError, match="different proposal"):
        responsibility_route_report(replace(item.proposal, profile=changed), item)


def test_profile_harm_does_not_supply_occurrence_of_specifically_named_harm():
    result = report(assessment(harm_occurrence=Evidence(), harm_contribution=Evidence()))
    assert result["profile"]["case"]["harm"] == "SUPPORTED"
    assert result["conditional_route"] == "UNKNOWN"


def test_new_assessment_defaults_to_unknown_and_rejects_boolean_evidence():
    item = assessment()
    assert report(RouteAssessment(item.proposal))["conditional_route"] == "UNKNOWN"
    with pytest.raises(TypeError, match="Evidence"):
        replace(item, authorization=True)


def test_refutation_does_not_hide_conflicting_raw_findings():
    result = report(assessment(feasibility=evidence(S.REFUTED), authorization=evidence(S.CONFLICTED)))
    assert result["conditional_route"] == "REFUTED"
    assert result["conflicted_findings"] == ["authorization"]


def test_nonmalicious_formative_authority_needs_separate_harm_contribution():
    from hyperethics.formation import Episode, FormationLink

    item = assessment()
    p = item.proposal.profile
    episode = Episode("formation", 0, "inherited-practice", "open-system",
                      chaos=evidence(), unnecessary=evidence(), authority_contribution=evidence(),
                      corruption=evidence(), chaos_contribution=evidence(), negative_intent=evidence(S.REFUTED))
    history = replace(p.case.history, episodes=(episode,))
    conduct = replace(p.case.conduct, wrongdoing=evidence())
    case = FormativeCase(history, conduct, chaos_links=(FormationLink(history, conduct, "formation", evidence()),))
    profile = ResponsibilityProfile(case, replace(p.agency, history=history, conduct=conduct))
    proposal = replace(item.proposal, profile=profile, party="inherited-practice")
    item = replace(item, proposal=proposal, harm_contribution=Evidence())
    result = report(item)
    assert result["profile"]["case"]["chaos"]["chaos_shaped_wrongdoing"] == "SUPPORTED"
    assert result["conditional_route"] == "UNKNOWN"
    assert report(replace(item, harm_contribution=evidence()))["conditional_route"] == "SUPPORTED"


def test_complete_boolean_route_gates_match_independent_proposal_conditions():
    templates = {kind: assessment(kind) for kind in ("answerability", "repair")}
    names = ("harm_occurrence", "harm_contribution", "participation_capacity", "feasibility",
             "authorization", "proportionality")
    for bits in product((False, True), repeat=6):
        findings = {name:evidence(S.SUPPORTED if value else S.REFUTED)
                    for name,value in zip(names,bits)}
        h,c,p,f,a,b = bits
        expected = {"answerability": h and c and p, "repair": h and c and f and a and b}
        for kind, template in templates.items():
            result = report(replace(template, **findings))
            assert result["conditional_route"] == ("SUPPORTED" if expected[kind] else "REFUTED")
