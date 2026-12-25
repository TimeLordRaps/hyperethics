"""Synthetic FRAME regressions; no empirical moral ranking is asserted."""

import itertools
import json
from dataclasses import replace
from fractions import Fraction as F

import pytest

from hyperethics.compassion import (
    CompassionPlan,
    CompassionRelation,
    CompassionScope,
    Recipient,
    RecipientOutcome,
    compassion_report,
)
from hyperethics.formation import Evidence, EvidenceState

YES = Evidence(EvidenceState.SUPPORTED, ("synthetic:yes",))
NO = Evidence(EvidenceState.REFUTED, ("synthetic:no",))
CONFLICT = Evidence(EvidenceState.CONFLICTED, ("synthetic:conflict",))
UNKNOWN = Evidence()


def scope():
    return CompassionScope("actor", "fixture", "baseline", 0, 10, "day", F(6),
                           "resource", "welfare", "capacity", ("near", "far"),
                           (Recipient("A", "near", YES), Recipient("B", "far", UNKNOWN)))


def plan(s, key, near, far, *, consent=YES, effects=YES, floor=YES, cost=6,
         permission=YES, feasible=YES, observed=UNKNOWN):
    return CompassionPlan(
        s, key, f"synthetic plan {key}", F(cost),
        (RecipientOutcome("A", F(near), F(0), F(0), F(0), YES, YES, YES),
         RecipientOutcome("B", F(far), F(0), F(0), F(0), effects, consent, floor)),
        feasible, permission, UNKNOWN, observed,
    )


def relation(s, rows, *, coverage=YES, identity=YES, units=YES, correspondence=YES):
    return CompassionRelation(s, tuple(rows), identity, units, correspondence, coverage)


def by_key(report):
    return {r["key"]: r for r in report["rows"]}


def test_joint_frontier_fixture():
    s = scope()
    p = [plan(s, "near", 6, 0), plan(s, "balanced", 3, 3), plan(s, "far", 0, 6),
         plan(s, "refusal", 6, 6, consent=NO), plan(s, "uncertain", 4, 4, effects=UNKNOWN)]
    report = compassion_report(relation(s, p))
    assert [row["plan"] for row in report["supported_frontier"]] == ["near", "balanced", "far"]
    assert [row["welfare_gain"] for row in report["marginal_extrema"]] == ["6", "6"]
    assert report["marginal_extrema_jointly_attainable"] is False
    assert report["complete_frontier"] is None
    assert report["assessment_status"] == "UNKNOWN"
    assert by_key(report)["refusal"]["status"] == "EXCLUDED"
    assert by_key(report)["uncertain"]["status"] == "UNKNOWN"
    assert report["authorizes_external_action"] is False
    assert report["ethical_net_value"] == report["phenomenal_experience"] == "UNKNOWN"
    assert json.loads(json.dumps(report)) == report
    # Removing the unresolved option is a supplied complete synthetic relation,
    # not a claim that its removal would be justified in an actual case.
    complete = compassion_report(relation(s, p[:-1]))
    assert complete["complete_frontier"] == complete["supported_frontier"]
    assert complete["assessment_status"] == "SUPPORTED"


def test_refusal_floor_permission_budget_independent():
    s = scope()
    rows = [
        plan(s, "refusal", 100, 100, consent=NO),
        plan(s, "floor", 100, 100, floor=NO),
        plan(s, "permission", 100, 100, permission=NO),
        plan(s, "budget", 100, 100, cost=7),
        plan(s, "unknown-floor", 100, 100, floor=UNKNOWN),
        plan(s, "conflicted", 100, 100, consent=CONFLICT),
        plan(s, "observed-not-permitted", 100, 100, permission=NO, observed=YES),
        plan(s, "allowed", 1, 1),
    ]
    report = compassion_report(relation(s, rows))
    row = by_key(report)
    assert row["refusal"]["excluded_by"] == ["recipient:B:consent_supported"]
    assert row["floor"]["excluded_by"] == ["recipient:B:floor_respected"]
    assert row["permission"]["excluded_by"] == ["permission"]
    assert row["budget"]["excluded_by"] == ["resource_budget"]
    assert row["unknown-floor"]["status"] == "UNKNOWN"
    assert row["conflicted"]["status"] == "CONFLICTED"
    assert row["observed-not-permitted"]["observed_conduct"]["state"] == "SUPPORTED"
    assert row["observed-not-permitted"]["status"] == "EXCLUDED"
    assert [p["plan"] for p in report["supported_frontier"]] == ["allowed"]
    assert report["assessment_status"] == "CONFLICTED"


