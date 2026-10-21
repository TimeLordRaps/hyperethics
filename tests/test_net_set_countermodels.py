"""Independent finite valuations and actual mixed-source net comparisons."""

import importlib.util
from itertools import product
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def experiment():
    path = Path(__file__).resolve().parents[1] / "scripts/net_formation_countermodels.py"
    spec = importlib.util.spec_from_file_location("net_set_experiment", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.run_set_experiment()


def test_mixed_set_domain_exhausts_all_predicate_valuations(experiment):
    assert experiment["profiles"] == 16
    assert experiment["candidate_valuations"] == 65536
    assert experiment["monotone_valuations"] == 168
    assert experiment["ordered_pairs_checked"] == 256
    assert experiment["robust_order_mismatches"] == []


def test_crossing_witnesses_are_monotone_and_oppose_each_other(experiment):
    profiles = experiment["profile_order"]
    def le(a, b):
        return set(b["corruption"]) <= set(a["corruption"]) and set(a["opportunity"]) <= set(b["opportunity"])
    left, right = experiment["crossing_indices"]
    for witness, i, j in ((experiment["left_witness"], left, right),
                          (experiment["right_witness"], right, left)):
        assert witness[i] > witness[j]
        assert all(witness[a] <= witness[b] for a, b in product(range(16), repeat=2)
                   if le(profiles[a], profiles[b]))
    assert experiment["tie_witness"] == [0] * 16


def test_all_mixed_source_pairs_match_independent_set_relation():
    from hyperethics.access import AccessInventory, AccessWitness
    from hyperethics.consent import canonical_model
    from hyperethics.formation import Conduct, Episode, Evidence, EvidenceState, History
    from hyperethics.formation_order import Aspect, Comparison, Snapshot
    from hyperethics.formative_case import FormativeCase
    from hyperethics.net_formation import (
        AspectComponent,
        ComparisonFrame,
        ComponentDirection,
        NetComparison,
        OpportunityComponent,
        net_comparison_report,
    )
    from hyperethics.opportunity_order import OpportunityComparison

    def e(value=True):
        return Evidence(EvidenceState.SUPPORTED if value else EvidenceState.REFUTED,
                        ("synthetic:finite-set-oracle",))
    sets = (frozenset(), frozenset({0}), frozenset({1}), frozenset({0, 1}))
    profiles = tuple(product(sets, repeat=2))
    histories = tuple(History(canonical_model(), "self-modeling-mind", scope,
                      baseline_uncorrupted=e(False), coverage_complete=e(),
                      episodes=(Episode("observation", 0, "inherited-practice", "open-system"),))
                      for scope in ("left", "right"))
    frame = ComparisonFrame(*(FormativeCase(h, Conduct("act", 1)) for h in histories),
                            "Two declared component domains")
    observations = []
    for history in histories:
        row = []
        for corruption, opportunity in profiles:
            snapshot = Snapshot(history, 0, tuple(Aspect(str(i), f"Aspect {i}") for i in range(2)),
                                tuple((str(i), e(i in corruption)) for i in range(2)),
                                tuple((str(i), e(False)) for i in range(2)))
            options = AccessInventory(history, "observation", "Declared options", tuple(
                AccessWitness(history, "observation", str(i), f"Option {i}",
                              means=e(i in opportunity), constraints_satisfied=e()) for i in range(2)), e())
            row.append((snapshot, options))
        observations.append(row)
    def le(a, b):
        return b[0] <= a[0] and a[1] <= b[1]
    for i, a in enumerate(profiles):
        for j, b in enumerate(profiles):
            left, right = observations[0][i], observations[1][j]
            components = (
                AspectComponent(frame, "corruption", "Declared corrupted aspects",
                                ComponentDirection.LOWER_PREFERRED, Comparison(left[0], right[0], e()),
                                "corruption", e(), e()),
                OpportunityComponent(frame, "opportunity", "Declared available options",
                                     ComponentDirection.HIGHER_PREFERRED,
                                     OpportunityComparison(left[1], right[1], e()), "practical", e(), e()),
            )
            expected = ("COMPONENTWISE_EQUAL" if le(a,b) and le(b,a) else
                        "LEFT_NO_WORSE" if le(b,a) else "RIGHT_NO_WORSE" if le(a,b) else "CROSSING")
            result = net_comparison_report(NetComparison(frame, components, e(), e()))
            assert result["whole_scope_relation"] == expected, (a,b)
