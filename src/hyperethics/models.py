"""Finite realm models, including the countermodels the L0 spec commits to.

Three kinds of structure live here.

Models of the axioms
    `one_realm_model`, `minimal_model`, `separating_model`, and `orbit_model`
    satisfy all four L0 axioms. They are used to exhibit the derives and, where
    they fail a stronger claim, to refute that claim conclusively.

Independence countermodels
    `without_other`, `without_immanence`, `without_return`, and
    `without_archetype_self` each satisfy exactly three axioms and fail the
    fourth. Together they establish that no L0 axiom follows from the other
    three, which is what Section III's "no redundancy" line asserts. This is a
    genuine result with finite witnesses, not a stylistic claim. (Noted
    2026-09-23: of the four creation axioms. Section III has declared five
    since that day, and `OPERATION_INDEPENDENCE_MODELS` shows the same of all
    five.)

Operation structures (2026-09-23)
    `with_operations` extends any realm model with one value and one operation,
    `create`, which every realm creates, and `one_element_model` is that
    extension of `one_realm_model`. `archetype_alone` is the same extension with
    only the archetype creating. The two refute `nd-only-the-archetype-creates`
    and `nd-every-realm-creates` between them, wherever there is a realm besides
    the archetype. `none_created` fails the fifth axiom alone, and
    `first_half_only`, `second_half_only` and `nothing_created_on_empty` fail
    one half of it each, or pass the halves under one pair of quantifiers. They
    are `Hyperethics.OperationModels`, and the Lean module proves for every
    realm model what these check for the ones declared. (Until Tyler corrected
    the fifth axiom later that day, four other structures stood here, each
    refuting a stronger form of the first reading, or failing that reading
    alone.)

None of these structures is a model of any actual moral situation. They are
finite interpretations of four primitives. Reading a realm here as a person, a
world, an action, or an agent is an interpretation the L0 layer does not license.
(Noted 2026-09-23: of six primitives since that day, and the same holds of a
value and an operation. `v0` is an index with a name, and reading it as a
particular good, or `op-1` as a particular act, is not licensed either.)
"""

from __future__ import annotations

import itertools

from .ground import OP_CREATE, OperationModel, RealmModel

ARCHETYPE = "archetype"


def one_realm_model() -> RealmModel:
    """The smallest structure satisfying all four axioms: one realm.

    The archetype creates itself, and every relation holds of the one pair
    there is. It is the only model on one realm, since the carrier fixes
    `create` and the axioms then force every relation.

    It exists because `other` is opaque at L0. Its one realm is created by
    itself, so `ax-other` makes that realm other than itself, and
    `other_is_nonidentity` FAILS here -- forced by the axioms, not chosen.
    Under the L2 reading of `other` as nonidentity, nothing creates the
    archetype and two realms are the fewest a model can have.

    `d-two-bearers` holds here as `other(archetype, archetype)`: the created and
    its creator are two positions on one realm.
    """
    return RealmModel(
        name="one-realm",
        realms=(ARCHETYPE,),
        archetype=ARCHETYPE,
        creates=((ARCHETYPE, ARCHETYPE),),
        other=frozenset({(ARCHETYPE, ARCHETYPE)}),
        inhabits=frozenset({(ARCHETYPE, ARCHETYPE)}),
        returns=frozenset({(ARCHETYPE, ARCHETYPE)}),
    )


def minimal_model() -> RealmModel:
    """A smallest structure satisfying all four axioms in which `other` is
    nonidentity of realms.

    Two realms. The archetype creates `world`; `world` creates itself. Note that
    `world` creates a realm it does not inhabit, so this model contains a bearer
    that is not self-contained.

    (THIS SAID "THE SMALLEST STRUCTURE SATISFYING ALL FOUR AXIOMS" AND "EVEN THE
    SMALLEST MODEL OF THE AXIOMS ALREADY CONTAINS A BEARER THAT IS NOT
    SELF-CONTAINED" UNTIL 2026-09-23. Both were false: `one_realm_model`
    satisfies the axioms on one realm, and its one realm is the archetype, which
    is self-contained.)
    """
    return RealmModel(
        name="minimal",
        realms=(ARCHETYPE, "world"),
        archetype=ARCHETYPE,
        creates=((ARCHETYPE, "world"), ("world", "world")),
        other=frozenset({("world", ARCHETYPE)}),
        inhabits=frozenset({(ARCHETYPE, ARCHETYPE), (ARCHETYPE, "world")}),
        returns=frozenset({("world", ARCHETYPE), ("world", "world")}),
    )


def separating_model() -> RealmModel:
    """Satisfies every axiom and contains a second creator that is not immanent.

    `rival` creates `world` and does not dwell in it. This separates the
    archetype from an arbitrary bearer and refutes `nd-universal-immanence`:
    the axioms constrain the archetype, not every creator.
    """
    return RealmModel(
        name="separating",
        realms=(ARCHETYPE, "rival", "world"),
        archetype=ARCHETYPE,
        creates=((ARCHETYPE, "world"), ("rival", "world"), ("world", "world")),
        other=frozenset({("world", ARCHETYPE)}),
        inhabits=frozenset({(ARCHETYPE, ARCHETYPE), (ARCHETYPE, "world")}),
        returns=frozenset(
            {("world", ARCHETYPE), ("world", "rival"), ("world", "world")}
        ),
    )


