"""L2 capture: what it costs to pass a gate, and what the structure pays back.

The central function, `control_outlay`, is exact: it finds the least initial
budget that lets some order of purchases control a power. Exactness is only worth
claiming against an independent check, so most tests here replay the definition
literally -- every ordered sequence of purchases, played out one by one -- and
compare.
"""

from __future__ import annotations

import math
import random
from dataclasses import replace
from itertools import combinations

import pytest
from randomsys import (
    oracle_controlled,
    oracle_gate_cost,
    oracle_min_budget,
    random_governance,
)

from hyperethics.capture import (
    EXACT_PARTY_LIMIT,
    Attacker,
    control_outlay,
    controlled_by,
    gate_cost,
    replay,
    self_funding_bundle,
    shadow_margin,
    spread_relation,
    sustained_cost,
    topple_outlay,
    unbreakable,
)
from hyperethics.governance import Governance, Party, Power, gate_size
from hyperethics.ground import Status


def best_profit(system):
    """The largest income minus cost over every set of roots, by plain enumeration."""
    names = [p.name for p in system.parties]
    price = {p.name: p.price for p in system.parties}
    best = 0
    for size in range(1, len(names) + 1):
        for roots in combinations(names, size):
            income = sum(system.power(w).stake for w in oracle_controlled(system, roots))
            best = max(best, income - sum(price[r] for r in roots))
    return best


def pair(**kw) -> Governance:
    """A holder and one checker, each with its own power."""
    parties = (Party("A", price=kw.pop("price_a", 3)), Party("B", price=kw.pop("price_b", 5)))
    powers = (
        Power("act", "A", reach=("A", "B"), inhabited=("A", "B"), vetoes=("check",),
              stake=kw.pop("stake_act", 0), term=2),
        Power("check", "B", reach=("A", "B"), inhabited=("A", "B"), vetoes=("act",),
              stake=kw.pop("stake_check", 0), term=2),
    )
    return Governance("pair", parties, powers, amendment="act", **kw)


# --- the cost of a gate -----------------------------------------------------


def test_the_cost_of_a_gate_is_the_cheapest_cover():
    system = pair()
    assert gate_cost(system, "act") == 8  # both A and B must be bought


def test_a_commanded_checker_is_free_once_the_commander_is_bought():
    system = pair(controls=frozenset({("A", "B")}))
    assert gate_cost(system, "act") == 3


def test_an_incorruptible_party_makes_a_gate_unpayable():
    system = replace(pair(), parties=(Party("A", price=3), Party("B", price=math.inf)))
    assert gate_cost(system, "act") == math.inf


def test_a_cheaper_commander_beats_buying_the_holder():
    parties = (Party("A", price=9), Party("B", price=9), Party("boss", price=4))
    powers = (Power("act", "A"), Power("check", "B", vetoes=("act",)))
    system = Governance("g", parties, powers,
                        controls=frozenset({("boss", "A"), ("boss", "B")}))
    assert gate_cost(system, "act") == 4


def test_gate_cost_matches_a_brute_force_cover_on_random_systems():
    rng = random.Random(20261013)
    for _ in range(250):
        system = random_governance(rng)
        for power in system.powers:
            assert gate_cost(system, power.name) == oracle_gate_cost(system, power.name)


def test_controlled_by_follows_command_and_requires_the_whole_gate():
    system = pair()
    assert controlled_by(system, ("A",)) == ()
    assert controlled_by(system, ("A", "B")) == ("act", "check")
    commanded = pair(controls=frozenset({("A", "B")}))
    assert controlled_by(commanded, ("A",)) == ("act", "check")


def test_controlled_by_matches_a_plain_check_on_random_systems():
    rng = random.Random(20261014)
    for _ in range(250):
        system = random_governance(rng)
        captured = [p.name for p in system.parties if rng.random() < 0.5]
        assert list(controlled_by(system, tuple(captured))) == oracle_controlled(
            system, captured)


# --- profit from capture ------------------------------------------------------


def test_a_bundle_that_pays_for_itself_is_found():
    """A power whose stake exceeds the price of its whole gate."""
    prize = Governance("prize", (Party("A", price=1),),
                       (Power("tax", "A", stake=5),))
    found = self_funding_bundle(prize)
    assert found is not None
    assert found.roots == ("A",)
    assert found.powers == ("tax",)
    assert found.cost == 1 and found.income == 5


