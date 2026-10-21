"""L2 structure: parties, powers, control, and the gates between a party and a power.

These tests cover the data half of the governance layer. The rule itself, and the
marks it is made of, are tested in `test_corruption.py`; the economics of
capturing a gate are tested in `test_capture.py`.
"""

from __future__ import annotations

import math
import random
from dataclasses import replace
from fractions import Fraction

import pytest
from randomsys import oracle_closure, oracle_gate_size, oracle_need, random_governance

from hyperethics.governance import (
    Governance,
    Party,
    Power,
    checking_powers,
    control_closure,
    externally_controlled,
    gate_need,
    gate_size,
    observed,
    undeclared_controls,
    vetoers,
)


def duo() -> Governance:
    """Two parties holding mutual vetoes: the smallest system with a real gate."""
    return Governance(
        "duo",
        parties=(Party("A"), Party("B")),
        powers=(
            Power("legislate", "A", reach=("A", "B"), inhabited=("A", "B"),
                  vetoes=("judge",), ex_ante=True, term=2),
            Power("judge", "B", reach=("A", "B"), inhabited=("A", "B"),
                  vetoes=("legislate",), ex_ante=True, term=2),
        ),
        amendment="legislate",
    )


# --- construction and validation --------------------------------------------


def test_a_system_builds_and_is_hashable():
    system = duo()
    assert system.party("A").name == "A"
    assert system.power("judge").holder == "B"
    assert hash(system) == hash(duo())
    assert {system: 1}[duo()] == 1


def test_prices_and_stakes_accept_exact_rationals_and_infinity():
    Party("exact", price=Fraction(1, 3))
    Party("incorruptible", price=math.inf)
    Power("p", "A", stake=Fraction(5, 2))


BAD_PARTIES = [
    (lambda: Party("  "), ValueError, "nonempty"),
    (lambda: Party("a", price=-1), ValueError, "nonnegative"),
    (lambda: Party("a", price=math.nan), ValueError, "NaN"),
    (lambda: Party("a", price=True), TypeError, "real number"),
    (lambda: Party("a", price="1"), TypeError, "real number"),
    (lambda: Party("a", member=1), TypeError, "bool"),
]


@pytest.mark.parametrize("build,error,message", BAD_PARTIES)
def test_a_party_rejects_malformed_fields(build, error, message):
    with pytest.raises(error, match=message):
        build()


BAD_POWERS = [
    (lambda: Power("", "A"), ValueError, "nonempty"),
    (lambda: Power("p", " "), ValueError, "nonempty"),
    (lambda: Power("p", "A", reach=["A"]), TypeError, "tuple"),
    (lambda: Power("p", "A", reach=("A", "A")), ValueError, "repeat"),
    (lambda: Power("p", "A", reach=("A",), inhabited=("B",)), ValueError, "within reach"),
    (lambda: Power("p", "A", vetoes=("q", "q")), ValueError, "repeat"),
    (lambda: Power("p", "A", stake=-1), ValueError, "nonnegative"),
    (lambda: Power("p", "A", stake=math.inf), ValueError, "finite"),
    (lambda: Power("p", "A", term=0), ValueError, "positive"),
    (lambda: Power("p", "A", term=True), ValueError, "positive"),
    (lambda: Power("p", "A", ex_ante=1), TypeError, "bool"),
    (lambda: Power("p", "A", irreversible="no"), TypeError, "bool"),
]


@pytest.mark.parametrize("build,error,message", BAD_POWERS)
def test_a_power_rejects_malformed_fields(build, error, message):
    with pytest.raises(error, match=message):
        build()


