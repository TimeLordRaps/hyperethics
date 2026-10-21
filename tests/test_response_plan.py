"""Plans require independent joint findings, not a sum of individual reasons."""

import json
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
)

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:joint-response",))


def fixture():
    from hyperethics.response_plan import (
        HarmTarget,
        PlanEntry,
        ResponsePlan,
        ResponsePlanAssessment,
    )

    h = History(canonical_model(), "self-modeling-mind", "interval")
    c = Conduct("act", 1)
    profile = ResponsibilityProfile(FormativeCase(h, c), ConductAgency(h, c, "loss"))
    routes = []
    for key in ("a", "b", "c"):
        p = ResponsibilityProposal(profile, key, "repair", key, "Specified loss", f"Response {key}")
        r = RouteAssessment(p, normative_applicability=evidence(), harm_occurrence=evidence(),
                            harm_contribution=evidence(), feasibility=evidence(),
                            authorization=evidence(), proportionality=evidence())
        routes.append(PlanEntry(r, "loss-x"))
    plan = ResponsePlan("plan", "Simultaneous; common two-token resource pool",
                        (HarmTarget("loss-x", "One stipulated loss"),), tuple(routes))
    return ResponsePlanAssessment(plan, context_applicability=evidence(),
        harm_correspondence=evidence(), joint_feasibility=evidence(),
        joint_permission=evidence(), joint_proportionality=evidence())


def report(a):
    from hyperethics.response_plan import response_plan_report
    return response_plan_report(a.plan, a)


def test_individual_support_cannot_supply_joint_findings():
    from hyperethics.response_plan import ResponsePlanAssessment
    a = fixture()
    r = report(ResponsePlanAssessment(a.plan))
    assert all(x["conditional_route"] == "SUPPORTED" for x in r["routes"])
    assert r["combined_route_screen"] == "UNKNOWN"
    assert r["authorizes_external_action"] is False and r["selected_plan"] is None


@pytest.mark.parametrize("field", ("context_applicability", "harm_correspondence",
    "joint_feasibility", "joint_permission", "joint_proportionality"))
@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_every_joint_requirement_is_independent(field, state):
    r = report(replace(fixture(), **{field: evidence(state)}))
    assert r["combined_route_screen"] == state.value
    assert r["findings"][field]["state"] == state.value
    assert r["all_responsibility_absent"] == "UNKNOWN"


def test_four_state_joint_conjunction_matches_independent_oracle():
    a = fixture()
    for states in product(S, repeat=3):
        findings = dict(zip(("joint_feasibility", "joint_permission", "joint_proportionality"),
                            map(evidence, states)))
        expected = next((s.value for s in (S.REFUTED, S.CONFLICTED, S.UNKNOWN)
                         if s in states), "SUPPORTED")
        assert report(replace(a, **findings))["combined_route_screen"] == expected


def test_collective_failure_preserves_individual_reasons_and_raw_conflicts():
    a = replace(fixture(), joint_feasibility=evidence(S.REFUTED),
                joint_permission=evidence(S.CONFLICTED))
    r = report(a)
    assert r["combined_route_screen"] == "REFUTED"
    assert r["conflicted_joint_findings"] == ["joint_permission"]
    assert all(x["conditional_route"] == "SUPPORTED" for x in r["routes"])


@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.CONFLICTED,"CONFLICTED"),
                                           (S.REFUTED,"REFUTED")])
def test_joint_support_does_not_repair_an_unsupported_individual_route(state, expected):
    a = fixture()
    entry = a.plan.entries[0]
    changed = replace(entry, route=replace(entry.route, normative_applicability=evidence(state)))
    r = report(replace(a, plan=replace(a.plan, entries=(changed, *a.plan.entries[1:]))))
    assert r["combined_route_screen"] == expected
    if state is S.REFUTED:
        assert r["routes"][0]["conditional_route"] == "NOT_APPLICABLE"
        assert r["inapplicable_routes"] == ["a"]


