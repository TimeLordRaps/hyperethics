"""The L1 entity class: which objects can be occupied from the inside.

This module implements `L1_entity.hm`. It depends on `ground` only for the
epistemic contract -- `Status`, `Verdict`, `NotAModel` -- and on nothing else,
inside this package or outside it.

USER-DECLARED (Tyler Roost), the whole starting point:

    "I think hyperethics needs an entity class, an entity is any decision making
     object which can be seen from first perspective from. If a program makes
     decisions but the thinking behind that program is theory of mind
     representable, has to be because language, once we break free from
     language, if we do thats a separate problem, but for entities they are
     objects that can be subjectified"

An entity is a decision-making object that can be subjectified. Three axioms:
the class definition, the theory-of-mind sufficiency condition, and the claim
that theory-of-mind representability runs through language.

NOTHING HERE IS EVALUATIVE. There is no `good`, `ought`, `prefer`, `value`,
`harm`, or `choose` in this module, and `decides` is pre-evaluative on purpose:
it does not rank options, and no function below compares two objects for
standing. An ethics that defines entities and then quietly grants them moral
status has smuggled in its conclusion at the point least likely to be read
closely, and `L1_entity.hm`'s nd-entity-is-evaluative refuses that move
explicitly.

THE CLASS IS A DOMAIN, NOT A CREDENTIAL. Entity-hood is not the L2
discriminator. L2's `default-functional-entity` is called an entity throughout
that layer and is not a true moral operator, and nothing here changes that.

THE EPISTEMIC CONTRACT IS L0'S, UNCHANGED. A claim that HOLDS_IN_MODEL has been
checked against one finite structure and is not thereby valid. A claim that
FAILS_IN_MODEL in a structure satisfying all four axioms is REFUTED outright.
"""

from __future__ import annotations

from dataclasses import dataclass

from .ground import NotAModel, Status, Verdict, _name


class NotAnEntityModel(NotAModel):
    """The structure fails at least one L1 axiom, so it refutes nothing.

    A subclass of `NotAModel` so that one `except` clause catches the same
    mistake at either layer: pointing at a failure inside a structure that was
    never a model of the theory.
    """


