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
    two = {"a": F(1), "b": F(1)}
    with pytest.raises(ValueError):
        L.World("bad", two, {("a", "b"): F(1, 2)}, frozenset(), ability={"a": F(1, 4)})
    with pytest.raises(ValueError):
        L.World("bad", two, {}, frozenset(), ability={"a": F(-1)})
    with pytest.raises(ValueError):
        L.World("bad", two, {}, frozenset(), resonance={("a", "b"): F(3, 2)})


def test_those_who_receive_alike_and_decide_differently_part_into_source_and_sink():
    world = L.flows_world()
    for entity in ("returner", "keeper", "unable"):
        assert L.received(world, entity) == 2
    assert L.net_flow(world, "returner") == 1
    assert L.net_flow(world, "keeper") == F(-7, 4)
    assert L.net_flow(world, "elder") == F(11, 4)
    assert [L.role(world, e) for e in ("elder", "returner", "keeper")] == ["source", "source", "sink"]


def test_use_of_ability_judges_only_what_was_decided():
    world = L.flows_world()
    assert L.use_of_ability(world, "elder") == 1
    assert L.use_of_ability(world, "returner") == F(3, 7)
    assert L.use_of_ability(world, "keeper") == F(1, 28)
    # Net flow calls an entity that can give nothing a sink; use of ability does not judge it.
    assert L.role(world, "unable") == "sink"
    assert L.use_of_ability(world, "unable") is None
    assert L.use_of_ability(L.opposite_orders_world(), "small") is None


def test_use_of_ability_is_undefined_where_nobody_consents():
    base = L.flows_world()
    closed = L.World("closed", base.weight, {}, frozenset(), ability=base.ability)
    assert L.use_of_ability(closed, "keeper") is None


def test_receiving_raises_the_ease_and_leaves_the_decision_where_it_was():
    world = L.flows_world()
    later = L.after(world, "elder", "keeper")
    assert world.ability["keeper"] == F(1, 2) and later.ability["keeper"] == F(3, 4)
    assert L.offered_power(world, "keeper") == F(1, 4)
    assert L.offered_power(later, "keeper") == F(3, 8)
    assert L.use_of_ability(later, "keeper") == L.use_of_ability(world, "keeper") == F(1, 28)


def test_love_counted_where_it_lands_favours_the_one_who_gives_to_kin():
    world = L.resonance_world()
    assert L.offered_power(world, "insider") == L.offered_power(world, "bridger") == 2
    assert L.use_of_ability(world, "insider") == L.use_of_ability(world, "bridger") == F(1, 3)
    assert L.raising_power(world, "insider") == 2
    assert L.raising_power(world, "bridger") == F(1, 2)
    assert L.landing_share(world, "insider") == 1
    assert L.landing_share(world, "bridger") == F(1, 4)


def test_the_gap_between_kin_and_stranger_compounds():
    world = L.resonance_world()
    kin = L.after(world, "insider", "kin")
    stranger = L.after(world, "bridger", "stranger")
    assert kin.weight["kin"] == 6 and stranger.weight["stranger"] == F(9, 2)
    assert kin.ability["kin"] == F(3, 4) and stranger.ability["stranger"] == F(9, 16)


def test_the_love_network_conserves_what_flows():
    world = L.flows_world()
    edges = L.flow_edges(world)
    assert len(edges) == 6
    total = sum(edges.values())
    assert total == F(33, 4)
    assert total == sum(L.raising_power(world, e) for e in world.weight)
    assert total == sum(L.received(world, e) for e in world.weight)
    assert sum(L.net_flow(world, e) for e in world.weight) == 0


def test_phases_reproduce_the_resonance_world():
    base = L.resonance_world()
    phased = L.with_phases(base, L.RESONANCE_PHASES)
    for agent in base.weight:
        for patient in base.weight:
            if agent != patient:
                assert L.contribution(phased, agent, patient) == L.contribution(base, agent, patient)


def test_resonance_oscillates_and_averages_one_half_over_a_turn():
    rows = L.oscillation(12)
    resonance = [F(row["stranger_resonance"]) for row in rows]
    assert resonance[:6] == [F(1, 4), F(0), F(1, 4), F(3, 4), F(1), F(3, 4)]
    assert resonance[6:] == resonance[:6]
    assert sum(resonance[:6]) / 6 == F(1, 2)
    assert [F(row["bridger_lands"]) for row in rows[:6]] == [F(1, 2), 0, F(1, 2), F(3, 2), 2, F(3, 2)]
    assert all(F(row["insider_lands"]) == 2 for row in rows)


