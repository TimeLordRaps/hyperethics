"""Tests for the L0 ground: structure validation, axioms, derives, and the operant."""

from __future__ import annotations

import itertools

import pytest

from hyperethics import (
    L0_AXIOM_NAMES,
    OP_CREATE,
    NotAModel,
    OperationModel,
    RealmModel,
    Status,
    Verdict,
    archetype_alone,
    ax_archetype_creates_operations_and_values,
    check_axioms,
    check_derives,
    check_l0_axioms,
    creative_orbit,
    d_archetype_creates_create,
    d_self_contained,
    d_two_bearers,
    d_two_distinct_bearers,
    every_realm_creates,
    failed_axioms,
    failed_l0_axioms,
    first_half_only,
    is_l0_model,
    is_model,
    minimal_model,
    none_created,
    nothing_created_on_empty,
    one_element_model,
    one_element_structures,
    one_realm_model,
    only_the_archetype_creates,
    operant_self_consistency,
    operation_refuted_by,
    orbit_model,
    other_is_nonidentity,
    refuted_by,
    second_half_only,
    self_contained,
    separating_model,
    transitive_exposure,
    universal_immanence,
    with_operations,
    without_archetype_self,
    without_immanence,
)

MODEL_FACTORIES = (one_realm_model, minimal_model, separating_model, orbit_model)


# --- the epistemic contract -------------------------------------------------


def test_verdict_has_no_truth_value():
    """HOLDS_IN_MODEL is not validity, so a Verdict must not be usable as a bool."""
    verdict = Verdict("some-claim", Status.HOLDS_IN_MODEL)
    with pytest.raises(TypeError, match="no truth value"):
        bool(verdict)
    with pytest.raises(TypeError, match="no truth value"):
        if verdict:  # pragma: no branch - the guard is the point
            pass


def test_a_holding_verdict_may_not_carry_a_witness():
    with pytest.raises(ValueError, match="no distinguished witness"):
        Verdict("c", Status.HOLDS_IN_MODEL, ("x",))


def test_a_failing_verdict_must_name_its_counterexample():
    with pytest.raises(ValueError, match="must name its counterexample"):
        Verdict("c", Status.FAILS_IN_MODEL)


def test_a_non_model_refutes_nothing():
    """A failure inside a structure that breaks an axiom says nothing about the theory."""
    broken = without_immanence()
    verdict = universal_immanence(broken)
    assert verdict.status is Status.FAILS_IN_MODEL
    with pytest.raises(NotAModel, match="refutes nothing"):
        refuted_by("every bearer inhabits what it creates", verdict, broken)


def test_a_refutation_requires_an_actual_failure():
    model = minimal_model()
    holding = Verdict("c", Status.HOLDS_IN_MODEL)
    with pytest.raises(ValueError, match="requires a failure"):
        refuted_by("c", holding, model)


# --- structure validation ---------------------------------------------------


def test_create_must_be_a_total_function():
    with pytest.raises(ValueError, match="total function"):
        RealmModel(
            name="partial", realms=("a", "b"), archetype="a",
            creates=(("a", "b"),),
            other=frozenset(), inhabits=frozenset(), returns=frozenset(),
        )


def test_create_may_not_leave_the_carrier():
    with pytest.raises(ValueError, match="land inside the carrier"):
        RealmModel(
            name="escaping", realms=("a",), archetype="a",
            creates=(("a", "elsewhere"),),
            other=frozenset(), inhabits=frozenset(), returns=frozenset(),
        )


def test_the_archetype_is_never_of_another_kind():
    """Co-typing is the structural precondition of immanence, so this must fail."""
    with pytest.raises(ValueError, match="must be a realm"):
        RealmModel(
            name="two-typed", realms=("w",), archetype="outside",
            creates=(("w", "w"),),
            other=frozenset(), inhabits=frozenset(), returns=frozenset(),
        )


def test_relations_may_not_mention_unknown_realms():
    with pytest.raises(ValueError, match="unknown realm"):
        RealmModel(
            name="dangling", realms=("a",), archetype="a",
            creates=(("a", "a"),),
            other=frozenset({("a", "ghost")}), inhabits=frozenset(), returns=frozenset(),
        )


