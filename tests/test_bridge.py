"""The bridge from L0 realm models to L2 governance systems.

The bridge is a reading, not a derivation: each realm becomes a party holding the
power `create:<realm>`, with L0's `inhabits` giving what the holder dwells in and
L0's `returns` giving who can block it. These tests check that the reading is
faithful in the one place it makes a claim: a power is exempt exactly when L0
says its bearer is not self-contained, and checked exactly when L0 says something
else returns to it. They also show what the rule costs L0. It is the axiom L0
declared it could not derive, `nd-universal-immanence`, adopted.
"""

from __future__ import annotations

import random

import pytest

from hyperethics import (
    RealmModel,
    exempt_realms,
    exposure,
    is_archetypal,
    is_model,
    non_archetypal_bearers,
    universal_immanence,
)
from hyperethics.bridge import all_models_on, governance_of, immanent_model, two_realm_census
from hyperethics.corruption import (
    Cause,
    Mark,
    admissible,
    causes_of,
    clauses_failed,
    is_formal_governance,
    marks_of,
)
from hyperethics.governance import gate_size, vetoers
from hyperethics.ground import Status
from hyperethics.models import (
    INDEPENDENCE_MODELS,
    MODELS,
    orbit_model,
    separating_model,
)

CANONICAL = [factory() for factory in MODELS] + [f() for f in INDEPENDENCE_MODELS.values()]


def all_pairs(realms):
    return [(a, b) for a in realms for b in realms]


def random_model(rng: random.Random, *, size=None, satisfy_axioms=False,
                 density=0.3) -> RealmModel:
    """A random realm model, optionally one that satisfies all four L0 axioms.

    `density` is the chance that each further pair is added to a relation; raise it
    to get models in which many bearers dwell in everything they create.
    """
    n = size or rng.randint(1, 4)
    realms = tuple(["archetype"] + [f"r{i}" for i in range(n - 1)])
    creates = tuple((r, rng.choice(realms)) for r in realms)
    create = dict(creates)
    pairs = all_pairs(realms)

    def pick(forced):
        return frozenset(forced) | frozenset(p for p in pairs if rng.random() < density)

    other, inhabits, returns = set(), set(), set()
    if satisfy_axioms:
        other = {(create[x], "archetype") for x in realms}
        inhabits = {("archetype", create[x]) for x in realms} | {("archetype", "archetype")}
        returns = {(create[create[x]], x) for x in realms}
    return RealmModel(
        f"random-{rng.randrange(10**6)}", realms, "archetype", creates,
        pick(other), pick(inhabits), pick(returns),
    )


_AXIOM_MODELS_ON_TWO: list = []


def axiom_models_on_two_realms():
    """Every model of the four axioms on two realms, enumerated once."""
    if not _AXIOM_MODELS_ON_TWO:
        _AXIOM_MODELS_ON_TWO.extend(
            m for m in all_models_on(("archetype", "world")) if is_model(m))
    return _AXIOM_MODELS_ON_TWO


# --- the reading ------------------------------------------------------------------------


def test_each_realm_becomes_a_party_that_holds_the_power_create_of_it():
    model = separating_model()
    system = governance_of(model)
    assert [p.name for p in system.parties] == list(model.realms)
    assert [w.name for w in system.powers] == [f"create:{r}" for r in model.realms]
    assert all(system.power(f"create:{r}").holder == r for r in model.realms)


def test_a_powers_reach_is_the_creative_orbit_and_its_inhabited_part_is_where_the_bearer_dwells():
    model = separating_model()
    system = governance_of(model)
    rival = system.power("create:rival")
    assert rival.reach == ("rival", "world")
    assert rival.inhabited == ()
    archetype = system.power("create:archetype")
    assert archetype.reach == ("archetype", "world") and archetype.inhabited == archetype.reach


def test_the_amendment_power_is_named_by_realm_or_left_unowned():
    model = separating_model()
    assert governance_of(model).amendment is None
    assert governance_of(model, amendment="archetype").amendment == "create:archetype"
    with pytest.raises(ValueError, match="amendment"):
        governance_of(model, amendment="nowhere")


def test_l0_says_nothing_about_terms_or_prices_so_the_bridge_adds_none():
    system = governance_of(separating_model())
    assert all(w.term == 1 and w.stake == 1 for w in system.powers)
    assert all(p.price == 1 and p.member for p in system.parties)
    assert system.controls == frozenset() and system.collusion_bound == 1


# --- faithfulness ---------------------------------------------------------------------------


def test_the_exempt_reach_of_a_bearers_power_is_the_bearers_exempt_realms():
    rng = random.Random(20261110)
    models = CANONICAL + [random_model(rng) for _ in range(400)]
    for model in models:
        system = governance_of(model)
        for realm in model.realms:
            power = system.power(f"create:{realm}")
            assert set(power.reach) - set(power.inhabited) == set(exempt_realms(model, realm))
            assert (Mark.EXEMPT_REACH in marks_of(system, power.name)) == bool(
                exempt_realms(model, realm))


def test_a_bearer_is_archetypal_exactly_when_its_power_has_no_exempt_reach():
    rng = random.Random(20261111)
    for model in CANONICAL + [random_model(rng) for _ in range(300)]:
        system = governance_of(model)
        exempt_powers = {
            realm for realm in model.realms
            if Mark.EXEMPT_REACH in marks_of(system, f"create:{realm}")
        }
        assert exempt_powers == set(non_archetypal_bearers(model))
        for realm in model.realms:
            assert is_archetypal(model, realm) == (realm not in exempt_powers)


