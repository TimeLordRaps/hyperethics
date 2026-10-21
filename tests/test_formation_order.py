"""Partial comparisons must agree with all compatible concrete assignments."""

from dataclasses import replace
from itertools import product

import pytest

from hyperethics.consent import canonical_model
from hyperethics.formation import Evidence, EvidenceState, History, assess_history
from hyperethics.formation_order import (
    Aspect,
    Comparison,
    Order,
    Snapshot,
    compare_snapshots,
    trajectory_report,
)
from hyperethics.will import InvariantSource, WillProfile

S = EvidenceState


def evidence(state=S.SUPPORTED):
    return Evidence(state, ("synthetic:order-fixture",))


def history():
    return History(canonical_model(), "self-modeling-mind", "synthetic interval",
                   baseline_uncorrupted=evidence(S.REFUTED), coverage_complete=evidence())


def snapshot(states=(S.REFUTED, S.REFUTED), *, position=0, exposure=None, **kwargs):
    aspects = tuple(Aspect(str(i), f"declared aspect {i}") for i in range(len(states)))
    return Snapshot(
        history(), position, aspects,
        tuple((a.key, evidence(s)) for a, s in zip(aspects, states)),
        tuple((a.key, evidence(s)) for a, s in zip(aspects, exposure or states)),
        **kwargs,
    )


def compare(left, right, basis=None):
    # Independent observations at different declared positions. A single
    # coordinate cannot vary independently of itself, even when unknown.
    right = replace(right, position=left.position + 1)
    return compare_snapshots(Comparison(left, right, evidence() if basis is None else basis))


def test_fewer_corrupted_aspects_and_less_exposure_are_separate_orders():
    left = snapshot((S.REFUTED, S.REFUTED), exposure=(S.SUPPORTED, S.SUPPORTED))
    right = snapshot((S.SUPPORTED, S.REFUTED), exposure=(S.REFUTED, S.REFUTED))
    result = compare(left, right)
    assert result.corruption.order is Order.LESS_AFFECTED
    assert result.exposure.order is Order.MORE_AFFECTED


def test_same_count_different_aspects_is_incomparable_not_equal():
    result = compare(snapshot((S.SUPPORTED, S.REFUTED)),
                     snapshot((S.REFUTED, S.SUPPORTED)))
    assert result.corruption.order is Order.INCOMPARABLE


def test_unknown_can_still_allow_a_decisive_incomparable_witness():
    left = snapshot((S.SUPPORTED, S.REFUTED, S.UNKNOWN))
    right = snapshot((S.REFUTED, S.SUPPORTED, S.UNKNOWN))
    assert compare(left, right).corruption.order is Order.INCOMPARABLE


def test_unknown_does_not_become_equal_or_absent():
    result = compare(snapshot((S.UNKNOWN,)), snapshot((S.UNKNOWN,)))
    assert result.corruption.order is Order.UNKNOWN
    assert set(result.corruption.possible) == {Order.EQUAL, Order.LESS_AFFECTED, Order.MORE_AFFECTED}


def concrete_order(left, right):
    lset = {i for i, flag in enumerate(left) if flag}
    rset = {i for i, flag in enumerate(right) if flag}
    if lset == rset:
        return Order.EQUAL
    if lset < rset:
        return Order.LESS_AFFECTED
    if rset < lset:
        return Order.MORE_AFFECTED
    return Order.INCOMPARABLE


def completions(states):
    choices = {S.SUPPORTED: (True,), S.REFUTED: (False,), S.UNKNOWN: (False, True)}
    return tuple(product(*(choices[s] for s in states)))


def test_all_three_aspect_partial_profiles_against_independent_enumeration():
    states = (S.SUPPORTED, S.REFUTED, S.UNKNOWN)
    profiles = {x: snapshot(x) for x in product(states, repeat=3)}
    for left, right in product(profiles, repeat=2):
        expected = {concrete_order(a, b) for a in completions(left) for b in completions(right)}
        actual = compare(profiles[left], profiles[right]).corruption
        assert set(actual.possible) == expected
        assert actual.order == (next(iter(expected)) if len(expected) == 1 else Order.UNKNOWN)


@pytest.mark.parametrize("state,expected", [
    (S.UNKNOWN, Order.UNKNOWN), (S.CONFLICTED, Order.CONFLICTED),
    (S.REFUTED, Order.NOT_COMPARABLE),
])
def test_comparability_is_not_inferred_from_matching_names(state, expected):
    left, right = snapshot(), snapshot()
    result = compare_snapshots(Comparison(left, right, evidence(state)))
    assert result.corruption.order is expected
    assert result.corruption.possible == ()


def test_conflict_is_not_an_unknown_completion():
    result = compare(snapshot((S.CONFLICTED,)), snapshot((S.REFUTED,)))
    assert result.corruption.order is Order.CONFLICTED
    assert result.corruption.possible == ()


def test_definition_change_invalidates_comparison_even_if_keys_match():
    left = snapshot((S.REFUTED,))
    right = replace(left, aspects=(Aspect("0", "a different meaning"),))
    with pytest.raises(ValueError, match="aspect"):
        Comparison(left, right, evidence())


def test_permutation_and_renaming_preserve_order():
    left, right = snapshot((S.SUPPORTED, S.REFUTED)), snapshot((S.SUPPORTED, S.SUPPORTED))
    permuted = replace(left, aspects=left.aspects[::-1], corruption=left.corruption[::-1],
                       exposure=left.exposure[::-1])
    assert compare(left, right).corruption == compare(permuted, right).corruption
    renamed_left = replace(left, aspects=(Aspect("a", "A"), Aspect("b", "B")),
                           corruption=(("a", evidence()), ("b", evidence(S.REFUTED))),
                           exposure=(("a", evidence()), ("b", evidence(S.REFUTED))))
    renamed_right = replace(renamed_left, corruption=(("a", evidence()), ("b", evidence())))
    assert compare(left, right).corruption == compare(renamed_left, renamed_right).corruption