def orbit_model() -> RealmModel:
    """Satisfies every axiom while the three-step orbit fails to return.

    Creation cycles between `first` and `second`, so the two-step return that
    `ax-return` supplies holds while the three-step return does not. This
    refutes `nd-transitive-exposure`: exposure is a two-step result at L0 and
    any deeper reach must be paid for with an axiom.

    The archetype is still self-contained here, so the operant holds: a bounded
    exposure depth is not a failure of self-consistency.
    """
    return RealmModel(
        name="orbit",
        realms=(ARCHETYPE, "first", "second"),
        archetype=ARCHETYPE,
        creates=((ARCHETYPE, "first"), ("first", "second"), ("second", "first")),
        other=frozenset({("first", ARCHETYPE), ("second", ARCHETYPE)}),
        inhabits=frozenset(
            {(ARCHETYPE, ARCHETYPE), (ARCHETYPE, "first"), (ARCHETYPE, "second")}
        ),
        returns=frozenset(
            {("second", ARCHETYPE), ("first", "first"), ("second", "second")}
        ),
    )


MODELS = (one_realm_model, minimal_model, separating_model, orbit_model)


# ---------------------------------------------------------------------------
# Independence countermodels: each fails exactly one axiom.
# ---------------------------------------------------------------------------


def without_other() -> RealmModel:
    """Fails only `ax-other`: nothing created is recorded as other than the creator."""
    base = minimal_model()
    return RealmModel(
        name="without-other",
        realms=base.realms,
        archetype=base.archetype,
        creates=base.creates,
        other=frozenset(),
        inhabits=base.inhabits,
        returns=base.returns,
    )


def without_immanence() -> RealmModel:
    """Fails only `ax-immanence`: the creator stands outside what it creates.

    This is the structure that shows the grounding moral operation is doing real
    work. Everything generative still holds here. What is gone is the normative
    force, and with it the operant: the archetype's orbit escapes it.
    """
    base = minimal_model()
    return RealmModel(
        name="without-immanence",
        realms=base.realms,
        archetype=base.archetype,
        creates=base.creates,
        other=base.other,
        inhabits=frozenset({(ARCHETYPE, ARCHETYPE)}),
        returns=base.returns,
    )


def without_return() -> RealmModel:
    """Fails only `ax-return`: authored consequence never lands."""
    base = minimal_model()
    return RealmModel(
        name="without-return",
        realms=base.realms,
        archetype=base.archetype,
        creates=base.creates,
        other=base.other,
        inhabits=base.inhabits,
        returns=frozenset(),
    )


def without_archetype_self() -> RealmModel:
    """Fails only `ax-archetype-self`: the creator is not self-contained.

    Immanence still reaches every created realm. The single point it cannot
    reach is the archetype itself, because the archetype is not `create(x)` for
    any `x`. The number one operational operant fails here at exactly one realm,
    which is why the self axiom is not bookkeeping.
    """
    base = minimal_model()
    return RealmModel(
        name="without-archetype-self",
        realms=base.realms,
        archetype=base.archetype,
        creates=base.creates,
        other=base.other,
        inhabits=frozenset({(ARCHETYPE, "world")}),
        returns=base.returns,
    )


#: The four creation axioms. (Noted 2026-09-23: `OPERATION_INDEPENDENCE_MODELS`
#: covers all five.)
INDEPENDENCE_MODELS = {
    "ax-other": without_other,
    "ax-immanence": without_immanence,
    "ax-return": without_return,
    "ax-archetype-self": without_archetype_self,
}


# ---------------------------------------------------------------------------
# Operations and values (2026-09-23): the finite side of
# `Hyperethics.OperationModels`. Each factory keeps the realms it is given.
# ---------------------------------------------------------------------------


def _pairs(
    creators: tuple[str, ...], created: tuple[str, ...],
) -> frozenset[tuple[str, str]]:
    return frozenset((realm, item) for realm in creators for item in created)


def _one_value_one_operation(
    realms: RealmModel, name: str, creates_operation: tuple[str, ...],
    creates_value: tuple[str, ...],
) -> OperationModel:
    """The realms given, one value `v0` and one operation `create`, with the
    named realms creating the operation and the value respectively."""
    return OperationModel(
        name=name,
        realm_model=realms,
        values=("v0",),
        operations=(OP_CREATE,),
        creates_operation=_pairs(creates_operation, (OP_CREATE,)),
        creates_value=_pairs(creates_value, ("v0",)),
    )