def test_local_coherence_without_global_coherence_is_an_in_group():
    base = L.resonance_world()
    phases = L.phases_at(L.RESONANCE_PHASES, L.RESONANCE_FREQUENCY, 1)
    world = L.with_phases(base, phases)
    assert L.local_coherence(world, phases, "insider") == 1
    assert L.local_coherence(world, phases, "bridger") == 0
    assert L.global_coherence(phases) == F(1, 4)
    assert ("bridger", "stranger") in L.flow_edges(world)
    in_phase = L.phases_at(L.RESONANCE_PHASES, L.RESONANCE_FREQUENCY, 4)
    assert L.global_coherence(in_phase) == 1


def test_something_over_nothing_and_nothing_over_nothing_are_kept_apart():
    assert L.ratio(F(1), F(0)) == L.UNDEFINED
    assert L.ratio(F(0), F(0)) == L.INDETERMINATE
    assert L.ratio(F(0), F(2)) == 0
    world = L.unrequited_world()
    assert L.return_ratio(world, "admirer") == L.UNDEFINED
    assert L.return_ratio(world, "beloved") == 0
    assert L.return_ratio(world, "stranger") == L.INDETERMINATE
    # One who can offer nothing offered nothing: nothing over nothing, not zero.
    assert L.ability_case(L.flows_world(), "unable") == L.INDETERMINATE
    assert L.ability_case(L.flows_world(), "keeper") == F(1, 28)
    assert L.ability_case(L.opposite_orders_world(), "small") is None


def test_unrequited_and_unconditional_love_each_have_a_separate_non_consensual_kind():
    world = L.unrequited_world()
    assert L.love_kinds(world, "admirer", "beloved") == ("unconditional", "unrequited")
    assert L.love_kinds(world, "admirer", "stranger") == (
        "non-consensual unconditional", "non-consensual unrequited")
    assert L.love_kinds(L.opposite_orders_world(), "small", "large") == ("unconditional", "requited")
    assert L.love_kinds(L.lowering_world(), "agent", "patient") == ()
    # Only the consented kind counts: 4 * 1/4 for the beloved, nothing for the stranger.
    assert L.raising_power(world, "admirer") == 1
    assert L.received(world, "stranger") == 0


def test_the_nine_combinations_of_giving_and_receiving_each_have_a_witness():
    world = L.types_world()
    assert len(L.TYPE_NAMES) == len(L.GIVING) * len(L.RECEIVING) == 9
    assert {L.love_type(world, e) for e in world.weight} == set(L.TYPE_NAMES.values())
    expected = {
        "partner": "provider and receiver", "admirer": "unrequited giver",
        "sealed": "giver love cannot reach", "keeper": "keeper", "withdrawn": "withdrawn",
        "closed": "closed", "dependent": "dependent", "neglected": "neglected", "apart": "out of reach",
    }
    for entity, name in expected.items():
        assert L.love_type(world, entity) == name
    assert L.return_ratio(world, "admirer") == L.UNDEFINED
    assert L.return_ratio(world, "withdrawn") == L.INDETERMINATE
    assert L.return_ratio(world, "keeper") == 0


def test_under_the_multiplicative_reading_whoever_gives_nothing_cannot_receive():
    world = L.multiplicative(L.types_world())
    assert {L.love_type(world, e) for e in world.weight} == {
        "provider and receiver", "unrequited giver", "giver love cannot reach", "closed", "out of reach"}
    assert L.love_type(world, "keeper") == "closed"
    assert L.love_type(world, "dependent") == "out of reach"
    # A first gift to one who has not yet given lands nowhere; a returned one lands.
    pair, half = {"giver": F(4), "receiver": F(4)}, {"giver": F(1, 2), "receiver": F(1, 2)}
    consents = frozenset({("giver", "receiver"), ("receiver", "giver")})
    first = L.World("first", pair, {("giver", "receiver"): F(1, 4)}, consents, ability=half)
    assert L.contribution(first, "giver", "receiver") == 1
    assert L.contribution(L.multiplicative(first), "giver", "receiver") == 0
    returned = L.World("returned", pair, {("giver", "receiver"): F(1, 4), ("receiver", "giver"): F(1, 4)},
                       consents, ability=half)
    assert L.contribution(L.multiplicative(returned), "giver", "receiver") == F(1, 2)
    with pytest.raises(ValueError):
        L.multiplicative(L.opposite_orders_world())