def test_refutation_does_not_hide_conflicting_findings():
    s = scope()
    r = compassion_report(relation(s, [plan(s, "both", 1, 1, consent=NO, effects=CONFLICT)]))
    row = r["rows"][0]
    assert row["status"] == "EXCLUDED"
    assert row["excluded_by"] and row["conflicted_by"]
    assert r["assessment_status"] == "CONFLICTED"
    assert r["complete_frontier"] is None


def test_patienthood_independent_and_zero_giver_not_disqualified():
    s = scope()
    row = plan(s, "zero", 0, 0, observed=NO)
    r = compassion_report(relation(s, [row]))
    assert r["scope"]["recipients"][0]["patienthood"]["state"] == "SUPPORTED"
    assert r["scope"]["recipients"][1]["patienthood"]["state"] == "UNKNOWN"
    assert r["rows"][0]["status"] == "SUPPORTED"
    assert r["rows"][0]["entrusted_authority"]["state"] == "UNKNOWN"
    assert r["rows"][0]["observed_conduct"]["state"] == "REFUTED"
    assert r["ethical_net_value"] == "UNKNOWN"


def test_direct_and_capacity_and_losses_not_netted():
    s = scope()
    high_welfare = plan(s, "welfare", 8, 0)
    high_capacity = plan(s, "capacity", 0, 0)
    high_capacity = replace(high_capacity, outcomes=(replace(high_capacity.outcomes[0],
                                                               capacity_gain=F(4)),
                                                      high_capacity.outcomes[1]))
    harmful = replace(high_welfare, key="harmful", outcomes=(
        replace(high_welfare.outcomes[0], welfare_loss=F(1)), high_welfare.outcomes[1]))
    r = compassion_report(relation(s, [high_welfare, high_capacity, harmful]))
    assert [row["plan"] for row in r["supported_frontier"]] == ["welfare", "capacity"]
    assert by_key(r)["harmful"]["listed_coordinates"][0]["welfare_loss"] == "1"
    assert r["marginal_extrema"][0]["capacity_gain"] == "4"
    assert r["marginal_extrema_jointly_attainable"] is False


@pytest.mark.parametrize("field", ("recipient_identity", "units_comparable", "correspondence"))
def test_scope_evidence_gates(field):
    s = scope()
    candidate = relation(s, [plan(s, "a", 2, 2)])
    for evidence, status in [(UNKNOWN, "UNKNOWN"), (CONFLICT, "CONFLICTED"), (NO, "EXCLUDED")]:
        r = compassion_report(replace(candidate, **{field: evidence}))
        assert r["rows"][0]["status"] == status
        assert r["supported_frontier"] == []
        assert r["complete_frontier"] is None
        assert r["marginal_extrema"] is None


def test_scope_mismatch_and_duplicate_ids_refused_before_evaluation():
    s = scope()
    p = plan(s, "a", 1, 2)
    with pytest.raises(ValueError, match="different scope"):
        relation(replace(s, start=1), [p])
    with pytest.raises(ValueError, match="duplicate recipient"):
        replace(s, recipients=(s.recipients[0], replace(s.recipients[0], shell="far")))
    with pytest.raises(ValueError, match="duplicate plan"):
        relation(s, [p,p])
    with pytest.raises(ValueError, match="each declared recipient"):
        replace(p, outcomes=(p.outcomes[0],p.outcomes[0]))
    with pytest.raises(ValueError, match="each declared recipient"):
        replace(p, outcomes=(p.outcomes[0],))
    with pytest.raises(ValueError, match="each declared recipient"):
        replace(p, outcomes=(p.outcomes[1],p.outcomes[0]))