def test_break_even_is_not_profit():
    assert self_funding_bundle(pair(stake_act=4, stake_check=4)) is None  # cost 8, income 8


def test_no_profit_when_the_stakes_are_zero():
    rng = random.Random(3)
    for _ in range(100):
        system = random_governance(rng)
        zeroed = replace(system, powers=tuple(replace(w, stake=0) for w in system.powers))
        assert self_funding_bundle(zeroed) is None


def test_the_bundle_reported_is_genuinely_profitable_and_the_best_one():
    rng = random.Random(20261015)
    seen = 0
    for _ in range(250):
        system = random_governance(rng)
        found = self_funding_bundle(system)
        if found is None:
            continue
        seen += 1
        price = {p.name: p.price for p in system.parties}
        assert found.cost == sum(price[r] for r in found.roots)
        assert found.income == sum(system.power(w).stake for w in found.powers)
        assert set(found.powers) == set(oracle_controlled(system, found.roots))
        assert found.income > found.cost
        assert found.income - found.cost == best_profit(system)
    assert seen >= 20, "the generator must actually produce profitable systems"


def test_no_single_power_pays_for_itself_yet_a_bundle_does():
    """Why the rule looks at bundles: the shared checker is paid for once.

    Each of w1 and w2 costs 2 to take (its holder and the shared checker) and
    yields 1.8, so neither is profitable alone. Taking both costs 3 and yields
    3.6, because the checker is bought once and serves both.
    """
    parties = (Party("A"), Party("B"), Party("C"))
    powers = (
        Power("w1", "A", stake=1.8, vetoes=("cv",)),
        Power("w2", "B", stake=1.8, vetoes=("cv",)),
        Power("cv", "C", stake=0, vetoes=("w1", "w2")),
    )
    system = Governance("shared-checker", parties, powers)
    for name in ("w1", "w2"):
        assert gate_cost(system, name) > system.power(name).stake
    found = self_funding_bundle(system)
    assert found is not None
    assert found.cost < found.income


# --- silent spread ---------------------------------------------------------------


def test_an_exempt_unaided_power_lets_its_holder_extend_control_silently():
    parties = (Party("K"), Party("S1"), Party("S2"))
    power = Power("decree", "K", reach=("K", "S1", "S2"), inhabited=("K",))
    system = Governance("king", parties, (power,))
    assert spread_relation(system) == {("K", "S1"), ("K", "S2")}


def test_a_power_the_holder_is_bound_by_spreads_nothing():
    parties = (Party("K"), Party("S1"))
    power = Power("decree", "K", reach=("K", "S1"), inhabited=("K", "S1"))
    assert spread_relation(Governance("bound", parties, (power,))) == frozenset()


def test_a_checked_power_spreads_nothing_even_when_exempt():
    parties = (Party("K"), Party("S"), Party("C"))
    powers = (
        Power("decree", "K", reach=("K", "S"), inhabited=("K",)),
        Power("check", "C", vetoes=("decree",)),
    )
    assert spread_relation(Governance("checked", parties, powers)) == frozenset()


def test_spread_compounds_through_the_parties_it_reaches():
    parties = (Party("K"), Party("G"), Party("S"))
    powers = (
        Power("decree", "K", reach=("K", "G"), inhabited=("K",)),
        Power("rule", "G", reach=("G", "S"), inhabited=("G",)),
    )
    spread = spread_relation(Governance("cascade", parties, powers))
    assert ("K", "G") in spread and ("G", "S") in spread
    # K now commands G, so it can pass G's gate, and G's exempt reach becomes K's.
    assert ("K", "S") in spread


def test_a_boss_who_commands_the_holder_and_the_checker_inherits_the_spread():
    parties = tuple(Party(n) for n in ("boss", "H", "C", "S"))
    powers = (
        Power("act", "H", reach=("H", "S"), inhabited=("H",)),
        Power("check", "C", vetoes=("act",)),
    )
    system = Governance("g", parties, powers, controls=frozenset({("boss", "H"), ("boss", "C")}))
    assert ("boss", "S") in spread_relation(system)


def test_spread_only_adds_and_is_idempotent():
    rng = random.Random(20261016)
    for _ in range(250):
        system = random_governance(rng)
        spread = spread_relation(system)
        assert system.controls <= spread
        again = spread_relation(replace(system, controls=spread, declared=None))
        assert again == spread