def test_counted_where_it_lands_the_multiplicative_reading_makes_the_most_generous_a_sink():
    plain = L.flows_world()
    strict = L.multiplicative(plain)
    assert L.role(plain, "elder") == "source" and L.role(plain, "keeper") == "sink"
    assert L.net_flow(strict, "elder") == F(-37, 28) and L.role(strict, "elder") == "sink"
    assert L.net_flow(strict, "keeper") == F(5, 28) and L.role(strict, "keeper") == "source"
    # The decisions did not change: the elder still offers everything, the keeper a 28th.
    assert L.offered_power(strict, "elder") == 5
    assert L.use_of_ability(strict, "elder") == 1 and L.use_of_ability(strict, "keeper") == F(1, 28)
    assert L.received(strict, "unable") == 0
    assert L.return_ratio(strict, "unable") == L.INDETERMINATE
    assert sum(L.net_flow(strict, e) for e in strict.weight) == 0
    spared = L.multiplicative(plain, spare_the_unable=True)
    assert L.received(spared, "unable") == 2
    assert L.role(spared, "elder") == "sink"


def test_love_is_a_difference_between_a_state_and_the_one_after_it():
    for world in (L.flows_world(), L.resonance_world(), L.unrequited_world()):
        for agent in world.weight:
            for patient in world.weight:
                if agent != patient:
                    assert L.change_made(world, agent, patient) == L.contribution(world, agent, patient)


def test_the_rhythm_components_are_the_six_components_of_a_legacy_will():
    from hyperethics.legacy_will import Component

    assert L.WILL_COMPONENTS == tuple(component.value for component in Component)
    assert set(L.MOVED_BY_LOVE) < set(L.WILL_COMPONENTS)
    assert "invariant" not in L.MOVED_BY_LOVE


def test_a_rhythm_at_one_shared_phase_reproduces_the_single_phase_resonance():
    for gap in range(6):
        left = {component: 0 for component in L.WILL_COMPONENTS}
        right = {component: gap for component in L.WILL_COMPONENTS}
        assert L.rhythm_resonance(left, right) == L.phase_resonance(0, gap)


def test_care_closes_the_gap_in_present_and_variable_will_and_leaves_invariant_will():
    rows = L.rhythm_report(4)
    assert [F(row["drifted_resonance"]) for row in rows] == [F(3, 4), F(11, 12), 1, 1, 1]
    assert [F(row["opposed_resonance"]) for row in rows] == [F(7, 12), F(3, 4), F(5, 6), F(5, 6), F(5, 6)]
    assert all(row["opposed_invariant"] == 3 for row in rows)
    # Where nothing is given, nothing is pulled.
    base = L.rhythm_world()
    silent = L.World("silent", base.weight, {}, base.consents, base.ability)
    assert L.care_rounds(silent, L.RHYTHMS, 3)[-1] == L.RHYTHMS


def test_a_romantic_love_reads_a_component_that_a_love_without_one_does_not():
    assert L.dimension_reading() == {
        "neither": "1", "romantic": "6/7", "romantic_and_sexual": "7/8", "sexual": "1"}


def test_the_report_is_frame_and_names_what_it_does_not_establish():
    result = L.run_experiment()
    assert result["classification"] == "FRAME"
    assert result["balance_reading"].startswith("receiver")
    assert result["cases"]["opposite_orders"]["orders_oppose"] is True
    assert result["cases"]["balanced"]["balance"] == "0"
    assert result["cases"]["raise_without_consent"]["base_love"] == [False, True]
    assert result["flows"]["keeper"]["role"] == "sink"
    assert result["flows"]["unable"]["use_of_ability"] is None
    assert result["resonance"]["kin_after"] == "6"
    assert len(result["network"]["oscillation"]) == 6
    assert result["kinds"]["admirer->stranger"] == ["non-consensual unconditional", "non-consensual unrequited"]
    assert result["types"]["plain"]["keeper"] == "keeper"
    assert result["types"]["multiplicative"]["keeper"] == "closed"
    assert result["multiplicative"]["strict"]["elder"]["role"] == "sink"
    assert result["flows"]["unable"]["ability_case"] == "indeterminate"
    assert result["rhythms"]["care"][2]["opposed_resonance"] == "5/6"
    assert len(result["not_established"]) == 10