def test_realm_names_must_be_unique():
    with pytest.raises(ValueError, match="unique"):
        RealmModel(
            name="dup", realms=("a", "a"), archetype="a",
            creates=(("a", "a"),),
            other=frozenset(), inhabits=frozenset(), returns=frozenset(),
        )


# --- axioms and derives -----------------------------------------------------


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_declared_models_satisfy_every_axiom(factory):
    model = factory()
    assert is_model(model), failed_axioms(model)
    assert all(v.status is Status.HOLDS_IN_MODEL for v in check_axioms(model))


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_every_derive_holds_in_every_model_of_the_axioms(factory):
    model = factory()
    for verdict in check_derives(model):
        assert verdict.status is Status.HOLDS_IN_MODEL, verdict


# --- the number one operational operant -------------------------------------


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_the_operant_holds_wherever_the_axioms_hold(factory):
    """Self-consistency is derived from ax-immanence plus ax-archetype-self."""
    model = factory()
    assert operant_self_consistency(model).status is Status.HOLDS_IN_MODEL
    assert d_self_contained(model).status is Status.HOLDS_IN_MODEL


def test_dropping_the_self_axiom_breaks_the_operant_at_exactly_one_realm():
    """The archetype is the one orbit member immanence alone cannot reach."""
    model = without_archetype_self()
    verdict = operant_self_consistency(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (model.archetype,)


def test_dropping_immanence_breaks_the_operant_too():
    model = without_immanence()
    assert operant_self_consistency(model).status is Status.FAILS_IN_MODEL


def test_the_operant_needs_both_axioms_and_neither_alone_suffices():
    """Exactly the two axioms d-self-contained cites are the ones that break it."""
    assert operant_self_consistency(without_immanence()).status is Status.FAILS_IN_MODEL
    assert operant_self_consistency(without_archetype_self()).status is Status.FAILS_IN_MODEL


# --- orbits -----------------------------------------------------------------


def test_creative_orbit_terminates_on_a_cycle():
    model = orbit_model()
    assert creative_orbit(model, model.archetype) == ("archetype", "first", "second")
    assert creative_orbit(model, "first") == ("first", "second")


def test_creative_orbit_is_reflexive():
    model = minimal_model()
    assert creative_orbit(model, "world")[0] == "world"


def test_creative_orbit_rejects_an_unknown_realm():
    with pytest.raises(KeyError):
        creative_orbit(minimal_model(), "nowhere")


def test_self_contained_rejects_an_unknown_bearer():
    with pytest.raises(KeyError):
        self_contained(minimal_model(), "nowhere")


# --- conclusive refutations -------------------------------------------------


def test_universal_immanence_is_refuted_conclusively():
    model = separating_model()
    verdict = universal_immanence(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("rival",)
    assert "REFUTED" in refuted_by("universal immanence", verdict, model)


def test_exposure_does_not_reach_depth_three():
    model = orbit_model()
    assert transitive_exposure(model, depth=2).status is Status.HOLDS_IN_MODEL
    verdict = transitive_exposure(model, depth=3)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert "REFUTED" in refuted_by("depth-three exposure", verdict, model)


def test_depth_must_be_a_positive_integer():
    with pytest.raises(ValueError, match="positive integer"):
        transitive_exposure(minimal_model(), depth=0)


# --- the L2 question, asked but not answered at L0 --------------------------


def test_other_is_opaque_at_l0_so_a_reflexive_reading_is_allowed():
    """`other` being nonidentity is an L2 close, not an L0 constraint."""
    reflexive = RealmModel(
        name="reflexive-other", realms=("a", "w"), archetype="a",
        creates=(("a", "w"), ("w", "w")),
        other=frozenset({("w", "a"), ("a", "a")}),
        inhabits=frozenset({("a", "a"), ("a", "w")}),
        returns=frozenset({("w", "a"), ("w", "w")}),
    )
    assert is_model(reflexive)
    assert d_two_bearers(reflexive).status is Status.HOLDS_IN_MODEL
    distinct = d_two_distinct_bearers(reflexive)
    assert distinct.status is Status.FAILS_IN_MODEL
    assert "nonidentity" in distinct.note
    assert other_is_nonidentity(reflexive).status is Status.FAILS_IN_MODEL
    assert other_is_nonidentity(minimal_model()).status is Status.HOLDS_IN_MODEL
    assert d_two_distinct_bearers(minimal_model()).status is Status.HOLDS_IN_MODEL


# --- one realm, and a created archetype (2026-09-23) ------------------------
#
# The finite side of `Hyperethics.OneRealm`. The Lean module proves the general
# statements; these check the same structures, and the one-realm case
# exhaustively.


def _one_realm_structures():
    """Every structure on one realm: `create` is forced, each relation on or off."""
    a = "archetype"
    full = frozenset({(a, a)})
    for other, inhabits, returns in itertools.product((frozenset(), full), repeat=3):
        yield RealmModel(
            name="one", realms=(a,), archetype=a, creates=((a, a),),
            other=other, inhabits=inhabits, returns=returns,
        )


def test_the_one_realm_model_is_the_only_model_on_one_realm():
    models = [m for m in _one_realm_structures() if is_model(m)]
    assert len(models) == 1
    reference = one_realm_model()
    assert (models[0].other, models[0].inhabits, models[0].returns) == (
        reference.other, reference.inhabits, reference.returns,
    )


def test_in_the_one_realm_model_the_archetype_creates_the_archetype():
    model = one_realm_model()
    assert model.create(model.archetype) == model.archetype
    assert model.created == (model.archetype,)
    assert creative_orbit(model, model.archetype) == (model.archetype,)
    assert model.create(model.create(model.archetype)) == model.create(model.archetype)


def test_on_one_realm_the_axioms_force_other_to_be_reflexive():
    """Forced, where the reflexive-other structure above only chooses it."""
    verdict = other_is_nonidentity(one_realm_model())
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == ("archetype",)
    for model in _one_realm_structures():
        if is_model(model):
            assert other_is_nonidentity(model).status is Status.FAILS_IN_MODEL


def test_d_two_bearers_holds_on_one_realm_as_the_archetype_other_than_itself():
    model = one_realm_model()
    assert d_two_bearers(model).status is Status.HOLDS_IN_MODEL
    assert (model.create(model.archetype), model.archetype) == ("archetype", "archetype")


def test_the_one_realm_model_exposes_at_every_depth():
    model = one_realm_model()
    for depth in range(1, 7):
        assert transitive_exposure(model, depth=depth).status is Status.HOLDS_IN_MODEL


def _created_by_another() -> RealmModel:
    """`Hyperethics.OneRealm.createdByAnother`: `maker` creates the archetype."""
    a = "archetype"
    return RealmModel(
        name="created-by-another", realms=(a, "maker", "world"), archetype=a,
        creates=((a, "world"), ("maker", a), ("world", "world")),
        other=frozenset({("world", a), (a, a)}),
        inhabits=frozenset({(a, a), (a, "world")}),
        returns=frozenset({("world", a), ("world", "maker"), ("world", "world")}),
    )


def _self_creating() -> RealmModel:
    """`Hyperethics.OneRealm.selfCreating`: the archetype creates itself."""
    a = "archetype"
    return RealmModel(
        name="self-creating", realms=(a, "first", "second"), archetype=a,
        creates=((a, a), ("first", "second"), ("second", "first")),
        other=frozenset({(a, a), ("first", a), ("second", a)}),
        inhabits=frozenset({(a, a), (a, "first"), (a, "second")}),
        returns=frozenset({(a, a), ("first", "first"), ("second", "second")}),
    )


def test_a_created_archetype_is_not_forced_to_recreate_anything():
    """Refuted conclusively: being created forces neither kind of recreation."""
    model = _created_by_another()
    assert is_model(model), failed_axioms(model)
    a = model.archetype
    assert model.create("maker") == a
    assert (a, a) in model.other
    reached = a
    for _ in range(2 * len(model.realms)):
        reached = model.create(reached)
        assert reached != a
    assert model.create(model.create("maker")) != model.create("maker")
    assert all(v.status is Status.HOLDS_IN_MODEL for v in check_derives(model))


def test_a_self_creating_archetype_recreates_itself_and_forces_no_more():
    model = _self_creating()
    assert is_model(model), failed_axioms(model)
    a = model.archetype
    assert creative_orbit(model, a) == (a,)
    assert (a, a) in model.returns
    assert model.create(model.create("first")) != model.create("first")
    assert model.create("first") != a
    assert all(v.status is Status.HOLDS_IN_MODEL for v in check_derives(model))


def test_a_collapsed_creation_is_recreated_and_exposes_at_every_depth():
    """Every realm creates the archetype, here on two realms rather than one."""
    a = "archetype"
    model = RealmModel(
        name="collapsed", realms=(a, "world"), archetype=a,
        creates=((a, a), ("world", a)),
        other=frozenset({(a, a)}),
        inhabits=frozenset({(a, a)}),
        returns=frozenset({(a, a), (a, "world")}),
    )
    assert is_model(model), failed_axioms(model)
    for x in model.realms:
        assert model.create(model.create(x)) == model.create(x)
    for depth in range(1, 7):
        assert transitive_exposure(model, depth=depth).status is Status.HOLDS_IN_MODEL


def test_three_questions_at_the_archetype_are_left_open_by_the_axioms():
    """Each is settled one way in one model of the axioms and the other way in
    another, so none is a theorem and none is refutable."""
    one, minimal, orbit = one_realm_model(), minimal_model(), orbit_model()
    assert one.archetype in one.created
    assert minimal.archetype not in minimal.created
    assert (one.archetype, one.archetype) in one.other
    assert (minimal.archetype, minimal.archetype) not in minimal.other
    assert transitive_exposure(one, depth=1).status is Status.HOLDS_IN_MODEL
    verdict = transitive_exposure(orbit, depth=1)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (orbit.archetype,)


def test_realms_cannot_name_every_operation_on_them():
    """Cantor's diagonal, checked over every family at two and three realms: the
    operation that differs from the x-th member at x is never in the family.
    At one realm there is exactly one operation, so a naming exists."""
    for n in (2, 3):
        operations = list(itertools.product(range(n), repeat=n))
        for family in itertools.product(operations, repeat=n):
            diagonal = tuple(1 if family[x][x] == 0 else 0 for x in range(n))
            assert diagonal not in family
    assert list(itertools.product(range(1), repeat=1)) == [(0,)]


# --- operations and values, and the fifth axiom (2026-09-23) ----------------
#
# The finite side of `Hyperethics.OperationModels`. USER-DECLARED: "L0 needs
# operations and values for hyperethics", then, correcting the fifth axiom the
# same day, "the archetype of creation creates all operations and all values".
# What is checked is two universals, one per carrier, over two creating
# relations that are not `create`, with "all" read as every and not only. The
# readings are Claude's and are Tyler's to confirm. (Until the correction this
# section checked the first form -- some value the archetype holds creates some
# operation -- and the three stronger forms Section V then refuted.)


def _probe(**overrides) -> OperationModel:
    """`one_element_model`'s fields, with some replaced."""
    base = one_element_model()
    fields = {
        "name": "probe", "realm_model": base.realm_model, "values": base.values,
        "operations": base.operations, "creates_operation": base.creates_operation,
        "creates_value": base.creates_value,
    }
    fields.update(overrides)
    return OperationModel(**fields)


def _holds(check, model) -> bool:
    return check(model).status is Status.HOLDS_IN_MODEL


def _shape(model: OperationModel):
    """Everything about an operation structure except its names."""
    realms = model.realm_model
    return (
        realms.other, realms.inhabits, realms.returns,
        model.creates_operation, model.creates_value,
    )


def _subsets(pairs):
    for mask in range(2 ** len(pairs)):
        yield frozenset(p for i, p in enumerate(pairs) if (mask >> i) & 1)


def _operation_structures(realms: RealmModel, values, operations):
    """Every structure on these values and operations over fixed realms: each
    `creates_operation` pair and each `creates_value` pair on or off."""
    operation_pairs = [(r, o) for r in realms.realms for o in operations]
    value_pairs = [(r, v) for r in realms.realms for v in values]
    for creates_operation in _subsets(operation_pairs):
        for creates_value in _subsets(value_pairs):
            yield OperationModel(
                name="enumerated", realm_model=realms, values=values,
                operations=operations, creates_operation=creates_operation,
                creates_value=creates_value,
            )


def _several_realms():
    return tuple(f for f in MODEL_FACTORIES if len(f().realms) > 1)


def test_an_operation_model_carries_create_among_its_operations():
    """`constant op-create :: Operation` is declared, so no structure lacks it."""
    with pytest.raises(ValueError, match="'op-create' is missing"):
        _probe(operations=("op-1",), creates_operation=frozenset())


@pytest.mark.parametrize(
    "overrides,kinds",
    [
        ({"values": ("archetype",), "creates_value": frozenset()}, "a realm and a value"),
        ({"operations": (OP_CREATE, "archetype")}, "a realm and an operation"),
        ({"values": ("v0", OP_CREATE)}, "a value and an operation"),
    ],
)
def test_realms_values_and_operations_share_no_name(overrides, kinds):
    """The source's typing: neither a value nor an operation is a realm, and
    neither is the other."""
    with pytest.raises(ValueError, match=f"names {kinds}; the types are distinct"):
        _probe(**overrides)


def test_each_creating_relation_takes_a_realm_and_its_own_carrier():
    """A pair reversed, or a pair in the other relation's carrier, is a type
    error, and the structure refuses it. The relations are separate because the
    carriers are."""
    with pytest.raises(ValueError, match="creates_operation mentions the unknown realm 'op-create'"):
        _probe(creates_operation=frozenset({(OP_CREATE, "archetype")}))
    with pytest.raises(ValueError, match="creates_value mentions the unknown realm 'v0'"):
        _probe(creates_value=frozenset({("v0", "archetype")}))
    with pytest.raises(ValueError, match="creates_operation mentions the unknown operation 'v0'"):
        _probe(creates_operation=frozenset({("archetype", "v0")}))
    with pytest.raises(ValueError, match="creates_value mentions the unknown value 'op-create'"):
        _probe(creates_value=frozenset({("archetype", OP_CREATE)}))


def test_an_operation_model_refuses_the_wrong_shapes():
    with pytest.raises(TypeError, match="realm_model must be a RealmModel"):
        _probe(realm_model=one_element_model())
    with pytest.raises(TypeError, match="must be a tuple of names"):
        _probe(values=["v0"])
    with pytest.raises(TypeError, match="frozenset of pairs"):
        _probe(creates_operation={("archetype", OP_CREATE)})
    with pytest.raises(ValueError, match="value names must be unique"):
        _probe(values=("v0", "v0"))


def test_no_value_is_a_structure_and_the_fifth_axiom_does_not_require_one():
    """The typing does not require a value to exist, and neither does the fifth
    axiom: its second half ranges over no value and holds. Its first half still
    needs the archetype to create `create`."""
    model = _probe(values=(), creates_value=frozenset())
    assert is_l0_model(model)
    idle = _probe(values=(), creates_value=frozenset(), creates_operation=frozenset())
    assert failed_l0_axioms(idle) == ("ax-archetype-creates-operations-and-values",)


def test_the_five_axioms_are_checked_in_declaration_order():
    names = tuple(v.claim for v in check_l0_axioms(one_element_model()))
    assert names == L0_AXIOM_NAMES
    assert names[:4] == tuple(v.claim for v in check_axioms(one_realm_model()))
    assert names[4] == "ax-archetype-creates-operations-and-values"


def test_the_fifth_axiom_asks_what_the_archetype_creates_and_nothing_else():
    """Another realm creating everything does not satisfy it."""
    realms = minimal_model()
    model = OperationModel(
        name="world-creates", realm_model=realms, values=("v0",), operations=(OP_CREATE,),
        creates_operation=frozenset({("world", OP_CREATE)}),
        creates_value=frozenset({("world", "v0")}),
    )
    verdict = ax_archetype_creates_operations_and_values(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (OP_CREATE,)
    assert verdict.note == "the archetype does not create this operation"
    with pytest.raises(TypeError, match="no truth value"):
        bool(verdict)


def test_the_fifth_axiom_is_two_universals():
    """EVERY operation and EVERY value: one of each left uncreated fails it, and
    the failure names the one left."""
    a = one_element_model().realm_model.archetype
    some_operations = _probe(
        operations=(OP_CREATE, "op-1"),
        creates_operation=frozenset({(a, OP_CREATE)}),
    )
    verdict = ax_archetype_creates_operations_and_values(some_operations)
    assert verdict.witness == ("op-1",)
    some_values = _probe(values=("v0", "v1"), creates_value=frozenset({(a, "v0")}))
    verdict = ax_archetype_creates_operations_and_values(some_values)
    assert verdict.witness == ("v1",)
    assert verdict.note == "the archetype does not create this value"


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_the_halves_of_the_fifth_are_independent(factory):
    """`theHalvesOfTheFifthAreIndependent`: on the realms of each declared model
    of the four, each half holds where the other fails."""
    realms = factory()
    first = first_half_only(realms)
    assert is_model(first.realm_model)
    assert ax_archetype_creates_operations_and_values(first).witness == ("v0",)
    second = second_half_only(realms)
    assert is_model(second.realm_model)
    assert all((realms.archetype, v) in second.creates_value for v in second.values)
    assert ax_archetype_creates_operations_and_values(second).witness == (OP_CREATE,)


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_why_the_halves_are_stated_apart(factory):
    """`whyTheHalvesAreStatedApart`. Under one pair of quantifiers the axiom
    would hold where the archetype creates nothing, because with no value the
    pair ranges over nothing. As declared it fails there, at `create`."""
    model = nothing_created_on_empty(factory())
    archetype = model.realm_model.archetype
    assert is_model(model.realm_model)
    assert model.values == ()
    assert all(
        (archetype, o) in model.creates_operation and (archetype, v) in model.creates_value
        for o in model.operations for v in model.values
    )
    verdict = ax_archetype_creates_operations_and_values(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (OP_CREATE,)


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_the_archetype_creates_create_in_every_model_of_the_five(factory):
    """`archetypeCreatesCreateInEveryModel`, the finite form of
    `d-archetype-creates-create`. Every structure with one value and two
    operations on these realms."""
    models = [
        s for s in _operation_structures(factory(), ("v0",), (OP_CREATE, "op-1"))
        if is_l0_model(s)
    ]
    assert models
    for model in models:
        assert _holds(d_archetype_creates_create, model)


@pytest.mark.parametrize("factory", MODEL_FACTORIES, ids=lambda f: f.__name__)
def test_the_four_do_not_give_the_derive(factory):
    """`theFourDoNotGiveTheDerive`: on the realms of each declared model of the
    four, nothing created keeps the four and loses the derive. That is also the
    fifth axiom's independence (`realmsDoNotDecideTheFifth`)."""
    realms = factory()
    model = none_created(realms)
    assert model.realm_model is realms
    assert failed_l0_axioms(model) == ("ax-archetype-creates-operations-and-values",)
    verdict = d_archetype_creates_create(model)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (OP_CREATE,)
    assert verdict.note == "the archetype does not create op-create"
    assert failed_l0_axioms(with_operations(realms)) == ()


@pytest.mark.parametrize("factory", _several_realms(), ids=lambda f: f.__name__)
def test_the_realms_decide_neither_non_derive(factory):
    """`realmsDecideNeither`, on each declared model of the four with a realm
    besides the archetype. Every realm creating, and only the archetype
    creating, both satisfy all five on the same realms, so neither
    `nd-only-the-archetype-creates` nor `nd-every-realm-creates` follows."""
    realms = factory()
    other = next(r for r in realms.realms if r != realms.archetype)
    every = with_operations(realms)
    alone = archetype_alone(realms)
    for model in (every, alone):
        assert model.realm_model is realms
        assert is_l0_model(model), failed_l0_axioms(model)
    assert _holds(every_realm_creates, every)
    verdict = only_the_archetype_creates(every)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (other,)
    assert "satisfies all five axioms" in operation_refuted_by("c", verdict, every)
    assert _holds(only_the_archetype_creates, alone)
    verdict = every_realm_creates(alone)
    assert verdict.status is Status.FAILS_IN_MODEL
    assert verdict.witness == (other,)
    assert "satisfies all five axioms" in operation_refuted_by("c", verdict, alone)


def test_one_realm_forces_both():
    """`oneRealmForcesBoth`. The only realm is the archetype, so what it creates
    every realm creates, and nothing else could create anything. Every structure
    with two values and two operations on one realm."""
    models = [
        s for s in _operation_structures(one_realm_model(), ("v0", "v1"), (OP_CREATE, "op-1"))
        if is_l0_model(s)
    ]
    assert len(models) == 1
    for model in models:
        assert _holds(only_the_archetype_creates, model)
        assert _holds(every_realm_creates, model)


def test_the_one_element_model_is_the_only_one_of_thirty_two():
    """`oneElementIsTheOnlyOne`. On one realm, one value and one operation the
    axioms leave nothing to choose: the four fix the realms, and the fifth then
    makes the one realm create the one operation and the one value."""
    structures = one_element_structures()
    assert len(structures) == 32
    assert len({_shape(s) for s in structures}) == 32
    models = [s for s in structures if is_l0_model(s)]
    assert len(models) == 1
    assert _shape(models[0]) == _shape(one_element_model())


def test_in_the_one_element_model_the_archetype_creates_itself_and_create():
    """`oneElementCreatesItselfAndCreate`: the archetype creates the archetype,
    by `create`, and creates `create`, by the fifth axiom."""
    model = one_element_model()
    realms = model.realm_model
    assert realms == one_realm_model()
    assert realms.create(realms.archetype) == realms.archetype
    assert (realms.archetype, OP_CREATE) in model.creates_operation
    assert (realms.archetype, "v0") in model.creates_value
    for check in (d_archetype_creates_create, only_the_archetype_creates, every_realm_creates):
        assert _holds(check, model)


def test_the_two_halves_come_apart():
    """`theTwoHalvesComeApart`. The fifth axiom makes the archetype create
    `create` in every model of the five. Only one realm makes it create itself:
    on the minimal model, with operations, it creates `create` and nothing
    creates the archetype."""
    one = one_element_model()
    assert is_l0_model(one)
    assert one.realm_model.create(one.realm_model.archetype) == one.realm_model.archetype
    assert _holds(d_archetype_creates_create, one)

    two = with_operations(minimal_model())
    assert is_l0_model(two)
    realms = two.realm_model
    assert realms.create(realms.archetype) != realms.archetype
    assert realms.archetype not in realms.created
    assert _holds(d_archetype_creates_create, two)


def test_a_structure_failing_any_of_the_five_refutes_nothing():
    """`refuted_by`'s contract, one level up. A structure that keeps the four and
    fails the fifth refutes nothing about L0."""
    fifth = none_created(minimal_model())
    verdict = every_realm_creates(fifth)
    assert verdict.status is Status.FAILS_IN_MODEL
    with pytest.raises(NotAModel, match="ax-archetype-creates-operations-and-values"):
        operation_refuted_by("every realm creates", verdict, fifth)
    creation = with_operations(without_immanence())
    with pytest.raises(NotAModel, match="ax-immanence"):
        operation_refuted_by("c", verdict, creation)
    with pytest.raises(ValueError, match="requires a failure"):
        operation_refuted_by("c", Verdict("c", Status.HOLDS_IN_MODEL), one_element_model())


def test_the_realm_refutations_stand_under_all_five_axioms():
    """`transfer`: a countermodel of the four extends to one of all five with its
    realms unchanged, so the two refutations stated over realms need no
    restating."""
    separating = with_operations(separating_model())
    assert is_l0_model(separating)
    assert universal_immanence(separating.realm_model).status is Status.FAILS_IN_MODEL
    orbit = with_operations(orbit_model())
    assert is_l0_model(orbit)
    assert transitive_exposure(orbit.realm_model, depth=3).status is Status.FAILS_IN_MODEL