def test_exact_plan_binding_rejects_context_order_membership_and_target_changes():
    from hyperethics.response_plan import response_plan_report
    a = fixture()
    p = a.plan
    variants = [replace(p, key="other"), replace(p, context="Sequential"),
        replace(p, entries=tuple(reversed(p.entries))), replace(p, entries=p.entries[:2]),
        replace(p, harms=(replace(p.harms[0], definition="Different loss"),))]
    entry = p.entries[0]
    altered = replace(entry.route, proposal=replace(entry.route.proposal, party="other party"))
    variants.append(replace(p, entries=(replace(entry, route=altered), *p.entries[1:])))
    variants.append(replace(p, entries=(replace(entry, route=replace(entry.route,
                            harm_contribution=Evidence())), *p.entries[1:])))
    for changed in variants:
        with pytest.raises(ValueError, match="different plan"):
            response_plan_report(changed, a)


def test_shared_target_is_retained_without_counting_harm_or_repair():
    r = report(fixture())
    assert r["targeted_by"] == {"loss-x": ["a", "b", "c"]}
    assert r["harm_magnitude"] == r["repair_completed"] == "UNKNOWN"
    assert r["combined_route_screen"] == "SUPPORTED"
    assert r["selected_plan"] is None and r["authorizes_external_action"] is False


def test_plan_validation_rejects_empty_duplicate_and_dangling_inputs():
    from hyperethics.response_plan import HarmTarget
    a = fixture()
    p = a.plan
    for fields in ({"entries": ()}, {"entries": (p.entries[0], p.entries[0])},
                   {"harms": (p.harms[0], p.harms[0])}, {"harms": ()},
                   {"harms": (*p.harms, HarmTarget("unused", "Not targeted"))},
                   {"entries": (replace(p.entries[0], harm_key="missing"),)}):
        with pytest.raises(ValueError):
            replace(p, **fields)
    for fields in ({"entries": list(p.entries)}, {"harms": list(p.harms)}):
        with pytest.raises(TypeError):
            replace(p, **fields)
    with pytest.raises(TypeError):
        replace(a, joint_permission=True)


def test_pair_evidence_cannot_be_reused_for_the_triple():
    from hyperethics.response_plan import response_plan_report
    a = fixture()
    pair = replace(a, plan=replace(a.plan, entries=a.plan.entries[:2]))
    assert report(pair)["combined_route_screen"] == "SUPPORTED"
    with pytest.raises(ValueError, match="different plan"):
        response_plan_report(a.plan, pair)
    assert report(replace(a, joint_feasibility=evidence(S.REFUTED)))["combined_route_screen"] == "REFUTED"


def test_changed_target_mapping_cannot_reuse_joint_findings():
    from hyperethics.response_plan import HarmTarget, response_plan_report
    a = fixture()
    p = replace(a.plan, harms=(*a.plan.harms, HarmTarget("loss-y", "A different loss")),
                entries=(*a.plan.entries[:2], replace(a.plan.entries[2], harm_key="loss-y")))
    a = replace(a, plan=p)
    changed = replace(p, entries=(p.entries[0], replace(p.entries[1], harm_key="loss-y"), p.entries[2]))
    with pytest.raises(ValueError, match="different plan"):
        response_plan_report(changed, a)
    with pytest.raises(ValueError, match="different plan"):
        response_plan_report(replace(p, harms=tuple(reversed(p.harms))), a)


def test_raw_individual_conflict_survives_refuted_screen_and_json_roundtrip():
    a = fixture()
    first = a.plan.entries[0]
    route = replace(first.route, feasibility=evidence(S.REFUTED), authorization=evidence(S.CONFLICTED))
    a = replace(a, plan=replace(a.plan, entries=(replace(first, route=route), *a.plan.entries[1:])))
    r = json.loads(json.dumps(report(a)))
    assert r["combined_route_screen"] == "REFUTED"
    assert r["routes"][0]["conflicted_findings"] == ["authorization"]
    assert r["routes"][0]["findings"]["authorization"]["references"] == ["synthetic:joint-response"]