def test_spread_matches_a_plain_fixpoint_on_random_systems():
    from randomsys import oracle_closure, oracle_need

    rng = random.Random(20261017)
    for _ in range(250):
        system = random_governance(rng)
        edges = set(system.controls)
        while True:
            grown = set(edges)
            for power in system.powers:
                exempt = [r for r in power.reach if r not in power.inhabited]
                need = oracle_need(system, power.name)
                for party in system.parties:
                    if need <= oracle_closure([party.name], edges):
                        grown |= {(party.name, y) for y in exempt if y != party.name}
            if grown == edges:
                break
            edges = grown
        assert spread_relation(system) == frozenset(edges)


# --- the exact outlay ----------------------------------------------------------------


def test_buying_a_gate_costs_the_sum_of_its_prices_without_reinvestment():
    out = control_outlay(pair(), "act", reinvest=False)
    assert out.amount == 8
    assert set(out.bought) == {"A", "B"}


def test_a_party_already_held_is_not_bought_again():
    out = control_outlay(pair(), "act", free=("A",), reinvest=False)
    assert out.amount == 5 and out.bought == ("B",)


def test_a_gate_already_inside_the_free_set_costs_nothing():
    out = control_outlay(pair(), "act", free=("A", "B"))
    assert out.amount == 0 and out.bought == ()


def test_an_unaided_prize_pays_for_the_purchase_that_follows():
    parties = (Party("P", price=1), Party("A", price=6))
    powers = (
        Power("prize", "P", stake=10),
        Power("act", "A"),
    )
    system = Governance("g", parties, powers)
    assert control_outlay(system, "act", reinvest=False).amount == 6
    funded = control_outlay(system, "act", reinvest=True)
    assert funded.amount == 1  # buy P (1), collect 10, then A is covered
    assert funded.bought == ("P", "A")


def test_the_outlay_is_infinite_when_a_needed_party_cannot_be_bought():
    system = replace(pair(), parties=(Party("A", price=3), Party("B", price=math.inf)))
    out = control_outlay(system, "act")
    assert out.amount == math.inf and out.bought == ()


def test_the_outlay_matches_every_purchase_order_played_out_on_random_systems():
    rng = random.Random(20261018)
    compared = finite = 0
    for _ in range(400):
        system = random_governance(rng, max_parties=4)
        for reinvest in (False, True):
            for power in system.powers:
                free = tuple(p.name for p in system.parties if rng.random() < 0.2)
                expected = oracle_min_budget(system, power.name, free, reinvest=reinvest)
                got = control_outlay(system, power.name, free=free, reinvest=reinvest).amount
                assert got == expected, (system, power.name, free, reinvest)
                compared += 1
                finite += expected != math.inf
    assert compared > 800 and finite > 400


def test_the_reported_purchase_order_is_affordable_and_controls_the_target():
    rng = random.Random(20261019)
    checked = 0
    for _ in range(300):
        system = random_governance(rng, max_parties=4)
        power = rng.choice(system.powers)
        out = control_outlay(system, power.name)
        if out.amount == math.inf:
            continue
        trace = replay(system, out)
        assert trace.toppled
        assert all(step.budget_before >= step.price for step in trace.steps)
        checked += 1
    assert checked > 100


def test_one_unit_less_is_not_enough():
    """Minimality: no order of purchases works on a budget below the reported outlay."""
    rng = random.Random(20261020)
    checked = 0
    for _ in range(300):
        system = random_governance(rng, max_parties=4)
        power = rng.choice(system.powers)
        out = control_outlay(system, power.name)
        if out.amount in (0, math.inf):
            continue
        smaller = oracle_min_budget(system, power.name, (), reinvest=True)
        assert smaller == out.amount
        # and replaying with a hair less must run dry
        with pytest.raises(ValueError, match="fund"):
            replay(system, replace(out, amount=out.amount - 1))
        checked += 1
    assert checked > 40


def test_reinvestment_never_hurts():
    rng = random.Random(20261021)
    for _ in range(300):
        system = random_governance(rng, max_parties=4)
        for power in system.powers:
            plain = control_outlay(system, power.name, reinvest=False).amount
            funded = control_outlay(system, power.name, reinvest=True).amount
            assert funded <= plain


def test_a_free_set_never_hurts():
    rng = random.Random(20261022)
    for _ in range(300):
        system = random_governance(rng, max_parties=4)
        power = rng.choice(system.powers)
        free = tuple(p.name for p in system.parties if rng.random() < 0.3)
        assert (control_outlay(system, power.name, free=free).amount
                <= control_outlay(system, power.name).amount)