def with_operations(realms: RealmModel, name: str = "") -> OperationModel:
    """Any realms, one value and one operation, `create`: every realm creates
    both.

    Every model of the four creation axioms extends this way to a model of all
    five with its realms unchanged. So a refutation stated over realms stands
    under the fifth axiom too, and none needs restating: that is
    `Hyperethics.OperationModels.transfer`. Where there is a realm besides the
    archetype, this refutes `nd-only-the-archetype-creates`.
    """
    return _one_value_one_operation(
        realms, name or f"with-operations({realms.name})", realms.realms, realms.realms,
    )


def archetype_alone(realms: RealmModel) -> OperationModel:
    """Any realms, one value and one operation, `create`: the archetype creates
    both, and no other realm creates anything.

    A model of all five wherever the realms are a model of the four. Where there
    is a realm besides the archetype, this refutes `nd-every-realm-creates`, so
    with `with_operations` the realms decide neither non-derive:
    `Hyperethics.OperationModels.realmsDecideNeither`.
    """
    archetype = (realms.archetype,)
    return _one_value_one_operation(
        realms, f"archetype-alone({realms.name})", archetype, archetype,
    )


def one_element_model() -> OperationModel:
    """One realm, one value, one operation: `one_realm_model`, with operations.

    The only structure on those carriers satisfying all five axioms; see
    `one_element_structures`. The archetype creates the archetype, by `create`,
    and creates `create` and the one value. The first is the one realm's doing
    and the second is the fifth axiom's, which gives it in every model of the
    five. (The second was "the one value it holds creates `create`", forced by
    the one operation, until Tyler corrected the fifth axiom later on
    2026-09-23.)
    """
    return with_operations(one_realm_model(), name="one-element")


def one_element_structures() -> tuple[OperationModel, ...]:
    """Every structure on one realm, one value and one operation: thirty-two.

    `create` is forced, and each of the five relations holds of its one pair or
    does not. `Hyperethics.OperationModels.oneElementIsTheOnlyOne` is the
    statement that exactly one of these satisfies all five axioms.
    """
    a = ARCHETYPE
    realm_pair = frozenset({(a, a)})
    structures: list[OperationModel] = []
    for other, inhabits, returns, creates_operation, creates_value in itertools.product(
        (frozenset(), realm_pair), (frozenset(), realm_pair), (frozenset(), realm_pair),
        (frozenset(), frozenset({(a, OP_CREATE)})), (frozenset(), frozenset({(a, "v0")})),
    ):
        structures.append(OperationModel(
            name="one-element-candidate",
            realm_model=RealmModel(
                name="one-realm-candidate", realms=(a,), archetype=a, creates=((a, a),),
                other=other, inhabits=inhabits, returns=returns,
            ),
            values=("v0",),
            operations=(OP_CREATE,),
            creates_operation=creates_operation,
            creates_value=creates_value,
        ))
    return tuple(structures)


def none_created(realms: RealmModel) -> OperationModel:
    """Nothing creates anything. On the realms of a model of the four it fails
    the fifth axiom alone, which is the fifth's independence, and it fails
    `d-archetype-creates-create`, which is why the four do not give that
    derive."""
    return _one_value_one_operation(realms, f"none-created({realms.name})", (), ())


def first_half_only(realms: RealmModel) -> OperationModel:
    """Every realm creates `create`, and none creates the value. Keeps the
    fifth axiom's first half and fails its second."""
    return _one_value_one_operation(
        realms, f"first-half-only({realms.name})", realms.realms, (),
    )


def second_half_only(realms: RealmModel) -> OperationModel:
    """Every realm creates the value, and none creates `create`. Keeps the
    fifth axiom's second half and fails its first."""
    return _one_value_one_operation(
        realms, f"second-half-only({realms.name})", (), realms.realms,
    )


def nothing_created_on_empty(realms: RealmModel) -> OperationModel:
    """One operation, `create`, NO value, and nothing created. The fifth axiom
    fails here, at `create`. Stated under one pair of quantifiers, as "for every
    operation and every value, the archetype creates both", it would hold,
    because with no value the pair ranges over nothing: the reason the source
    states the two halves apart (`whyTheHalvesAreStatedApart`)."""
    return OperationModel(
        name=f"nothing-created-on-empty({realms.name})",
        realm_model=realms,
        values=(),
        operations=(OP_CREATE,),
        creates_operation=frozenset(),
        creates_value=frozenset(),
    )


#: Each structure fails exactly one of the five L0 axioms. The first four are
#: `INDEPENDENCE_MODELS` with operations, which keep the fifth; the last keeps
#: the four and fails the fifth. `fiveAxiomsAreIndependent`. (The fifth's entry
#: was `ax-archetype-values-create-operations`, failed by a structure in which
#: the archetype held nothing, until Tyler corrected the axiom later on
#: 2026-09-23.)
OPERATION_INDEPENDENCE_MODELS = {
    "ax-other": lambda: with_operations(without_other()),
    "ax-immanence": lambda: with_operations(without_immanence()),
    "ax-return": lambda: with_operations(without_return()),
    "ax-archetype-self": lambda: with_operations(without_archetype_self()),
    "ax-archetype-creates-operations-and-values": lambda: none_created(minimal_model()),
}
