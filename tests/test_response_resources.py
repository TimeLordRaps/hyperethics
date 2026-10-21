"""Independent overload, binding and incomplete-domain counterexamples."""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Conduct, Evidence, EvidenceState, History
from hyperethics.formative_case import FormativeCase
from hyperethics.response_plan import (
    HarmTarget,
    PlanEntry,
    ResponsePlan,
    ResponsePlanAssessment,
)
from hyperethics.responsibility import (
    ConductAgency,
    ResponsibilityProfile,
    ResponsibilityProposal,
    RouteAssessment,
)

S = EvidenceState


def ev(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:resource-constraint",))


def make_witness(capacity=2):
    from hyperethics.response_resources import (
        ResourceDemand,
        ResourcePool,
        SimultaneousResourceWitness,
    )
    h = History(canonical_model(), "self-modeling-mind", "interval")
    c = Conduct("act", 1)
    profile = ResponsibilityProfile(FormativeCase(h, c), ConductAgency(h, c, "loss"))
    entries = []
    for key in ("a", "b", "c"):
        p = ResponsibilityProposal(profile, key, "repair", key, "One loss", f"Response {key}")
        r = RouteAssessment(p, normative_applicability=ev(), harm_occurrence=ev(),
                            harm_contribution=ev(), feasibility=ev(), authorization=ev(),
                            proportionality=ev())
        entries.append(PlanEntry(r, "loss"))
    plan = ResponsePlan("plan", "Simultaneous, no sharing or replenishment",
                        (HarmTarget("loss", "One loss"),), tuple(entries))
    return SimultaneousResourceWitness(plan, (ResourcePool("staff", "one staff slot", capacity),),
        tuple(ResourceDemand(key, "staff", 1) for key in ("a", "b", "c")),
        model_applicability=ev(), quantities_supported=ev(), coverage_complete=ev())


def report(w):
    from hyperethics.response_resources import resource_report
    return resource_report(w.plan, w)


def test_three_routes_overload_two_slots_without_multiplying_shared_harm():
    r = report(make_witness())
    assert r["resources"] == [{"key": "staff", "unit": "one staff slot", "capacity": 2,
                               "demand": 3, "residual_capacity": -1, "overloaded": True}]
    assert r["resource_constraints"] == "REFUTED"
    assert r["overall_feasibility"] == "UNKNOWN"
    assert r["authorizes_external_action"] is False


def test_all_small_demands_and_capacities_match_slot_assignment_oracle():
    w = make_witness()
    for amounts in product(range(3), repeat=3):
        occupied = [(key, slot) for key, n in zip(("a", "b", "c"), amounts) for slot in range(n)]
        for capacity in range(5):
            current = replace(w, pools=(replace(w.pools[0], capacity=capacity),),
                demands=tuple(replace(d, amount=n) for d, n in zip(w.demands, amounts)))
            r = report(current)
            assert r["mathematical_constraints_satisfied"] == (len(occupied) <= capacity)
            assert r["resource_constraints"] == ("SUPPORTED" if len(occupied) <= capacity else "REFUTED")


@pytest.mark.parametrize("field", ("model_applicability", "quantities_supported"))
@pytest.mark.parametrize("state,expected", [(S.UNKNOWN,"UNKNOWN"), (S.REFUTED,"UNKNOWN"),
                                           (S.CONFLICTED,"CONFLICTED")])
def test_unusable_model_or_quantities_cannot_establish_real_overload(field, state, expected):
    r = report(replace(make_witness(), **{field: ev(state)}))
    assert r["mathematical_constraints_satisfied"] is False
    assert r["resource_constraints"] == expected


@pytest.mark.parametrize("state", (S.UNKNOWN, S.REFUTED, S.CONFLICTED))
def test_incomplete_resource_domain_cannot_establish_positive_constraints(state):
    assert report(replace(make_witness(3), coverage_complete=ev(state)))["resource_constraints"] == (
        "CONFLICTED" if state is S.CONFLICTED else "UNKNOWN")


def test_known_overload_survives_unknown_resource_coverage():
    assert report(replace(make_witness(), coverage_complete=Evidence()))["resource_constraints"] == "REFUTED"


def test_distinct_resources_cannot_offset_one_another():
    from hyperethics.response_resources import ResourceDemand, ResourcePool
    w = make_witness()
    w = replace(w, pools=(*w.pools, ResourcePool("materials", "one kit", 100)),
                 demands=(*w.demands, *(ResourceDemand(k, "materials", 0) for k in ("a", "b", "c"))))
    r = report(w)
    assert r["resource_constraints"] == "REFUTED"
    assert [x["residual_capacity"] for x in r["resources"]] == [-1, 100]


def test_dimension_preserving_scaling_and_row_permutation():
    w = make_witness()
    scaled = replace(w, pools=(replace(w.pools[0], capacity=20, unit="one tenth staff slot"),),
        demands=tuple(replace(d, amount=10) for d in w.demands))
    assert report(scaled)["resource_constraints"] == report(w)["resource_constraints"]
    assert report(replace(w, demands=tuple(reversed(w.demands))))["resources"] == report(w)["resources"]


def test_exact_plan_change_rejects_witness_reuse():
    from hyperethics.response_resources import resource_report
    w = make_witness()
    for p in (replace(w.plan, context="Sequential"), replace(w.plan, entries=w.plan.entries[:2]),
              replace(w.plan, entries=tuple(reversed(w.plan.entries)))):
        with pytest.raises(ValueError, match="different plan"):
            resource_report(p, w)


def test_matrix_requires_explicit_zeros_and_rejects_duplicate_or_foreign_cells():
    w = make_witness()
    for demands in (w.demands[:2], (*w.demands, w.demands[0]),
                    (replace(w.demands[0], proposal_key="other"), *w.demands[1:])):
        with pytest.raises(ValueError):
            replace(w, demands=demands)
    with pytest.raises(ValueError):
        replace(w, pools=(w.pools[0], w.pools[0]))


@pytest.mark.parametrize("value", (-1, True, 1.5, float("inf")))
def test_quantities_are_nonnegative_exact_integers(value):
    w = make_witness()
    with pytest.raises((TypeError, ValueError)):
        replace(w.pools[0], capacity=value)
    with pytest.raises((TypeError, ValueError)):
        replace(w.demands[0], amount=value)


def test_integration_exposes_conflict_without_rewriting_joint_evidence():
    from hyperethics.response_resources import resource_plan_report
    w = make_witness()
    a = ResponsePlanAssessment(w.plan, context_applicability=ev(), harm_correspondence=ev(),
        joint_feasibility=ev(), joint_permission=ev(), joint_proportionality=ev())
    r = resource_plan_report(w.plan, a, w)
    assert r["plan_report"]["combined_route_screen"] == "SUPPORTED"
    assert r["resource_report"]["resource_constraints"] == "REFUTED"
    assert r["joint_feasibility_consistency"] == "CONFLICTED"
    assert r["combined_resource_screen"] == "CONFLICTED"
    assert r["authorizes_external_action"] is False


def test_resources_do_not_supply_missing_permission_or_overall_feasibility():
    from hyperethics.response_resources import resource_plan_report
    w = make_witness(3)
    r = resource_plan_report(w.plan, ResponsePlanAssessment(w.plan), w)
    assert r["resource_report"]["resource_constraints"] == "SUPPORTED"
    assert r["combined_resource_screen"] == "UNKNOWN"


def test_every_pair_fits_but_whole_plan_overloads():
    w = make_witness()
    for omitted in ("a", "b", "c"):
        pair = replace(w.plan, entries=tuple(e for e in w.plan.entries if e.route.proposal.key != omitted))
        paired = replace(w, plan=pair, demands=tuple(d for d in w.demands if d.proposal_key != omitted))
        assert report(paired)["resource_constraints"] == "SUPPORTED"
    assert report(w)["resource_constraints"] == "REFUTED"


def test_adequate_resources_do_not_contradict_nonresource_infeasibility():
    from hyperethics.response_resources import resource_plan_report
    w = make_witness(3)
    a = ResponsePlanAssessment(w.plan, joint_feasibility=ev(S.REFUTED))
    r = resource_plan_report(w.plan, a, w)
    assert r["joint_feasibility_consistency"] == "UNKNOWN"
    assert r["combined_resource_screen"] == "REFUTED"


def test_exact_large_quantities_do_not_round_away_one_unit_overload():
    w = make_witness()
    n = 10**30
    w = replace(w, pools=(replace(w.pools[0], capacity=3*n-1),),
                demands=tuple(replace(d, amount=n) for d in w.demands))
    assert report(w)["resources"][0]["residual_capacity"] == -1
    assert report(w)["resource_constraints"] == "REFUTED"