def test_the_exact_analysis_refuses_a_system_too_large_to_enumerate():
    parties = tuple(Party(f"p{i}") for i in range(EXACT_PARTY_LIMIT + 1))
    system = Governance("big", parties, (Power("w", "p0"),), amendment="w")
    with pytest.raises(ValueError, match="group"):
        control_outlay(system, "w")
    with pytest.raises(ValueError, match="group"):
        gate_cost(system, "w")


def test_the_outlay_rejects_an_unknown_power_or_free_party():
    with pytest.raises(KeyError):
        control_outlay(pair(), "nowhere")
    with pytest.raises(KeyError):
        control_outlay(pair(), "act", free=("nobody",))


# --- the three attackers -----------------------------------------------------------------


def king() -> Governance:
    parties = (Party("K", price=7), Party("S", price=2))
    return Governance(
        "king", parties,
        (Power("decree", "K", reach=("K", "S"), inhabited=("K",), stake=3),),
        amendment="decree",
    )


def test_a_sovereign_falls_to_its_own_member_for_nothing_and_to_a_buyer_for_its_price():
    system = king()
    assert topple_outlay(system, Attacker.INSIDER).amount == 0
    assert topple_outlay(system, Attacker.BUYER).amount == 7
    assert topple_outlay(system, Attacker.FUNDED).amount == 7


def test_an_outsiders_standing_footholds_are_free_to_the_buyer():
    parties = (Party("K", price=7), Party("lord", price=5, member=False))
    powers = (Power("decree", "K"),)
    system = Governance("g", parties, powers, controls=frozenset({("lord", "K")}),
                        amendment="decree")
    assert topple_outlay(system, Attacker.BUYER).amount == 0
    assert set(topple_outlay(system, Attacker.BUYER).free) == {"lord", "K"}


def test_the_insider_may_be_a_coalition_up_to_the_collusion_bound():
    parties = (Party("A"), Party("B"), Party("C"))
    powers = (
        Power("act", "A", vetoes=("check",)),
        Power("check", "B", vetoes=("act",)),
        Power("audit", "C", vetoes=("act", "check")),
    )
    one = Governance("k1", parties, powers, collusion_bound=1, amendment="act")
    two = replace(one, name="k2", collusion_bound=2)
    assert topple_outlay(one, Attacker.INSIDER).amount > 0
    coalition = topple_outlay(two, Attacker.INSIDER)
    assert coalition.amount == 0
    assert coalition.free == ("A", "C") and coalition.bought == ("B",)
    # What pays for B is the stake on `audit`, collected the moment C is held.
    unfunded = replace(two, powers=tuple(replace(w, stake=0) for w in two.powers))
    assert topple_outlay(unfunded, Attacker.INSIDER).amount > 0


def test_toppling_needs_an_amendment_power_to_topple():
    with pytest.raises(ValueError, match="amendment"):
        topple_outlay(replace(king(), amendment=None), Attacker.BUYER)


def test_a_system_with_no_members_has_no_insider():
    parties = (Party("x", member=False),)
    system = Governance("g", parties, (Power("w", "x"),), amendment="w")
    assert topple_outlay(system, Attacker.INSIDER).amount == math.inf


def test_nothing_is_unbreakable_at_a_finite_price():
    verdict = unbreakable(pair())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness[0] in {a.value for a in Attacker}


def test_incorruptible_parties_hold_a_system_only_up_to_its_collusion_bound():
    parties = (Party("A", price=math.inf), Party("B", price=math.inf))
    powers = (Power("act", "A", vetoes=("check",)), Power("check", "B", vetoes=("act",)))
    system = Governance("g", parties, powers, collusion_bound=1, amendment="act")
    assert unbreakable(system).status is Status.HOLDS_IN_MODEL
    # Price is no defence against the members themselves once enough of them collude.
    colluding = replace(system, collusion_bound=2)
    verdict = unbreakable(colluding)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness[0] == "insider"


# --- laws of the economics ----------------------------------------------------------------