def test_the_blockers_of_a_realms_power_are_the_realms_that_return_to_it():
    rng = random.Random(20261112)
    for model in CANONICAL + [random_model(rng) for _ in range(300)]:
        system = governance_of(model)
        for realm in model.realms:
            assert vetoers(system, f"create:{realm}", effective=False) == set(
                exposure(model, realm))


def test_a_realms_power_is_unchecked_exactly_when_nothing_else_returns_to_it():
    rng = random.Random(20261113)
    capturable = checked = 0
    for model in CANONICAL + [random_model(rng) for _ in range(300)]:
        system = governance_of(model)
        for realm in model.realms:
            name = f"create:{realm}"
            nothing_else_returns = set(exposure(model, realm)) <= {realm}
            assert (Mark.COLLUSION_CAPTURABLE in marks_of(system, name)) == nothing_else_returns
            assert (gate_size(system, name) == 1) == nothing_else_returns
            if nothing_else_returns:
                assert causes_of(system, name) == (Cause.UNCHECKED,)
                capturable += 1
            else:
                checked += 1
    assert capturable > 50 and checked > 50


# --- what the axioms give and what they do not -------------------------------------------------


def test_in_a_model_of_the_axioms_the_archetypes_power_is_never_exempt():
    """`d-no-exterior`, read through the bridge: exhaustive for two realms, sampled above."""
    models = axiom_models_on_two_realms()
    assert len(models) > 50
    for model in models:
        system = governance_of(model)
        assert Mark.EXEMPT_REACH not in marks_of(system, f"create:{model.archetype}")
    rng = random.Random(20261114)
    for _ in range(400):
        model = random_model(rng, size=rng.randint(3, 4), satisfy_axioms=True)
        assert is_model(model)
        assert Mark.EXEMPT_REACH not in marks_of(governance_of(model), "create:archetype")


def test_the_canonical_models_of_the_axioms_are_not_formal_governance_systems():
    """Their exact failures remain explicit; the one-realm model cannot be exempt."""
    expected = {
        "one-realm": ("collusion-capturable",),
        "minimal": ("exempt-reach", "collusion-capturable"),
        "separating": ("exempt-reach", "collusion-capturable"),
        "orbit": ("exempt-reach", "collusion-capturable"),
    }
    for factory in MODELS:
        model = factory()
        system = governance_of(model, amendment="archetype")
        assert admissible(system).status is Status.FAILS_IN_MODEL
        assert clauses_failed(system) == expected[model.name]


def test_the_rule_and_the_axioms_are_satisfiable_together():
    model = immanent_model()
    assert is_model(model)
    assert universal_immanence(model).status is Status.HOLDS_IN_MODEL
    assert is_formal_governance(governance_of(model, amendment="archetype"))
    assert not is_formal_governance(governance_of(model))  # no amendment power declared


def test_the_rule_is_nd_universal_immanence_adopted_and_not_derived():
    """Where the bridge's system obeys the rule, every bearer dwells in what it creates.

    L0 refutes `nd-universal-immanence` with a model of the axioms. L2 adopts it,
    for bearers that hold power, as the price of the rule. The implication below is
    the one-way content of that: obeying the rule gives universal immanence, and
    universal immanence alone does not give the rule.
    """
    obeying = immanent_but_not_obeying = 0
    for model in axiom_models_on_two_realms():
        obeys = is_formal_governance(governance_of(model, amendment=model.archetype))
        immanent = universal_immanence(model).status is Status.HOLDS_IN_MODEL
        if obeys:
            obeying += 1
            assert immanent
            assert all(is_archetypal(model, r) for r in model.realms)
        immanent_but_not_obeying += immanent and not obeys
    assert obeying > 0
    assert immanent_but_not_obeying > 0, "universal immanence alone must not suffice"
    rng = random.Random(20261115)
    sampled = 0
    for _ in range(600):
        model = random_model(rng, size=rng.randint(3, 4), satisfy_axioms=True, density=0.85)
        if is_formal_governance(governance_of(model, amendment=model.archetype)):
            sampled += 1
            assert universal_immanence(model).status is Status.HOLDS_IN_MODEL
    assert sampled >= 20, "the sample must reach models that obey the rule"


def test_the_separating_and_orbit_models_still_refute_what_they_refuted():
    """Adopting the rule at L2 does not touch L0's non-derives; they stay refuted at L0."""
    assert is_model(separating_model()) and is_model(orbit_model())
    assert universal_immanence(separating_model()).status is Status.FAILS_IN_MODEL
    assert not is_formal_governance(governance_of(separating_model(), amendment="archetype"))


# --- the census -------------------------------------------------------------------------------


def test_every_structure_on_two_realms_is_enumerated_exactly_once():
    models = list(all_models_on(("archetype", "world")))
    assert len(models) == 2 ** 2 * 2 * 2 ** 12
    assert len(set(models)) == len(models)
    with pytest.raises(ValueError, match="one or two"):
        next(all_models_on(("a", "b", "c")))


def test_the_census_pins_what_the_rule_does_to_every_two_realm_model_of_the_axioms():
    """Exhaustive for two realms and for nothing larger; the numbers are a golden vector."""
    census = two_realm_census()
    assert census.models == 32768
    assert census.axiom_models == 1024
    assert census.immanent == 512
    assert census.obeying == 152
    assert census.by_clauses == (
        ((("exempt-reach", "collusion-capturable"), 376)),
        ((("exempt-reach",), 296)),
        ((("collusion-capturable",), 200)),
        (((), 152)),
    )
    assert sum(count for _, count in census.by_clauses) == census.axiom_models
    # Neither extreme: the rule is not vacuous and the axioms alone do not imply it.
    assert 0 < census.obeying < census.immanent < census.axiom_models
