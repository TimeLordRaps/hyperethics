"""The love operator's object, base case and two orders, on synthetic worlds."""

import importlib.util
from fractions import Fraction as F
from pathlib import Path

import pytest


def load():
    path = Path(__file__).parents[1] / "scripts" / "love_operator_countermodels.py"
    spec = importlib.util.spec_from_file_location("love_operator_countermodels", path)
    module = importlib.util.module_from_spec(spec)
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


L = load()


def test_a_smaller_capacity_can_be_ordered_above_a_larger_one():
    world = L.opposite_orders_world()
    assert L.heavier(world, "large", "small")
    assert L.raises_more(world, "small", "large")
    assert L.orders_oppose(world, "small", "large")
    assert L.orders_oppose(world, "large", "small")


def test_the_opposed_pair_balances_under_the_giver_reading():
    world = L.opposite_orders_world()
    # 2 * 1/2 == 8 * 1/8: the proportional raise is larger by the inverse weight ratio.
    assert L.balance_by_giver(world, "small", "large") == 0
    assert L.balance_by_receiver(world, "small", "large") > 0


def test_the_two_balance_candidates_can_point_in_opposite_directions():
    world = L.disagreeing_balances_world()
    giver = L.balance_by_giver(world, "small", "large")
    receiver = L.balance_by_receiver(world, "small", "large")
    assert L.sign(giver) == -1 and L.sign(receiver) == 1


def test_the_base_case_needs_both_the_floor_and_consent():
    assert L.base_love(L.opposite_orders_world(), "small", "large")
    unconsented = L.unconsented_world()
    assert L.keeps_floor(unconsented, "small", "large")
    assert not L.base_love(unconsented, "small", "large")
    lowering = L.lowering_world()
    assert L.consented(lowering, "agent", "patient")
    assert not L.base_love(lowering, "agent", "patient")


def test_a_raise_without_consent_is_not_love_and_adds_no_raising_power():
    consented, unconsented = L.opposite_orders_world(), L.unconsented_world()
    assert L.raising_power(consented, "small") == F(1)
    assert L.raising_power(unconsented, "small") == 0
    assert L.love_depth(unconsented, "small", "large") == 0
    assert not L.absolute_love(unconsented, "small", "large")


def test_absolute_love_needs_a_beloved_who_raises_others():
    world = L.dead_end_world()
    assert L.base_love(world, "giver", "receiver")
    assert not L.absolute_love(world, "giver", "receiver")
    assert L.love_depth(world, "giver", "receiver") == 1


def test_the_recursion_carries_through_a_beloved_who_raises_a_third():
    world = L.opposite_orders_world()
    assert L.absolute_love(world, "small", "large")
    # small -> large is absolute, and large -> third holds at the base case.
    assert L.love_depth(world, "small", "large") == 2
    assert L.love_depth(world, "large", "third") == 1


def test_the_object_of_love_is_raised_by_absolute_love():
    world = L.opposite_orders_world()
    before = L.raising_power(world, "large")
    after = L.raising_power(L.after(world, "small", "large"), "large")
    assert after == before * F(3, 2)


def test_malformed_worlds_are_refused():
    with pytest.raises(ValueError):
        L.World("bad", {"a": F(0)}, {}, frozenset())
    with pytest.raises(ValueError):
        L.World("bad", {"a": F(1), "b": F(1)}, {("a", "b"): F(-1)}, frozenset())
    with pytest.raises(ValueError):
        L.World("bad", {"a": F(1)}, {("a", "a"): F(1, 2)}, frozenset())
    with pytest.raises(ValueError):
        L.World("bad", {"a": F(1)}, {}, frozenset({("a", "ghost")}))


def test_the_report_is_frame_and_names_what_it_does_not_establish():
    result = L.run_experiment()
    assert result["classification"] == "FRAME"
    assert result["cases"]["opposite_orders"]["orders_oppose"] is True
    assert result["cases"]["raise_without_consent"]["base_love"] == [False, True]
    assert len(result["not_established"]) == 4