def test_invalid_types_and_amounts():
    s = scope()
    p = plan(s, "a", 1, 2)
    with pytest.raises(TypeError, match="Fraction"):
        replace(s, budget=6)
    with pytest.raises(ValueError, match="nonnegative"):
        replace(s, budget=F(-1))
    with pytest.raises(TypeError, match="integers"):
        replace(s, start=True)
    with pytest.raises(ValueError, match="horizon"):
        replace(s, end=0)
    with pytest.raises(ValueError, match="undeclared shell"):
        replace(s, shells=("near",))
    with pytest.raises(ValueError, match="duplicate shell"):
        replace(s, shells=("near","near"))
    with pytest.raises(TypeError, match="Fraction"):
        replace(p.outcomes[0], welfare_gain=1.5)
    with pytest.raises(ValueError, match="nonnegative"):
        replace(p.outcomes[0], capacity_loss=F(-1))
    with pytest.raises(TypeError, match="Evidence"):
        replace(p, observed_conduct=True)


def test_empty_coverage_limit_and_no_zero_fabrication():
    s = scope()
    r = compassion_report(relation(s, []))
    assert r["complete_frontier"] == []
    assert r["marginal_extrema"] is None
    assert r["marginal_extrema_jointly_attainable"] is None
    r = compassion_report(relation(s, [plan(s, "excluded", 7, 7, consent=NO)]))
    assert r["complete_frontier"] == []
    assert r["marginal_extrema"] is None
    r = compassion_report(relation(s, [plan(s, "x", 0, 0)], coverage=UNKNOWN))
    assert r["complete_frontier"] is None
    assert r["supported_frontier"]
    assert r["marginal_extrema_jointly_attainable"] is True
    assert r["assessment_status"] == "UNKNOWN"
    for kwargs in ({"max_plans": 0}, {"max_cells": 7}):
        denied = compassion_report(relation(s, [plan(s, "x", 0, 0)]), **kwargs)
        assert denied["computation_status"] == "NOT_EVALUATED_LIMIT"
        assert denied["rows"] is denied["supported_frontier"] is denied["scope"] is None
    assert compassion_report(relation(s, [plan(s, "x", 0, 0)]),
                             max_plans=1, max_cells=8)["computation_status"] == "EVALUATED"
    with pytest.raises(ValueError):
        compassion_report(relation(s, []), max_plans=True)


def test_fractional_receiver_units_survive_json_exactly():
    s = replace(scope(), budget=F(1, 3))
    p = replace(plan(s, "exact", 2, 1), cost=F(1, 3))
    p = replace(p, outcomes=(replace(p.outcomes[0], welfare_gain=F(1, 7)), p.outcomes[1]))
    r = compassion_report(relation(s, [p]))
    assert r["scope"]["budget"] == "1/3"
    assert r["rows"][0]["cost"] == "1/3"
    assert r["rows"][0]["outcomes"][0]["welfare_gain"] == "1/7"
    assert r["marginal_extrema"][0]["welfare_gain"] == "1/7"


def test_exhaustive_small_frontiers_match_independent_oracle():
    s = scope()
    domain = list(itertools.product(range(3), repeat=2))
    for mask in range(1 << len(domain)):
        vectors = [v for i, v in enumerate(domain) if mask & (1 << i)]
        rows = [plan(s, f"{a}:{b}", a, b) for a,b in vectors]
        expected = {f"{a}:{b}" for a,b in vectors if not any(
            x >= a and y >= b and (x,y) != (a,b) for x,y in vectors)}
        actual = compassion_report(relation(s, rows))
        assert {p["plan"] for p in actual["complete_frontier"]} == expected
        if not vectors:
            assert actual["marginal_extrema_jointly_attainable"] is None
        else:
            corner = max(a for a,_ in vectors), max(b for _,b in vectors)
            assert actual["marginal_extrema_jointly_attainable"] == (corner in vectors)