def test_a_system_rejects_dangling_references():
    parties = (Party("A"), Party("B"))
    ok = Power("p", "A", reach=("A",), inhabited=("A",))

    def build(**kw):
        base = {"name": "g", "parties": parties, "powers": (ok,)}
        base.update(kw)
        return Governance(**base)

    build()
    with pytest.raises(ValueError, match="at least one party"):
        build(parties=())
    with pytest.raises(ValueError, match="party names"):
        build(parties=(Party("A"), Party("A")))
    with pytest.raises(ValueError, match="power names"):
        build(powers=(ok, ok))
    with pytest.raises(ValueError, match="holder"):
        build(powers=(Power("p", "Z"),))
    with pytest.raises(ValueError, match="reach"):
        build(powers=(Power("p", "A", reach=("Z",)),))
    with pytest.raises(ValueError, match="vetoes"):
        build(powers=(Power("p", "A", vetoes=("nope",)),))
    with pytest.raises(ValueError, match="controls"):
        build(controls=frozenset({("A", "Z")}))
    with pytest.raises(ValueError, match="declared"):
        build(controls=frozenset({("A", "B")}), declared=frozenset({("B", "A")}))
    with pytest.raises(ValueError, match="collusion_bound"):
        build(collusion_bound=0)
    with pytest.raises(ValueError, match="collusion_bound"):
        build(collusion_bound=True)
    with pytest.raises(ValueError, match="max_term"):
        build(max_term=0)
    with pytest.raises(ValueError, match="amendment"):
        build(amendment="nope")
    with pytest.raises(TypeError, match="frozenset"):
        build(controls={("A", "B")})


def test_a_power_may_name_itself_as_its_own_check():
    """That is how a self-judging power is written down, so it must be expressible."""
    Governance("g", (Party("A"),), (Power("p", "A", vetoes=("p",)),))


def test_lookups_reject_unknown_names():
    system = duo()
    for lookup in (system.party, system.power):
        with pytest.raises(KeyError):
            lookup("nowhere")


# --- control ----------------------------------------------------------------


def chain() -> Governance:
    """A commands B commands C; D commands itself and A; E stands alone."""
    parties = tuple(Party(n) for n in "ABCDE")
    return Governance(
        "chain", parties, (Power("w", "C"),),
        controls=frozenset({("A", "B"), ("B", "C"), ("D", "D"), ("D", "A")}),
    )


def test_control_closure_is_reflexive_transitive_and_follows_direction():
    system = chain()
    assert control_closure(system, ("A",)) == {"A", "B", "C"}
    assert control_closure(system, ("C",)) == {"C"}
    assert control_closure(system, ("D",)) == {"D", "A", "B", "C"}
    assert control_closure(system, ()) == frozenset()
    assert control_closure(system, ("E", "B")) == {"E", "B", "C"}


def test_control_closure_terminates_on_a_cycle():
    parties = (Party("A"), Party("B"))
    system = Governance("loop", parties, (Power("w", "A"),),
                        controls=frozenset({("A", "B"), ("B", "A")}))
    assert control_closure(system, ("A",)) == {"A", "B"}


def test_control_closure_can_use_a_stated_relation_instead_of_the_systems_own():
    """The stated relation REPLACES the system's own; pass the union to extend it."""
    system = chain()
    assert control_closure(system, ("A",), relation=frozenset()) == {"A"}
    assert control_closure(system, ("E",), relation=frozenset({("E", "A")})) == {"E", "A"}
    larger = system.controls | {("E", "A")}
    assert control_closure(system, ("E",), relation=larger) == {"E", "A", "B", "C"}


def test_control_closure_rejects_an_unknown_root():
    with pytest.raises(KeyError):
        control_closure(chain(), ("Z",))


def test_control_closure_agrees_with_plain_relaxation_on_random_systems():
    rng = random.Random(20261011)
    for _ in range(300):
        system = random_governance(rng)
        for party in system.parties:
            assert control_closure(system, (party.name,)) == oracle_closure(
                (party.name,), system.controls)


# --- vetoes and gates ---------------------------------------------------------


def test_vetoers_are_the_holders_of_powers_that_name_the_target():
    system = duo()
    assert vetoers(system, "legislate") == {"B"}
    assert vetoers(system, "judge") == {"A"}
    assert checking_powers(system, "legislate") == ("judge",)


def test_an_ex_post_veto_does_not_gate_an_irreversible_power():
    parties = (Party("A"), Party("B"), Party("C"))
    powers = (
        Power("strike", "A", irreversible=True),
        Power("review", "B", vetoes=("strike",), ex_ante=False),
        Power("preclear", "C", vetoes=("strike",), ex_ante=True),
    )
    system = Governance("irrev", parties, powers)
    assert vetoers(system, "strike", effective=False) == {"B", "C"}
    assert vetoers(system, "strike") == {"C"}
    assert checking_powers(system, "strike") == ("preclear",)
    assert checking_powers(system, "strike", effective=False) == ("review", "preclear")