def _population(value: object, objects: tuple[str, ...], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of object names")
    for item in value:
        if type(item) is not str:
            raise TypeError(f"{label} must contain object names")
        if item not in objects:
            raise ValueError(f"{label} mentions the unknown object {item!r}")


@dataclass(frozen=True, slots=True)
class EntityModel:
    """A finite structure interpreting the six L1 opaque predicates.

    The carrier is a tuple of object names. Each predicate is a subset of the
    carrier, given as a frozenset so the structure stays hashable, and checked
    in carrier order so results stay deterministic.

    `entities` IS CARRIED AS DATA AND NOT COMPUTED, which is the whole reason
    `ax_entity_class` is a checkable axiom rather than a tautology. Computing the
    class from its definition would make the class definition unfalsifiable in
    every structure, and a constraint that cannot fail is not being checked. The
    same choice is made at L0, where `other`, `inhabits` and `returns` are
    unconstrained data that the axioms then constrain.

    No predicate is required to relate to any other. In particular an object may
    be `subjectifiable` without being `tom_representable`: the theory-of-mind
    route is stated one-way in `ax-subjectify-via-tom`, so a structure that
    reached subjectifiability some other way is admissible here. That is not an
    oversight. It is what leaves nd-nonlinguistic-subjectification open.

    `will_representable` IS LIKEWISE CARRIED AS DATA, for the same reason: the
    second declaration's coextension with `entities` is an axiom that has to be
    able to fail, and `without_entity_is_will_representable` is what fails it.

    WHAT A FINITE STRUCTURE CANNOT CARRY. There is no field for the WILL that
    represents an object. `will-representation-of` yields an L2 `Will`, which is
    an opaque type, and a finite structure of object names cannot exhibit one.
    So the Python side checks the map's DOMAIN -- that every entity is
    will-representable, so the map applies wherever the class says it should --
    and the Lean side, which has the opaque type, states the map itself. The
    division is deliberate and is recorded in `VALIDATION.md`: neither side
    checks that a representation is FAITHFUL, and no structure could.
    """

    name: str
    objects: tuple[str, ...]
    decides: frozenset[str]
    subjectifiable: frozenset[str]
    tom_representable: frozenset[str]
    linguistic: frozenset[str]
    entities: frozenset[str]
    will_representable: frozenset[str]

    def __post_init__(self) -> None:
        _name(self.name, "model name")
        if type(self.objects) is not tuple or not self.objects:
            raise ValueError("objects must be a nonempty tuple")
        for obj in self.objects:
            _name(obj, "object")
        if len(set(self.objects)) != len(self.objects):
            raise ValueError("object names must be unique")
        _population(self.decides, self.objects, "decides")
        _population(self.subjectifiable, self.objects, "subjectifiable")
        _population(self.tom_representable, self.objects, "tom_representable")
        _population(self.linguistic, self.objects, "linguistic")
        _population(self.entities, self.objects, "entities")
        _population(self.will_representable, self.objects, "will_representable")


# ---------------------------------------------------------------------------
# Section II axioms. Each returns a Verdict; none returns a bool.
# ---------------------------------------------------------------------------


def ax_entity_class(model: EntityModel) -> Verdict:
    """An entity is exactly a decision-making object that can be subjectified."""
    for obj in model.objects:
        declared = obj in model.entities
        defined = obj in model.decides and obj in model.subjectifiable
        if declared != defined:
            note = (
                "this object is declared an entity without satisfying both conjuncts"
                if declared
                else "this object satisfies both conjuncts and is not declared an entity"
            )
            return Verdict("ax-entity-class", Status.FAILS_IN_MODEL, (obj,), note)
    return Verdict("ax-entity-class", Status.HOLDS_IN_MODEL)


def ax_subjectify_via_tom(model: EntityModel) -> Verdict:
    """Deciding plus theory-of-mind representability suffices for subjectifiability.

    SUFFICIENT, NOT NECESSARY. The converse is not checked anywhere in this
    module because asserting it would close nd-nonlinguistic-subjectification by
    fiat: through `ax_tom_via_language` it would make every first perspective
    linguistic, and Tyler's separate problem would stop being a problem because
    an axiom had asserted its answer.
    """
    for obj in model.objects:
        if obj in model.decides and obj in model.tom_representable:
            if obj not in model.subjectifiable:
                return Verdict(
                    "ax-subjectify-via-tom", Status.FAILS_IN_MODEL, (obj,),
                    "this object decides and is representable, and is not subjectifiable",
                )
    return Verdict("ax-subjectify-via-tom", Status.HOLDS_IN_MODEL)


def ax_tom_via_language(model: EntityModel) -> Verdict:
    """Theory-of-mind representability is carried by language.

    The layer's substantive assumption, and the one most worth attacking. This
    function does not defend it. It reports whether a given structure honours it,
    and `without_tom_via_language` exhibits one that does not, so that what
    depends on the assumption can be watched to fail.
    """
    for obj in model.objects:
        if obj in model.tom_representable and obj not in model.linguistic:
            return Verdict(
                "ax-tom-via-language", Status.FAILS_IN_MODEL, (obj,),
                "the thinking behind this object is representable without language",
            )
    return Verdict("ax-tom-via-language", Status.HOLDS_IN_MODEL)


def ax_entity_is_will_representable(model: EntityModel) -> Verdict:
    """The entities are exactly the objects representable as bearing a will.

    USER-DECLARED: "entities are objects that can be represented as having wills,
    while still being exactly how I originally described them".

    A COEXTENSION, checked in both directions, because a one-way reading would be
    a different claim. It is stated on the CLASS rather than on
    `subjectifiable`: the guard clause keeps `ax_entity_class` exactly as it was,
    so this adds a second characterisation of the same members rather than
    rewriting a conjunct.

    IT DOES NOT SAY ENTITIES BEAR WILLS. `will_representable` is a modality all
    the way down, exactly as `subjectifiable` and `tom_representable` are. The
    gap is `nd-will-representation-is-will-possession`, and nothing in this
    module narrows it.
    """
    for obj in model.objects:
        entity = obj in model.entities
        representable = obj in model.will_representable
        if entity != representable:
            note = (
                "this entity cannot be represented as bearing a will"
                if entity
                else "this object is representable as bearing a will without being an entity"
            )
            return Verdict(
                "ax-entity-is-will-representable", Status.FAILS_IN_MODEL, (obj,), note,
            )
    return Verdict("ax-entity-is-will-representable", Status.HOLDS_IN_MODEL)


AXIOMS = (
    ax_entity_class,
    ax_subjectify_via_tom,
    ax_tom_via_language,
    ax_entity_is_will_representable,
)
AXIOM_NAMES = (
    "ax-entity-class",
    "ax-subjectify-via-tom",
    "ax-tom-via-language",
    "ax-entity-is-will-representable",
)


def check_axioms(model: EntityModel) -> tuple[Verdict, ...]:
    """Check all three Section II axioms in declaration order."""
    return tuple(axiom(model) for axiom in AXIOMS)


def is_model(model: EntityModel) -> bool:
    """Whether the structure satisfies every L1 axiom.

    A plain bool because it is a question about one finite structure, not a
    claim about the theory. It is the precondition for a refutation.
    """
    return all(v.status is Status.HOLDS_IN_MODEL for v in check_axioms(model))


def failed_axioms(model: EntityModel) -> tuple[str, ...]:
    """The names of the L1 axioms this structure does not satisfy."""
    return tuple(v.claim for v in check_axioms(model) if v.status is Status.FAILS_IN_MODEL)


# ---------------------------------------------------------------------------
# Section III derives.
# ---------------------------------------------------------------------------


def d_entity_decides(model: EntityModel) -> Verdict:
    """Every entity makes decisions."""
    for obj in model.objects:
        if obj in model.entities and obj not in model.decides:
            return Verdict(
                "d-entity-decides", Status.FAILS_IN_MODEL, (obj,),
                "this entity makes no decisions",
            )
    return Verdict("d-entity-decides", Status.HOLDS_IN_MODEL)


def d_entity_subjectifiable(model: EntityModel) -> Verdict:
    """Every entity can be seen from a first perspective."""
    for obj in model.objects:
        if obj in model.entities and obj not in model.subjectifiable:
            return Verdict(
                "d-entity-subjectifiable", Status.FAILS_IN_MODEL, (obj,),
                "this entity cannot be occupied from the inside",
            )
    return Verdict("d-entity-subjectifiable", Status.HOLDS_IN_MODEL)


def d_tom_decider_is_entity(model: EntityModel) -> Verdict:
    """A deciding object whose thinking is representable IS an entity.

    Tyler's program case, derived rather than carved out beside the class.
    Nothing here asks whether the program is conscious, and nothing here asks
    what it is made of.
    """
    for obj in model.objects:
        if obj in model.decides and obj in model.tom_representable:
            if obj not in model.entities:
                return Verdict(
                    "d-tom-decider-is-entity", Status.FAILS_IN_MODEL, (obj,),
                    "this representable decider is not an entity",
                )
    return Verdict("d-tom-decider-is-entity", Status.HOLDS_IN_MODEL)


def d_entity_via_tom_is_linguistic(model: EntityModel) -> Verdict:
    """THE CENTRAL RESULT: entity-hood reached through theory of mind is language-bound.

    Stated about the ROUTE and not about the class. Every entity admitted by the
    theory-of-mind route is admitted by something language can carry. Whether
    every entity is admitted by that route is a different question, and
    `entities_are_linguistic` is where it is asked -- and answered no.
    """
    for obj in model.objects:
        if obj in model.decides and obj in model.tom_representable:
            if obj not in model.linguistic:
                return Verdict(
                    "d-entity-via-tom-is-linguistic", Status.FAILS_IN_MODEL, (obj,),
                    "this object reaches the class by a route language does not carry",
                )
    return Verdict("d-entity-via-tom-is-linguistic", Status.HOLDS_IN_MODEL)


def d_will_representable_decides(model: EntityModel) -> Verdict:
    """Anything representable as bearing a will makes decisions.

    From the coextension and the class definition, and not a fact about wills in
    general. A reader who drops `ax-entity-is-will-representable` drops this.
    """
    for obj in model.objects:
        if obj in model.will_representable and obj not in model.decides:
            return Verdict(
                "d-will-representable-decides", Status.FAILS_IN_MODEL, (obj,),
                "this object is representable as bearing a will yet decides nothing",
            )
    return Verdict("d-will-representable-decides", Status.HOLDS_IN_MODEL)


def d_will_representable_is_subjectifiable(model: EntityModel) -> Verdict:
    """Anything representable as bearing a will can be subjectified.

    With `d_will_representable_decides` this recovers both conjuncts of the class
    from will-representability alone, which is what makes the coextension a claim
    with content rather than a relabelling.
    """
    for obj in model.objects:
        if obj in model.will_representable and obj not in model.subjectifiable:
            return Verdict(
                "d-will-representable-is-subjectifiable", Status.FAILS_IN_MODEL, (obj,),
                "this object is representable as bearing a will yet cannot be subjectified",
            )
    return Verdict("d-will-representable-is-subjectifiable", Status.HOLDS_IN_MODEL)


def d_entity_has_a_will_representation(model: EntityModel) -> Verdict:
    """Every entity is in the domain of `will-representation-of`.

    THE CROSSING FROM L1 INTO L2, as much of it as a finite structure can carry.
    The spec's derive yields a `Will`; this function checks the DOMAIN condition
    that makes the map applicable, because a structure of object names has no
    `Will` to yield. The Lean translation states the map and is where that half
    is checked.

    It does not use `will_of`, and `hyperethics.will` is unchanged. What is still
    assumed is that the will representing an object is the will BORNE by it.
    """
    for obj in model.objects:
        if obj in model.entities and obj not in model.will_representable:
            return Verdict(
                "d-entity-has-a-will-representation", Status.FAILS_IN_MODEL, (obj,),
                "this entity is outside the domain of the representation map",
            )
    return Verdict("d-entity-has-a-will-representation", Status.HOLDS_IN_MODEL)


def d_tom_decider_has_a_will_representation(model: EntityModel) -> Verdict:
    """Tyler's program case, carried across into L2's vocabulary.

    A deciding object whose thinking is theory-of-mind representable is an entity
    and therefore has a will-representation. It does NOT use
    `ax-tom-via-language`: the program gets its representation whether or not its
    representability runs through language.
    """
    for obj in model.objects:
        if obj in model.decides and obj in model.tom_representable:
            if obj not in model.will_representable:
                return Verdict(
                    "d-tom-decider-has-a-will-representation",
                    Status.FAILS_IN_MODEL, (obj,),
                    "this representable decider has no will-representation",
                )
    return Verdict("d-tom-decider-has-a-will-representation", Status.HOLDS_IN_MODEL)


DERIVES = (
    d_entity_decides,
    d_entity_subjectifiable,
    d_tom_decider_is_entity,
    d_entity_via_tom_is_linguistic,
    d_will_representable_decides,
    d_will_representable_is_subjectifiable,
    d_entity_has_a_will_representation,
    d_tom_decider_has_a_will_representation,
)


def check_derives(model: EntityModel) -> tuple[Verdict, ...]:
    """Check every Section III derive, in declaration order."""
    return tuple(derive(model) for derive in DERIVES)


# ---------------------------------------------------------------------------
# Section IV non-derives, stated so a later layer cannot quietly assume them.
# ---------------------------------------------------------------------------


def decision_is_subjectification(model: EntityModel) -> Verdict:
    """Every decision-making object can be subjectified. NOT an L1 theorem.

    THE CHEAPNESS RESULT, and the reason the class definition has two conjuncts.
    It is the L1 member of a family: creation is cheap at L0, where `rival`
    creates a realm it does not inhabit; self-ascription is cheap at L2, where
    `default-functional-entity` represents as creator with an invariant will
    sourced from outside; deciding is cheap here.
    """
    for obj in model.objects:
        if obj in model.decides and obj not in model.subjectifiable:
            return Verdict(
                "nd-decision-is-subjectification", Status.FAILS_IN_MODEL, (obj,),
                "this object decides and cannot be occupied from the inside",
            )
    return Verdict("nd-decision-is-subjectification", Status.HOLDS_IN_MODEL)


def subjectifiable_decides(model: EntityModel) -> Verdict:
    """Everything subjectifiable makes decisions. NOT an L1 theorem.

    The other direction. Together with `decision_is_subjectification` this shows
    both limbs of `ax-entity-class` are load-bearing: neither conjunct implies
    the other, so the class is properly narrower than each.
    """
    for obj in model.objects:
        if obj in model.subjectifiable and obj not in model.decides:
            return Verdict(
                "nd-subjectifiable-decides", Status.FAILS_IN_MODEL, (obj,),
                "this object can be occupied from the inside and decides nothing",
            )
    return Verdict("nd-subjectifiable-decides", Status.HOLDS_IN_MODEL)


def entities_are_linguistic(model: EntityModel) -> Verdict:
    """Every entity is linguistic. NOT an L1 theorem, and the open problem's shape.

    `d_entity_via_tom_is_linguistic` binds the theory-of-mind ROUTE to language.
    This asks the stronger question about the CLASS, and the axioms do not
    deliver it: `ax-subjectify-via-tom` is one-way, so a structure may make an
    object subjectifiable without its thinking being representable, and nothing
    then requires language.

    WHAT A FAILURE HERE DOES AND DOES NOT SHOW. It shows the four axioms do not
    rule out a non-linguistic entity. It does NOT show that one exists. Whether
    anything real answers to such a structure is precisely
    nd-nonlinguistic-subjectification, which this module leaves open and which no
    finite structure can settle -- a model is a formal object, and Tyler's own
    hedge, "if we do", is about the world.
    """
    for obj in model.objects:
        if obj in model.entities and obj not in model.linguistic:
            return Verdict(
                "nd-entities-are-linguistic", Status.FAILS_IN_MODEL, (obj,),
                "this entity is not reached by anything language carries",
            )
    return Verdict("nd-entities-are-linguistic", Status.HOLDS_IN_MODEL)


# ---------------------------------------------------------------------------
# Canonical structures.
# ---------------------------------------------------------------------------


def canonical_model() -> EntityModel:
    """The four objects L1 is about, in one structure satisfying all four axioms.

        deciding-program      decides, representable, linguistic -> ENTITY
        opaque-decider        decides only                       -> not an entity
        inert-subject         subjectifiable only                -> not an entity
        nonlinguistic-subject decides, subjectifiable, no ToM    -> ENTITY

    The first is Tyler's program case. The second and third are the two
    countermodels that separate the conjuncts of `ax-entity-class`. The fourth is
    the one that keeps the open problem open: it is an entity that the
    theory-of-mind route does not reach, so nothing makes it linguistic.

    NAMING IS NOT INTERPRETATION. No object here is called a person, an animal or
    a machine, and none should be. L1 licenses no reading of its carrier, exactly
    as L0 licenses no reading of a realm as a person or a world.
    """
    return EntityModel(
        name="canonical",
        objects=(
            "deciding-program",
            "opaque-decider",
            "inert-subject",
            "nonlinguistic-subject",
        ),
        decides=frozenset({"deciding-program", "opaque-decider", "nonlinguistic-subject"}),
        subjectifiable=frozenset(
            {"deciding-program", "inert-subject", "nonlinguistic-subject"}
        ),
        tom_representable=frozenset({"deciding-program"}),
        linguistic=frozenset({"deciding-program"}),
        entities=frozenset({"deciding-program", "nonlinguistic-subject"}),
        will_representable=frozenset({"deciding-program", "nonlinguistic-subject"}),
    )


def linguistic_model() -> EntityModel:
    """The canonical model with the non-linguistic entity removed.

    Every entity here IS linguistic, which is what makes the pair informative:
    the difference between this structure and `canonical_model` is the difference
    between a theory that binds its class to language and one that binds only the
    theory-of-mind route to it. Both satisfy all four axioms, so the axioms do
    not choose between them, and that undecidedness is nd-nonlinguistic-
    subjectification seen from the model side.
    """
    return EntityModel(
        name="linguistic",
        objects=("deciding-program", "opaque-decider", "inert-subject"),
        decides=frozenset({"deciding-program", "opaque-decider"}),
        subjectifiable=frozenset({"deciding-program", "inert-subject"}),
        tom_representable=frozenset({"deciding-program"}),
        linguistic=frozenset({"deciding-program"}),
        entities=frozenset({"deciding-program"}),
        will_representable=frozenset({"deciding-program"}),
    )


def without_entity_class() -> EntityModel:
    """`opaque-decider` declared an entity without being subjectifiable."""
    base = canonical_model()
    return EntityModel(
        name="without-entity-class",
        objects=base.objects,
        decides=base.decides,
        subjectifiable=base.subjectifiable,
        tom_representable=base.tom_representable,
        linguistic=base.linguistic,
        entities=base.entities | {"opaque-decider"},
        will_representable=base.will_representable | {"opaque-decider"},
    )


def without_subjectify_via_tom() -> EntityModel:
    """`opaque-decider` made representable while staying unsubjectifiable."""
    base = canonical_model()
    return EntityModel(
        name="without-subjectify-via-tom",
        objects=base.objects,
        decides=base.decides,
        subjectifiable=base.subjectifiable,
        tom_representable=base.tom_representable | {"opaque-decider"},
        linguistic=base.linguistic | {"opaque-decider"},
        entities=base.entities,
        will_representable=base.will_representable,
    )


def without_tom_via_language() -> EntityModel:
    """`deciding-program` representable without language.

    The structure that prices `ax-tom-via-language`. Deleting the assumption does
    not leave the rest standing: `d-entity-via-tom-is-linguistic` fails here, and
    it fails at exactly the object the assumption was about.
    """
    base = canonical_model()
    return EntityModel(
        name="without-tom-via-language",
        objects=base.objects,
        decides=base.decides,
        subjectifiable=base.subjectifiable,
        tom_representable=base.tom_representable,
        linguistic=frozenset(),
        entities=base.entities,
        will_representable=base.will_representable,
    )


def without_entity_is_will_representable() -> EntityModel:
    """`inert-subject` representable as bearing a will without being an entity.

    The structure that prices the second declaration. It is a coherent-looking
    object -- you can tell a story about its will, and it decides nothing -- and
    the coextension is exactly what rules it out. Deleting the coextension
    readmits it, and `d_will_representable_decides` fails at it.
    """
    base = canonical_model()
    return EntityModel(
        name="without-entity-is-will-representable",
        objects=base.objects,
        decides=base.decides,
        subjectifiable=base.subjectifiable,
        tom_representable=base.tom_representable,
        linguistic=base.linguistic,
        entities=base.entities,
        will_representable=base.will_representable | {"inert-subject"},
    )


MODELS = (canonical_model, linguistic_model)
INDEPENDENCE_MODELS = (
    without_entity_class,
    without_subjectify_via_tom,
    without_tom_via_language,
    without_entity_is_will_representable,
)


def entity_refuted_by(claim: str, verdict: Verdict, model: EntityModel) -> str:
    """Report a conclusive refutation, or raise if the structure cannot refute.

    A structure only refutes a universal claim when it satisfies every axiom of
    the layer. A failure inside a non-model shows nothing about the theory, so
    this raises rather than returning a softer result.
    """
    _name(claim, "claim")
    if not is_model(model):
        raise NotAnEntityModel(
            f"{model.name!r} fails {', '.join(failed_axioms(model))} and so refutes nothing"
        )
    if verdict.status is not Status.FAILS_IN_MODEL:
        raise ValueError("a refutation requires a failure to point at")
    return (
        f"REFUTED: {claim} is not a consequence of the L1 axioms. "
        f"Countermodel {model.name!r} satisfies all {len(AXIOMS)} axioms and fails at "
        f"{', '.join(verdict.witness)} ({verdict.note})."
    )
