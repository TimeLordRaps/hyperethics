"""The love operator's object, base case and two orders, on synthetic worlds."""

import importlib.util
import sys
from fractions import Fraction as F
from itertools import product
from pathlib import Path

import pytest


def load():
    path = Path(__file__).parents[1] / "scripts" / "love_operator_countermodels.py"
    spec = importlib.util.spec_from_file_location("love_operator_countermodels", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


L = load()


def test_a_smaller_capacity_can_be_ordered_above_a_larger_one():
    world = L.opposite_orders_world()
    assert L.heavier(world, "large", "small")
    assert L.proportionately_more(world, "small", "large")
    assert L.adds_more(world, "small", "large")
    assert L.orders_oppose(world, "small", "large")
    assert L.orders_oppose(world, "large", "small")


def test_balance_is_measured_at_the_receiver():
    world = L.opposite_orders_world()
    # small adds 8 * 1/2 = 4 to large; large adds 2 * 1/8 = 1/4 to small.
    assert L.contribution(world, "small", "large") == 4
    assert L.contribution(world, "large", "small") == F(1, 4)
    assert L.balance(world, "small", "large") == F(15, 4)


def test_a_smaller_capacity_balances_a_larger_one_by_raising_it_proportionately_less():
    world = L.balanced_world()
    assert L.balance(world, "small", "large") == 0
    assert L.proportionately_more(world, "large", "small")
    # 1/16 against 1/4: smaller by exactly the ratio of the weights, 2 to 8.
    ratio = world.lift_of("small", "large") / world.lift_of("large", "small")
    assert ratio == world.weight["small"] / world.weight["large"]


def test_raising_the_larger_proportionately_at_least_as_much_always_puts_the_smaller_above():
    """A consequence of measuring at the receiver, checked over a grid."""
    weights = [F(1), F(2), F(3), F(8)]
    lifts = [F(0), F(1, 8), F(1, 4), F(1, 2), F(1)]
    for w_small, w_large, up, down in product(weights, weights, lifts, lifts):
        if w_small >= w_large or up < down or up == 0:
            continue
        world = L.World("grid", {"s": w_small, "l": w_large},
                        {("s", "l"): up, ("l", "s"): down},
                        frozenset({("l", "s"), ("s", "l")}))
        assert L.adds_more(world, "s", "l")
        assert L.orders_oppose(world, "s", "l")


def test_the_receiver_and_giver_readings_can_point_in_opposite_directions():
    world = L.disagreeing_balances_world()
    assert L.sign(L.balance(world, "small", "large")) == 1
    assert L.sign(L.balance_by_giver(world, "small", "large")) == -1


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
    assert L.raising_power(consented, "small") == 4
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
    assert L.love_depth(world, "small", "large") == 2
    assert L.love_depth(world, "large", "third") == 1


def test_the_object_of_love_grows_with_the_raise():
    world = L.opposite_orders_world()
    before = L.raising_power(world, "large")
    assert before == F(5, 4)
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
    assert result["balance_reading"].startswith("receiver")
    assert result["cases"]["opposite_orders"]["orders_oppose"] is True
    assert result["cases"]["balanced"]["balance"] == "0"
    assert result["cases"]["raise_without_consent"]["base_love"] == [False, True]
    assert len(result["not_established"]) == 4