def test_a_pure_check_never_makes_a_system_cheaper_to_take():
    """Monotone in checks: a veto with no stake only adds to every gate it joins."""
    rng = random.Random(20261023)
    checked = 0
    for _ in range(250):
        system = random_governance(rng, max_parties=4, require_amendment=True)
        target = rng.choice(system.powers)
        holder = rng.choice(system.parties).name
        extra = Power("extra-check", holder, vetoes=(target.name,), stake=0, ex_ante=True)
        bigger = replace(system, powers=system.powers + (extra,))
        for power in system.powers:
            assert gate_size(bigger, power.name) >= gate_size(system, power.name)
            assert gate_cost(bigger, power.name) >= gate_cost(system, power.name)
        for attacker in Attacker:
            before = topple_outlay(system, attacker).amount
            after = topple_outlay(bigger, attacker).amount
            assert after >= before, (attacker, system)
            checked += 1
    assert checked > 500


def test_a_check_that_carries_a_stake_can_make_the_system_cheaper_to_take():
    """A check is a power, and a power with a prize on it is a lure.

    The extra veto keeps the buyer honest -- it raises what buying outright costs
    -- but its own stake funds the rest of the capture, so what a funded attacker
    needs falls.
    """
    parties = (Party("A", price=1), Party("B", price=1))
    powers = (
        Power("amend", "A", vetoes=("hold",)),
        Power("hold", "B", vetoes=("amend",), stake=0),
    )
    base = Governance("base", parties, powers, amendment="amend")
    lured = Governance(
        "lured", parties + (Party("C", price=1),),
        powers + (Power("prize", "C", vetoes=("amend",), stake=100),),
        amendment="amend",
    )
    assert topple_outlay(base, Attacker.BUYER).amount == 2
    assert topple_outlay(lured, Attacker.BUYER).amount == 3
    assert topple_outlay(base, Attacker.FUNDED).amount == 2
    assert topple_outlay(lured, Attacker.FUNDED).amount == 1


def test_adding_one_hidden_control_lowers_a_gate_by_at_most_one_root():
    rng = random.Random(20261024)
    lowered = 0
    for _ in range(300):
        system = random_governance(rng, max_parties=5)
        names = [p.name for p in system.parties]
        edge = (rng.choice(names), rng.choice(names))
        if edge[0] == edge[1]:
            continue
        hidden = replace(system, controls=system.controls | {edge}, declared=None)
        for power in system.powers:
            before, after = gate_size(system, power.name), gate_size(hidden, power.name)
            assert before - 1 <= after <= before
            lowered += after < before
    assert lowered > 10


def test_the_shadow_margin_is_the_hidden_control_a_system_can_absorb():
    ring = Governance(
        "ring",
        tuple(Party(n) for n in "ABCD"),
        tuple(
            Power(f"w{i}", "ABCD"[i], vetoes=(f"w{(i - 1) % 4}", f"w{(i - 2) % 4}"),
                  ex_ante=True)
            for i in range(4)
        ),
        collusion_bound=2, amendment="w0",
    )
    assert min(gate_size(ring, w.name) for w in ring.powers) == 3
    assert shadow_margin(ring) == 0
    assert shadow_margin(replace(ring, collusion_bound=1)) == 1
    empty = Governance("empty", (Party("A"),), ())
    assert shadow_margin(empty) == math.inf


def test_bounded_terms_make_sustained_control_cost_grow_and_unbounded_ones_do_not():
    bounded = pair()  # both powers have term 2
    assert sustained_cost(bounded, "act", 1) == gate_cost(bounded, "act")
    assert sustained_cost(bounded, "act", 2) == gate_cost(bounded, "act")
    assert sustained_cost(bounded, "act", 3) == 2 * gate_cost(bounded, "act")
    assert sustained_cost(bounded, "act", 10) == 5 * gate_cost(bounded, "act")
    forever = replace(bounded, powers=tuple(replace(w, term=None) for w in bounded.powers))
    costs = {sustained_cost(forever, "act", h) for h in (1, 5, 100)}
    assert costs == {gate_cost(forever, "act")}


def test_sustained_cost_rejects_a_bad_horizon():
    for bad in (0, -1, 1.5, True):
        with pytest.raises(ValueError, match="horizon"):
            sustained_cost(pair(), "act", bad)


def test_replay_shows_each_purchase_and_collection():
    parties = (Party("P", price=1), Party("A", price=6))
    system = Governance("g", parties, (Power("prize", "P", stake=10), Power("act", "A")))
    trace = replay(system, control_outlay(system, "act"))
    assert [s.party for s in trace.steps] == ["P", "A"]
    assert trace.start == 1
    assert trace.steps[0].harvested == 10 and trace.steps[0].newly_controlled == ("prize",)
    assert trace.steps[1].budget_before == 10
    assert trace.toppled