def test_current_recovery_does_not_rewrite_historical_preservation():
    before = snapshot((S.SUPPORTED, S.REFUTED), position=1)
    after = snapshot((S.REFUTED, S.REFUTED), position=2)
    report = trajectory_report(Comparison(before, after, evidence()))
    assert report["restored_aspects"] == ["0"]
    assert report["current_uncorrupted"] == "SUPPORTED"
    assert report["historical_preservation"] == "REFUTED"
    assert report["causal_explanation"] == "UNKNOWN"
    assert assess_history(after.history).innocence is S.REFUTED


def test_recovery_and_new_corruption_can_coexist():
    before = snapshot((S.SUPPORTED, S.REFUTED), position=1)
    after = snapshot((S.REFUTED, S.SUPPORTED), position=2)
    report = trajectory_report(Comparison(before, after, evidence()))
    assert report["restored_aspects"] == ["0"]
    assert report["newly_corrupted_aspects"] == ["1"]
    assert report["corruption_order"] == "INCOMPARABLE"


@pytest.mark.parametrize("state", [S.UNKNOWN, S.REFUTED, S.CONFLICTED])
def test_unsupported_comparison_cannot_claim_recovery(state):
    before, after = snapshot((S.SUPPORTED,), position=1), snapshot((S.REFUTED,), position=2)
    report = trajectory_report(Comparison(before, after, evidence(state)))
    assert report["restored_aspects"] == []
    assert report["newly_corrupted_aspects"] == []


def test_trajectory_requires_same_history_and_forward_order():
    before, after = snapshot(position=1), snapshot(position=2)
    with pytest.raises(ValueError, match="earlier"):
        trajectory_report(Comparison(after, before, evidence()))
    changed = replace(after, history=replace(after.history, scope="other interval"))
    with pytest.raises(ValueError, match="history"):
        trajectory_report(Comparison(before, changed, evidence()))


def test_will_binding_reaches_the_existing_entity_to_mind_relation():
    profile = WillProfile("deciding-program", InvariantSource.EXTERNALLY_SOURCED, False)
    before = snapshot(position=1, will_profile=profile)
    after = snapshot(position=2, will_profile=replace(profile, invariant_source=InvariantSource.SELF_SOURCED))
    report = trajectory_report(Comparison(before, after, evidence()))
    assert report["invariant_source_changed"] == "SUPPORTED"
    assert report["current_uncorrupted"] == "SUPPORTED"
    assert report["causal_explanation"] == "UNKNOWN"


def test_external_will_source_is_not_corruption():
    profile = WillProfile("deciding-program", InvariantSource.EXTERNALLY_SOURCED, True)
    before, after = snapshot(position=1, will_profile=profile), snapshot(position=2, will_profile=profile)
    report = trajectory_report(Comparison(before, after, evidence()))
    assert report["current_uncorrupted"] == "SUPPORTED"
    assert report["invariant_source_changed"] == "REFUTED"


def test_will_of_another_entity_cannot_be_assigned_to_this_mind():
    wrong = WillProfile("nonlinguistic-subject", InvariantSource.SELF_SOURCED, True)
    with pytest.raises(ValueError, match="medium"):
        snapshot(will_profile=wrong)


def test_incomplete_or_duplicate_axis_findings_are_rejected():
    value = snapshot()
    with pytest.raises(ValueError):
        replace(value, corruption=value.corruption[:1])
    with pytest.raises(ValueError):
        replace(value, exposure=value.exposure + value.exposure[:1])


def test_no_truth_coercion_for_orders_and_comparison_results():
    with pytest.raises(TypeError):
        bool(Order.UNKNOWN)
    with pytest.raises(TypeError):
        bool(compare(snapshot(), snapshot()))


def test_same_unknown_coordinate_is_reflexive_without_inventing_membership():
    value = snapshot((S.UNKNOWN,))
    result = compare_snapshots(Comparison(value, value, evidence()))
    assert result.corruption.order is Order.EQUAL
    assert value.corruption[0][1].state is S.UNKNOWN


def test_incompatible_findings_at_same_coordinate_are_conflicted():
    left, right = snapshot((S.SUPPORTED,)), snapshot((S.REFUTED,))
    result = compare_snapshots(Comparison(left, right, evidence()))
    assert result.corruption.order is Order.CONFLICTED


def test_snapshot_cannot_silently_contradict_preserved_history():
    h = replace(history(), baseline_uncorrupted=evidence())
    before = replace(snapshot((S.REFUTED,), position=1), history=h)
    after = replace(snapshot((S.SUPPORTED,), position=2), history=h)
    report = trajectory_report(Comparison(before, after, evidence()))
    assert report["history_consistency"] == "CONFLICTED"
    assert report["current_uncorrupted"] == "REFUTED"
    assert report["historical_preservation"] == "SUPPORTED"


def test_thousand_aspect_unknown_profiles_do_not_enumerate_full_sets():
    left = snapshot((S.UNKNOWN,) * 1000)
    result = compare(left, replace(left, position=1)).corruption
    assert result.order is Order.UNKNOWN
    assert set(result.possible) == {
        Order.EQUAL, Order.LESS_AFFECTED, Order.MORE_AFFECTED, Order.INCOMPARABLE,
    }