def test_an_ex_post_veto_gates_a_reversible_power():
    parties = (Party("A"), Party("B"))
    powers = (Power("act", "A"), Power("review", "B", vetoes=("act",), ex_ante=False))
    assert vetoers(Governance("rev", parties, powers), "act") == {"B"}


def test_the_gate_need_is_the_holder_and_the_effective_vetoers():
    system = duo()
    assert gate_need(system, "legislate") == {"A", "B"}
    assert gate_need(system, "judge") == {"A", "B"}


def test_a_lone_power_is_gated_by_its_holder_alone():
    solo = Governance("solo", (Party("K"), Party("S")), (Power("decree", "K"),))
    assert gate_need(solo, "decree") == {"K"}
    assert gate_size(solo, "decree") == 1


def test_gate_size_counts_roots_and_not_names():
    """One boss over the holder and the checker is one root, though two names."""
    parties = tuple(Party(n) for n in ("boss", "holder", "checker"))
    powers = (Power("act", "holder"), Power("check", "checker", vetoes=("act",)))
    plain = Governance("plain", parties, powers)
    commanded = replace(plain, controls=frozenset({("boss", "holder"), ("boss", "checker")}))
    assert gate_size(plain, "act") == 2
    assert gate_size(commanded, "act") == 1


def test_a_checker_the_holder_commands_does_not_raise_the_gate():
    parties = (Party("holder"), Party("checker"))
    powers = (Power("act", "holder"), Power("check", "checker", vetoes=("act",)))
    system = Governance("hollow", parties, powers, controls=frozenset({("holder", "checker")}))
    assert gate_need(system, "act") == {"holder", "checker"}
    assert gate_size(system, "act") == 1


def test_gate_size_can_use_a_stated_relation():
    parties = (Party("holder"), Party("checker"))
    powers = (Power("act", "holder"), Power("check", "checker", vetoes=("act",)))
    system = Governance("g", parties, powers)
    assert gate_size(system, "act") == 2
    assert gate_size(system, "act", relation=frozenset({("holder", "checker")})) == 1


def test_gate_size_matches_a_brute_force_cover_on_random_systems():
    rng = random.Random(20261012)
    for _ in range(300):
        system = random_governance(rng)
        for power in system.powers:
            assert gate_need(system, power.name) == oracle_need(system, power.name)
            assert gate_size(system, power.name) == oracle_gate_size(system, power.name)


def test_a_gate_never_needs_more_roots_than_it_has_members():
    rng = random.Random(7)
    for _ in range(200):
        system = random_governance(rng)
        for power in system.powers:
            assert 1 <= gate_size(system, power.name) <= len(gate_need(system, power.name))


def test_gate_queries_reject_an_unknown_power():
    for query in (gate_need, gate_size, vetoers, checking_powers):
        with pytest.raises(KeyError):
            query(duo(), "nowhere")


# --- declared control and the outside -----------------------------------------


def test_the_observed_view_keeps_only_declared_control():
    parties = tuple(Party(n) for n in "ABC")
    system = Governance(
        "hidden", parties, (Power("w", "A"),),
        controls=frozenset({("A", "B"), ("B", "C")}),
        declared=frozenset({("A", "B")}),
    )
    assert undeclared_controls(system) == {("B", "C")}
    view = observed(system)
    assert view.controls == {("A", "B")}
    assert view.declared is None
    assert undeclared_controls(view) == frozenset()


def test_with_nothing_set_aside_every_control_counts_as_declared():
    system = chain()
    assert system.declared is None
    assert undeclared_controls(system) == frozenset()
    assert observed(system) == system


def test_a_party_is_externally_controlled_if_an_outsider_commands_it():
    parties = (Party("in1"), Party("in2"), Party("out", member=False), Party("in3"))
    system = Governance(
        "g", parties, (Power("w", "in1"),),
        controls=frozenset({("out", "in1"), ("in1", "in2")}),
    )
    assert externally_controlled(system, "out")
    assert externally_controlled(system, "in1")
    assert externally_controlled(system, "in2")
    assert not externally_controlled(system, "in3")
    with pytest.raises(KeyError):
        externally_controlled(system, "nowhere")
