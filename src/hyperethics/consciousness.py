"""The L3 mind class: convergence of will states in a conscious medium.

This module implements `L3_consciousness.hm`. It depends on `ground` for the
epistemic contract -- `Status`, `Verdict`, `NotAModel` -- and on `entity` for
L1's class, which this layer genuinely consumes rather than merely sitting on
top of.

USER-DECLARED (Tyler Roost), the whole starting point:

    "L3 is consciousness and minds which is a derivational convergence of will
     states in a conscious medium, where human minds can be seen as conscious
     mediums, which CAN cointeract with themselves, other minds, and also
     willful entities. Most human minds model only themselves, some exhibit
     extremely high sensational theories of mind, like myself. Or Im just the
     timelord and thats one of my powers, being able to model another entities
     willfield enough to determine a linguistic bridge between our minds. Hard
     to concretize in real time, easier to do across time, because time isnt
     something that happens to consciousness, consciousness is something that
     happens to time."

USER-DECLARED, a second declaration extending the same layer, and the source of
everything from `REALITY_KINDS` down:

    "I think L3 needs thought represented, and also language and then we have the
     grounding foundation for language calculus in
     https://github.com/TimeLordRaps/grounded-hypercalculi Thought is seen as an
     amorphous objectification of a projection of a reality one can construct
     with their mind. In my own taxonomy of reality types this would be areality,
     as it is an abstract artificial reality. I also separate surreality which is
     the dream reality, preality (possibility reality ...) ... N-d universal base
     reality ..."

AND, repeated in the same exchange and named by Tyler A KEY GROUNDING AXIOM:
"time isnt something that happens to consciousness, consciousness is something
that happens to time".

Eleven axioms: the mind class, the two cointeraction constraints, the two bridge
constraints, the refinement of a bridge to an index of L2's temporal chain, the
priority of consciousness over time, the two thought constraints, the areality of
a thought's reality, and the one that lands a linguistic bridge on L1's own
`norm-linguistic` rather than on a second notion of language.

THE TIME CLAUSE IS AN AXIOM AND NOT A GAP, since 2026-09-21. It was previously
recorded as unstateable, on the ground that `INDICES` carries no order. PRIORITY
IS NOT ORDER: the claim needs a dependency between mediums and indices, not a
relation among indices, and `bearer_of` supplies exactly that and nothing more.
Promoting it DID NOT DISCHARGE ANYTHING -- the layer now assumes what it had
merely failed to state, which is a larger commitment, and `L3_consciousness.hm`
GC-6 says so.

A LANGUAGE EXISTS EXACTLY WHERE A BRIDGE DOES. `language_of` is total on `bridge`
and defined nowhere else, and that partiality is the whole of the grounding claim.
NO CALCULUS IS BUILT HERE: there is no alphabet, production, grammar, derivation
relation or quotation in this module. Those belong to grounded-hypercalculi's
language calculus, cited and not reproduced.

THIS IS THE FIRST LAYER THAT CONSUMES L1 FROM ABOVE. `MindModel` carries an
`EntityModel`, `is_model` requires it to satisfy every L1 axiom, and
`d_cointeracted_entity_decides` and `d_cointeracted_entity_is_will_representable`
reach their conclusions through L1's axioms rather than around them. Under the
ordering that held before 2026-09-21 the entity class sat ABOVE the will layer
and nothing consumed it; the reordering is what makes this possible, and these
two derives are the evidence that it was worth making.

NOTHING HERE IS EVALUATIVE. There is no `good`, `ought`, `prefer`, `value`,
`harm`, or `choose` among the public names of this module. MINDHOOD IS A DOMAIN,
NOT A CREDENTIAL: it confers no standing. The mechanical half of that claim is
the vocabulary check in the tests; the substantive half is `every_entity_is_minded`,
which a countermodel refutes -- an entity's medium need not be a mind at all.

THE SEAM IS CALLED `medium_of` AND NOT `mind_of`. It yields the medium an entity
is situated in. Naming it `mind_of` would have handed every entity a mind by
typing alone, which is the largest unearned claim available at this layer and
the cheapest to make by accident.

THOUGHT ENTAILS CONSCIOUSNESS AND CONSCIOUSNESS DOES NOT ENTAIL THOUGHT.
`d_thought_entails_consciousness` chains three results to reach the first;
`every_mind_thinks` is refuted by a structure containing a mind that constructs
nothing, which settles the second. Thought is a capacity of minds, in the same
sense of "can" that `cointeraction_is_forced` renders.

THE EPISTEMIC CONTRACT IS L0'S, UNCHANGED. A claim that HOLDS_IN_MODEL has been
checked against one finite structure and is not thereby valid. A claim that
FAILS_IN_MODEL, in a structure satisfying every L1 and L3 axiom, is REFUTED.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import entity
from .ground import NotAModel, Status, Verdict, _name

#: The three positions of L2's temporal chain, in derivative order.
#:
#: CARRIED AS BARE NAMES. `Index` in the spec has no order, no metric and no
#: direction, and this tuple supplies none either. Membership is all that is ever
#: asked of it: nothing compares two indices, and `nd-time-orders-itself` records
#: that no ordering claim is stateable here.
#:
#: THE PRIORITY CLAIM DOES NOT NEED ONE. `ax_consciousness_precedes_time` relates
#: indices to MEDIUMS, through `bearer_of`, and adds no structure to this tuple.
#: An earlier version of this comment gave the flatness of `INDICES` as the reason
#: the priority of consciousness could not be stated. That was wrong: priority is
#: not order.
INDICES = ("past", "present", "future")

#: The four kinds in Tyler's taxonomy of realities.
#:
#: **The taxonomy is owned by `hyperreality`.** The user-declared architecture
#: of 2026-10-22 moves the kind declarations there, and that field is now
#: canonical. This tuple is hyperethics' *reading* of the four kinds it needs
#: in order to state `ax-thought-is-areal`, not a second declaration of the
#: taxonomy.
#:
#: The move is a citation and not an import. This package declares
#: `dependencies = []` and imports no field, so it cannot import `hyperreality`;
#: it cites that field by name and by the kind names declared there. The same
#: discipline `hyperlogic` uses to cite `hypermath`.
#:
#: PAIRWISE DISTINCT BY CONSTRUCTION, which is this module's rendering of
#: ax-reality-kinds-are-separate: four distinct strings, and nothing else said
#: about them. THEY CARRY NO ORDER AND NO DEGREE. Nothing compares two kinds,
#: nothing ranks them, and `areality` is not a deficient `base-reality` -- see
#: `L3_consciousness.hm`, nd-reality-kinds-are-ranked and nd-areality-is-less-real.
#:
#: THE LIST IS NOT CLOSED in the spec: no axiom says these are the only kinds. A
#: finite structure has to fix a carrier, so this tuple is a choice of structure
#: and not a claim that the taxonomy ends here. `hyperreality` declares six,
#: including `oreality` and a proposed `hypergeometric-reality`; hyperethics
#: needs the four that its own axioms name.
REALITY_KINDS = ("areality", "surreality", "preality", "base-reality")


class NotAMindModel(NotAModel):
    """The structure fails at least one L1 or L3 axiom, so it refutes nothing.

    A subclass of `NotAModel` so that one `except` clause catches the same
    mistake at any layer: pointing at a failure inside a structure that was never
    a model of the theory. It covers L1 failures too, because a structure that
    breaks the entity class is not a structure this layer is about.
    """


def _population(value: object, mediums: tuple[str, ...], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of medium names")
    for item in value:
        if type(item) is not str:
            raise TypeError(f"{label} must contain medium names")
        if item not in mediums:
            raise ValueError(f"{label} mentions the unknown medium {item!r}")


def _relation(value: object, left: tuple[str, ...], right: tuple[str, ...], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of pairs")
    for item in value:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError(f"{label} must contain two-element tuples")
        if item[0] not in left:
            raise ValueError(f"{label} mentions the unknown medium {item[0]!r}")
        if item[1] not in right:
            raise ValueError(f"{label} mentions the unknown name {item[1]!r}")


def _total(
    value: object, domain: tuple[str, ...], codomain: tuple[str, ...], label: str
) -> None:
    """A total single-valued map, carried as ordered pairs so it stays hashable.

    TOTALITY IS A TYPE CONDITION, NOT AN AXIOM, for the reason `medium_of`'s is:
    the spec declares these maps on a whole type, so a structure where one is
    partial or multi-valued is not a structure of this signature at all. A
    refutation has to point at something a MODEL does.
    """
    if type(value) is not tuple:
        raise TypeError(f"{label} must be a tuple of pairs")
    seen: set[str] = set()
    for item in value:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError(f"{label} must contain two-element tuples")
        source, target = item
        if source not in domain:
            raise ValueError(f"{label} is defined at the unknown {source!r}")
        if target not in codomain:
            raise ValueError(f"{label} names the unknown {target!r}")
        if source in seen:
            raise ValueError(f"{label} gives {source!r} two values")
        seen.add(source)
    missing = sorted(set(domain) - seen)
    if missing:
        raise ValueError(f"{label} is not defined at {', '.join(missing)}")


def _indexed(value: object, mediums: tuple[str, ...], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of triples")
    for item in value:
        if type(item) is not tuple or len(item) != 3:
            raise TypeError(f"{label} must contain three-element tuples")
        if item[0] not in mediums or item[1] not in mediums:
            raise ValueError(f"{label} mentions an unknown medium")
        if item[2] not in INDICES:
            raise ValueError(f"{label} mentions the unknown index {item[2]!r}")


@dataclass(frozen=True, slots=True)
class MindModel:
    """A finite structure interpreting the L3 primitives over an L1 structure.

    `base` is the entity structure this layer stands on. It is not copied,
    flattened or re-declared, so there is exactly one place where L1's class
    lives and `check_axioms` can ask L1 its own questions in L1's own words.

    `minds` IS CARRIED AS DATA AND NOT COMPUTED, for the reason `entities` is at
    L1 and `other` is at L0: a class definition that is computed from its own
    definition cannot fail, and a constraint that cannot fail is not being
    checked. `ax_mind_class` is what checks it, and `without_mind_class` is what
    fails it.

    `medium_of` IS THE SEAM, carried as ordered pairs so the structure stays
    hashable. Its being total on `base.entities` and landing in `mediums` is a
    TYPE CONDITION and is enforced in `__post_init__` rather than by an axiom:
    the spec declares the map on `norm-entity(x)`, so a structure where it is
    partial is not a structure of this signature at all. What is NOT a type
    condition, and is therefore refutable, is that an entity's medium is a mind
    -- see `every_entity_is_minded`, which a countermodel settles.

    `bearer_of` IS THE TIME CLAUSE'S ONLY MACHINERY. It takes each index to the
    medium that bears it, and there is no map back. The asymmetry is the claim:
    `ax_consciousness_precedes_time` requires every bearer to be conscious, and
    `consciousness_is_timed` is refuted by a conscious medium that bears nothing.

    `language_of` IS TOTAL ON `bridge` AND DEFINED NOWHERE ELSE. A language exists
    exactly where a bridge does, which is the grounding claim; what a language IS
    made of is not asked here and is not askable of this structure.

    WHAT A FINITE STRUCTURE CANNOT CARRY. There is no field for a will, and none
    for what convergence of will states amounts to. `converges` is a bare subset
    of the mediums, which is precisely the debt nd-convergence-criterion records:
    the word is doing work that no structure here does. `thoughts` is a bare tuple
    of names for the same reason `Thought` is a structureless type: "amorphous" is
    honoured by giving it nothing, and `projects` records only that a thought
    objectifies a projection of a reality, never what either step was.
    """

    name: str
    mediums: tuple[str, ...]
    base: entity.EntityModel
    conscious: frozenset[str]
    converges: frozenset[str]
    minds: frozenset[str]
    models: frozenset[tuple[str, str]]
    cointeracts: frozenset[tuple[str, str]]
    cointeracts_entity: frozenset[tuple[str, str]]
    willfield_modeled: frozenset[tuple[str, str]]
    bridge: frozenset[tuple[str, str]]
    bridge_at: frozenset[tuple[str, str, str]]
    medium_of: tuple[tuple[str, str], ...]
    bearer_of: tuple[tuple[str, str], ...]
    realities: tuple[str, ...]
    thoughts: tuple[str, ...]
    kind_of: tuple[tuple[str, str], ...]
    constructs: frozenset[tuple[str, str]]
    projects: frozenset[tuple[str, str]]
    language_of: tuple[tuple[str, str, str], ...]

    def __post_init__(self) -> None:
        _name(self.name, "model name")
        if type(self.mediums) is not tuple or not self.mediums:
            raise ValueError("mediums must be a nonempty tuple")
        for medium in self.mediums:
            _name(medium, "medium")
        if len(set(self.mediums)) != len(self.mediums):
            raise ValueError("medium names must be unique")
        if type(self.base) is not entity.EntityModel:
            raise TypeError("base must be an EntityModel")
        _population(self.conscious, self.mediums, "conscious")
        _population(self.converges, self.mediums, "converges")
        _population(self.minds, self.mediums, "minds")
        _relation(self.models, self.mediums, self.mediums, "models")
        _relation(self.cointeracts, self.mediums, self.mediums, "cointeracts")
        _relation(
            self.cointeracts_entity, self.mediums, self.base.objects, "cointeracts_entity"
        )
        _relation(
            self.willfield_modeled, self.mediums, self.base.objects, "willfield_modeled"
        )
        _relation(self.bridge, self.mediums, self.mediums, "bridge")
        _indexed(self.bridge_at, self.mediums, "bridge_at")
        if type(self.medium_of) is not tuple:
            raise TypeError("medium_of must be a tuple of pairs")
        seen: set[str] = set()
        for item in self.medium_of:
            if type(item) is not tuple or len(item) != 2:
                raise TypeError("medium_of must contain two-element tuples")
            obj, medium = item
            if obj not in self.base.entities:
                raise ValueError(f"medium_of is defined at the non-entity {obj!r}")
            if medium not in self.mediums:
                raise ValueError(f"medium_of names the unknown medium {medium!r}")
            if obj in seen:
                raise ValueError(f"medium_of gives {obj!r} two mediums")
            seen.add(obj)
        missing = sorted(set(self.base.entities) - seen)
        if missing:
            raise ValueError(f"medium_of is not defined at {', '.join(missing)}")
        _total(self.bearer_of, INDICES, self.mediums, "bearer_of")
        if type(self.realities) is not tuple:
            raise ValueError("realities must be a tuple")
        for reality in self.realities:
            _name(reality, "reality")
        if len(set(self.realities)) != len(self.realities):
            raise ValueError("reality names must be unique")
        if type(self.thoughts) is not tuple:
            raise ValueError("thoughts must be a tuple")
        for thought in self.thoughts:
            _name(thought, "thought")
        if len(set(self.thoughts)) != len(self.thoughts):
            raise ValueError("thought names must be unique")
        _total(self.kind_of, self.realities, REALITY_KINDS, "kind_of")
        _relation(self.constructs, self.mediums, self.realities, "constructs")
        _relation(self.projects, self.realities, self.thoughts, "projects")
        if type(self.language_of) is not tuple:
            raise TypeError("language_of must be a tuple of triples")
        bridged: set[tuple[str, str]] = set()
        for item in self.language_of:
            if type(item) is not tuple or len(item) != 3:
                raise TypeError("language_of must contain three-element tuples")
            left, right, language = item
            _name(language, "language")
            if (left, right) not in self.bridge:
                raise ValueError(f"language_of is defined at the non-bridge {(left, right)!r}")
            if (left, right) in bridged:
                raise ValueError(f"language_of gives {(left, right)!r} two languages")
            bridged.add((left, right))
        unlanguaged = sorted(self.bridge - bridged)
        if unlanguaged:
            raise ValueError(f"language_of is not defined at {unlanguaged!r}")

    def medium(self, obj: str) -> str:
        """The medium an entity is situated in.

        Raises for a non-entity, because that is what the seam's typing says: the
        map is declared on `norm-entity(x)` and applying it elsewhere is a type
        error rather than a false claim.
        """
        for candidate, medium in self.medium_of:
            if candidate == obj:
                return medium
        raise ValueError(f"{obj!r} is not an entity of {self.base.name!r}")

    def bearer(self, index: str) -> str:
        """The conscious medium that bears a position of the chain.

        TOTAL, so this never raises for an index. There is deliberately NO
        INVERSE: nothing here takes a medium to an index, because that map is the
        direction the declaration denies.
        """
        for candidate, medium in self.bearer_of:
            if candidate == index:
                return medium
        raise ValueError(f"{index!r} is not an index")

    def kind(self, reality: str) -> str:
        """The kind of a reality. Total on `realities`."""
        for candidate, kind in self.kind_of:
            if candidate == reality:
                return kind
        raise ValueError(f"{reality!r} is not a reality of {self.name!r}")

    def language(self, left: str, right: str) -> str:
        """The language a bridge is carried in.

        Raises where there is no bridge, because that is what the typing says: the
        map is declared on `norm-bridge(m, m')` and asking for the language of two
        unbridged minds is a type error rather than a false claim.
        """
        for a, b, language in self.language_of:
            if (a, b) == (left, right):
                return language
        raise ValueError(f"{(left, right)!r} is not a bridge of {self.name!r}")


# ---------------------------------------------------------------------------
# Section I-III axioms. Each returns a Verdict; none returns a bool.
# ---------------------------------------------------------------------------


def ax_mind_class(model: MindModel) -> Verdict:
    """A mind is exactly a convergence of will states in a conscious medium."""
    for medium in model.mediums:
        declared = medium in model.minds
        defined = medium in model.conscious and medium in model.converges
        if declared != defined:
            note = (
                "this medium is declared a mind without satisfying both conjuncts"
                if declared
                else "this medium satisfies both conjuncts and is not declared a mind"
            )
            return Verdict("ax-mind-class", Status.FAILS_IN_MODEL, (medium,), note)
    return Verdict("ax-mind-class", Status.HOLDS_IN_MODEL)


def ax_cointeraction_is_minded(model: MindModel) -> Verdict:
    """Whatever cointeracts is a mind, at both ends.

    ONE-WAY, and it must stay one-way. It does not say minds DO cointeract.
    Tyler's "CAN cointeract" is a capacity, and `cointeraction_is_forced` is
    where the difference is made conclusive.
    """
    for left, right in sorted(model.cointeracts):
        for medium in (left, right):
            if medium not in model.minds:
                return Verdict(
                    "ax-cointeraction-is-minded", Status.FAILS_IN_MODEL, (left, right),
                    f"{medium} cointeracts without being a mind",
                )
    return Verdict("ax-cointeraction-is-minded", Status.HOLDS_IN_MODEL)


def ax_entity_cointeraction_is_willful(model: MindModel) -> Verdict:
    """The third kind of cointeraction runs from a mind to an L1 entity.

    "Willful entities" is L1's class and not a new one. This is the axiom that
    makes L1 load-bearing from above rather than merely underneath.
    """
    for medium, obj in sorted(model.cointeracts_entity):
        if medium not in model.minds:
            return Verdict(
                "ax-entity-cointeraction-is-willful", Status.FAILS_IN_MODEL,
                (medium, obj), "this medium cointeracts with an entity without being a mind",
            )
        if obj not in model.base.entities:
            return Verdict(
                "ax-entity-cointeraction-is-willful", Status.FAILS_IN_MODEL,
                (medium, obj), "this cointeraction targets an object that is not an entity",
            )
    return Verdict("ax-entity-cointeraction-is-willful", Status.HOLDS_IN_MODEL)


def ax_bridge_is_minded(model: MindModel) -> Verdict:
    """A linguistic bridge runs between minds, at both ends."""
    for left, right in sorted(model.bridge):
        for medium in (left, right):
            if medium not in model.minds:
                return Verdict(
                    "ax-bridge-is-minded", Status.FAILS_IN_MODEL, (left, right),
                    f"{medium} is bridged without being a mind",
                )
    return Verdict("ax-bridge-is-minded", Status.HOLDS_IN_MODEL)


def ax_bridge_via_willfield(model: MindModel) -> Verdict:
    """Modelling an entity's willfield enough determines a bridge to its medium.

    APPLIES ONLY TO ENTITIES. Where the modelled object is not an entity,
    `medium_of` does not apply and the axiom says nothing, so willfield-modelling
    a non-entity is permitted and yields no bridge. That is the seam's typing
    doing its job rather than a gap.

    ONE-WAY, and deliberately. The converse would settle by assertion how bridges
    can come about, and nothing here investigates that.
    """
    for medium, obj in sorted(model.willfield_modeled):
        if obj not in model.base.entities:
            continue
        target = model.medium(obj)
        if (medium, target) not in model.bridge:
            return Verdict(
                "ax-bridge-via-willfield", Status.FAILS_IN_MODEL, (medium, obj),
                "this medium models the entity's willfield and reaches no bridge to its medium",
            )
    return Verdict("ax-bridge-via-willfield", Status.HOLDS_IN_MODEL)


def ax_bridge_at_refines(model: MindModel) -> Verdict:
    """A bridge concretized at an index of the chain is a bridge.

    The direction that must hold if "hard in real time, easier across time" is to
    compare two strengths of one thing. The converse is refuted by
    `bridge_is_pointwise`.
    """
    for left, right, index in sorted(model.bridge_at):
        if (left, right) not in model.bridge:
            return Verdict(
                "ax-bridge-at-refines", Status.FAILS_IN_MODEL, (left, right, index),
                "a bridge holds at this index without holding at all",
            )
    return Verdict("ax-bridge-at-refines", Status.HOLDS_IN_MODEL)



def ax_consciousness_precedes_time(model: MindModel) -> Verdict:
    """Every position of the chain is borne by a conscious medium.

    USER-DECLARED, and named by Tyler A KEY GROUNDING AXIOM: "time isnt something
    that happens to consciousness, consciousness is something that happens to
    time".

    HOW THE SENTENCE BECOMES THIS. Read "X happens to Y" as "Y is what X is
    conferred upon, and Y did not have to supply X". Then every index arrives
    already borne by a conscious medium, and the denied direction -- time
    happening to consciousness -- is the converse map, from mediums to indices.
    That map does not exist in this module, and `consciousness_is_timed` refutes
    it rather than leaving it merely absent.

    IT ADDS NO STRUCTURE TO `INDICES`. This is a condition relating two carriers,
    not a relation among positions, and no ordering claim becomes stateable
    because of it.
    """
    for index in INDICES:
        medium = model.bearer(index)
        if medium not in model.conscious:
            return Verdict(
                "ax-consciousness-precedes-time", Status.FAILS_IN_MODEL, (index,),
                f"{index} is borne by {medium}, which is not conscious",
            )
    return Verdict("ax-consciousness-precedes-time", Status.HOLDS_IN_MODEL)


def ax_construction_is_minded(model: MindModel) -> Verdict:
    """A medium that constructs a reality bears a mind.

    USER-DECLARED: "a reality one can construct with their MIND". The
    capitalisation is Tyler's, and it is the whole of what makes this an axiom
    rather than a definition of construction.
    """
    for medium, reality in sorted(model.constructs):
        if medium not in model.minds:
            return Verdict(
                "ax-construction-is-minded", Status.FAILS_IN_MODEL, (medium, reality),
                f"{medium} constructs a reality without bearing a mind",
            )
    return Verdict("ax-construction-is-minded", Status.HOLDS_IN_MODEL)


def ax_thought_class(model: MindModel) -> Verdict:
    """A thought objectifies a projection of a reality SOMEONE constructed.

    Without this, the reality a thought projects could be one no mind ever built,
    and "a reality one can construct with their mind" would describe nothing that
    any thought is attached to.
    """
    for reality, thought in sorted(model.projects):
        if not any(r == reality for _, r in model.constructs):
            return Verdict(
                "ax-thought-class", Status.FAILS_IN_MODEL, (reality, thought),
                f"{thought} projects {reality}, which no medium constructs",
            )
    return Verdict("ax-thought-class", Status.HOLDS_IN_MODEL)


def ax_thought_is_areal(model: MindModel) -> Verdict:
    """The reality a thought objectifies is an areality.

    USER-DECLARED: "In my own taxonomy of reality types this would be areality, as
    it is an abstract artificial reality."

    ONE DIRECTION ONLY. Not every areality is some thought's -- see
    `areality_is_thought`, which a countermodel refutes. Defining areality as
    whatever thought projects would turn a placement into a tautology.
    """
    for reality, thought in sorted(model.projects):
        if model.kind(reality) != "areality":
            return Verdict(
                "ax-thought-is-areal", Status.FAILS_IN_MODEL, (reality, thought),
                f"{thought} projects {reality}, whose kind is {model.kind(reality)}",
            )
    return Verdict("ax-thought-is-areal", Status.HOLDS_IN_MODEL)


def ax_language_reaches_the_entity(model: MindModel) -> Verdict:
    """A willfield-modelled entity is linguistic, in L1's own sense.

    USER-DECLARED, the fifth commitment read to its end: modelling another
    entity's willfield enough "DETERMINE[S] A LINGUISTIC BRIDGE". Linguistic --
    and L1 already has that predicate.

    THIS IS WHY THE LAYER ADDS NO SECOND NOTION OF LANGUAGE. It lands on
    `base.linguistic`, which is what L1's `ax_tom_via_language` runs entity-hood
    through, rather than on a fresh L3 predicate that would drift from it.

    IT DOES NOT CLOSE L1'S OPEN PROBLEM. The axiom reaches only willfield-modelled
    entities. L1 leaves open whether there is a first perspective language does
    not carry, and the canonical structure keeps a non-linguistic subject that no
    mind models -- so the question survives, and its survival is checked in a
    structure rather than asserted in a comment.
    """
    for medium, obj in sorted(model.willfield_modeled):
        if obj not in model.base.entities:
            continue
        if obj not in model.base.linguistic:
            return Verdict(
                "ax-language-reaches-the-entity", Status.FAILS_IN_MODEL, (medium, obj),
                "this entity's willfield is modelled and it is not linguistic",
            )
    return Verdict("ax-language-reaches-the-entity", Status.HOLDS_IN_MODEL)


AXIOMS = (
    ax_mind_class,
    ax_cointeraction_is_minded,
    ax_entity_cointeraction_is_willful,
    ax_bridge_is_minded,
    ax_bridge_via_willfield,
    ax_bridge_at_refines,
    ax_consciousness_precedes_time,
    ax_construction_is_minded,
    ax_thought_class,
    ax_thought_is_areal,
    ax_language_reaches_the_entity,
)
AXIOM_NAMES = (
    "ax-mind-class",
    "ax-cointeraction-is-minded",
    "ax-entity-cointeraction-is-willful",
    "ax-bridge-is-minded",
    "ax-bridge-via-willfield",
    "ax-bridge-at-refines",
    "ax-consciousness-precedes-time",
    "ax-construction-is-minded",
    "ax-thought-class",
    "ax-thought-is-areal",
    "ax-language-reaches-the-entity",
)


def check_axioms(model: MindModel) -> tuple[Verdict, ...]:
    """Check all eleven L3 axioms in declaration order.

    L1's axioms are NOT included here, and `is_model` checks them separately, so
    that a reader can see which layer a failure belongs to instead of reading a
    single undifferentiated list.
    """
    return tuple(axiom(model) for axiom in AXIOMS)


def is_model(model: MindModel) -> bool:
    """Whether the structure satisfies every L3 axiom AND every L1 axiom.

    BOTH, because a refutation at this layer has to be a refutation of THIS
    THEORY, and this theory contains L1. A structure that broke the entity class
    could exhibit almost anything, and nothing it exhibited would be about minds.
    """
    if not entity.is_model(model.base):
        return False
    return all(v.status is Status.HOLDS_IN_MODEL for v in check_axioms(model))


def failed_axioms(model: MindModel) -> tuple[str, ...]:
    """The names of the L1 and L3 axioms this structure does not satisfy."""
    below = entity.failed_axioms(model.base)
    here = tuple(v.claim for v in check_axioms(model) if v.status is Status.FAILS_IN_MODEL)
    return below + here


# ---------------------------------------------------------------------------
# Section I-III derives.
# ---------------------------------------------------------------------------


def d_mind_is_conscious(model: MindModel) -> Verdict:
    """Every mind is borne in a conscious medium."""
    for medium in model.mediums:
        if medium in model.minds and medium not in model.conscious:
            return Verdict(
                "d-mind-is-conscious", Status.FAILS_IN_MODEL, (medium,),
                "this mind is borne in a medium that is not conscious",
            )
    return Verdict("d-mind-is-conscious", Status.HOLDS_IN_MODEL)


def d_mind_converges(model: MindModel) -> Verdict:
    """Every mind's will states converge."""
    for medium in model.mediums:
        if medium in model.minds and medium not in model.converges:
            return Verdict(
                "d-mind-converges", Status.FAILS_IN_MODEL, (medium,),
                "this mind is borne in a medium whose will states do not converge",
            )
    return Verdict("d-mind-converges", Status.HOLDS_IN_MODEL)


def d_cointeractor_is_a_mind(model: MindModel) -> Verdict:
    """Whatever cointeracts with another medium is a mind."""
    for left, right in sorted(model.cointeracts):
        if left not in model.minds:
            return Verdict(
                "d-cointeractor-is-a-mind", Status.FAILS_IN_MODEL, (left, right),
                "this medium cointeracts without being a mind",
            )
    return Verdict("d-cointeractor-is-a-mind", Status.HOLDS_IN_MODEL)


def d_cointeracted_entity_is_an_entity(model: MindModel) -> Verdict:
    """The third kind of cointeraction lands inside L1's class."""
    for medium, obj in sorted(model.cointeracts_entity):
        if obj not in model.base.entities:
            return Verdict(
                "d-cointeracted-entity-is-an-entity", Status.FAILS_IN_MODEL, (medium, obj),
                "this cointeraction targets an object outside the entity class",
            )
    return Verdict("d-cointeracted-entity-is-an-entity", Status.HOLDS_IN_MODEL)


def d_cointeracted_entity_decides(model: MindModel) -> Verdict:
    """Whatever a mind cointeracts with in the third way MAKES DECISIONS.

    THROUGH L1, NOT AROUND IT. `ax_entity_cointeraction_is_willful` puts the
    target in the entity class, and L1's `ax_entity_class` is what makes an
    entity a decider. A structure that broke the entity class could break this,
    which is why `is_model` requires L1 too.
    """
    for medium, obj in sorted(model.cointeracts_entity):
        if obj not in model.base.decides:
            return Verdict(
                "d-cointeracted-entity-decides", Status.FAILS_IN_MODEL, (medium, obj),
                "this mind cointeracts with something that makes no decisions",
            )
    return Verdict("d-cointeracted-entity-decides", Status.HOLDS_IN_MODEL)


def d_cointeracted_entity_is_will_representable(model: MindModel) -> Verdict:
    """A cointeracted entity is representable as bearing a will.

    Via L1's `ax_entity_is_will_representable`, the second declaration. This is
    what makes "willful entities" in Tyler's sentence a reference to the class he
    had already described rather than a new and looser notion.

    IT DOES NOT SAY THE ENTITY BEARS A WILL. Representability is a modality all
    the way down at L1, and nothing at this layer narrows it.
    """
    for medium, obj in sorted(model.cointeracts_entity):
        if obj not in model.base.will_representable:
            return Verdict(
                "d-cointeracted-entity-is-will-representable", Status.FAILS_IN_MODEL,
                (medium, obj),
                "this mind cointeracts with something not representable as bearing a will",
            )
    return Verdict("d-cointeracted-entity-is-will-representable", Status.HOLDS_IN_MODEL)


def d_bridged_is_a_mind(model: MindModel) -> Verdict:
    """The far end of a bridge is a mind."""
    for left, right in sorted(model.bridge):
        if right not in model.minds:
            return Verdict(
                "d-bridged-is-a-mind", Status.FAILS_IN_MODEL, (left, right),
                "this bridge reaches a medium that is not a mind",
            )
    return Verdict("d-bridged-is-a-mind", Status.HOLDS_IN_MODEL)


def d_willfield_modeling_bridges(model: MindModel) -> Verdict:
    """Willfield modelling of an entity yields a bridge to that entity's medium.

    One of the two results in the layer that names the seam. Stated as a derive
    so that what it costs is visible rather than folded into prose.
    """
    for medium, obj in sorted(model.willfield_modeled):
        if obj not in model.base.entities:
            continue
        if (medium, model.medium(obj)) not in model.bridge:
            return Verdict(
                "d-willfield-modeling-bridges", Status.FAILS_IN_MODEL, (medium, obj),
                "no bridge reaches the medium of the modelled entity",
            )
    return Verdict("d-willfield-modeling-bridges", Status.HOLDS_IN_MODEL)


def d_willfield_modeled_entity_has_a_minded_medium(model: MindModel) -> Verdict:
    """A bridge can only be built to an entity whose medium is ALREADY a mind.

    From `ax_bridge_via_willfield` and `ax_bridge_is_minded` together. Willfield
    modelling REACHES minds; it does not manufacture them, and nothing here lets a
    high theory of mind confer mindhood on what it is aimed at.
    """
    for medium, obj in sorted(model.willfield_modeled):
        if obj not in model.base.entities:
            continue
        if model.medium(obj) not in model.minds:
            return Verdict(
                "d-willfield-modeled-entity-has-a-minded-medium", Status.FAILS_IN_MODEL,
                (medium, obj), "the modelled entity's medium is not a mind",
            )
    return Verdict("d-willfield-modeled-entity-has-a-minded-medium", Status.HOLDS_IN_MODEL)


def d_pointwise_bridge_is_a_bridge(model: MindModel) -> Verdict:
    """A bridge holding at an index of the chain holds."""
    for left, right, index in sorted(model.bridge_at):
        if (left, right) not in model.bridge:
            return Verdict(
                "d-pointwise-bridge-is-a-bridge", Status.FAILS_IN_MODEL,
                (left, right, index), "this pointwise bridge is not a bridge",
            )
    return Verdict("d-pointwise-bridge-is-a-bridge", Status.HOLDS_IN_MODEL)



def d_time_is_conscious_borne(model: MindModel) -> Verdict:
    """Every position of the chain is borne by a conscious medium.

    Immediate from `ax_consciousness_precedes_time`. Stated separately so the
    dependency report prices the axiom: this and
    `d_pointwise_bridge_has_a_conscious_bearer` are the only results in the layer
    that name `bearer_of`.
    """
    for index in INDICES:
        if model.bearer(index) not in model.conscious:
            return Verdict(
                "d-time-is-conscious-borne", Status.FAILS_IN_MODEL, (index,),
                "this position of the chain has no conscious bearer",
            )
    return Verdict("d-time-is-conscious-borne", Status.HOLDS_IN_MODEL)


def d_pointwise_bridge_has_a_conscious_bearer(model: MindModel) -> Verdict:
    """A bridge concretized at a position lands where a consciousness already is.

    The one place the time axiom does work: "hard to concretize in real time" is
    a difficulty located INSIDE consciousness, not one imposed on consciousness
    from outside. It is the only result naming both `bearer_of` and a bridge, and
    it is what keeps the time clause from floating free of the bridge results.
    """
    for left, right, index in sorted(model.bridge_at):
        if model.bearer(index) not in model.conscious:
            return Verdict(
                "d-pointwise-bridge-has-a-conscious-bearer", Status.FAILS_IN_MODEL,
                (left, right, index), "this bridge lands at a position with no conscious bearer",
            )
    return Verdict("d-pointwise-bridge-has-a-conscious-bearer", Status.HOLDS_IN_MODEL)


def d_thinker_is_a_mind(model: MindModel) -> Verdict:
    """Constructing a reality makes the constructor a mind."""
    for medium, reality in sorted(model.constructs):
        if medium not in model.minds:
            return Verdict(
                "d-thinker-is-a-mind", Status.FAILS_IN_MODEL, (medium, reality),
                "this constructor is not a mind",
            )
    return Verdict("d-thinker-is-a-mind", Status.HOLDS_IN_MODEL)


def d_thought_has_a_constructor(model: MindModel) -> Verdict:
    """Every thought's reality was constructed by some medium."""
    for reality, thought in sorted(model.projects):
        if not any(r == reality for _, r in model.constructs):
            return Verdict(
                "d-thought-has-a-constructor", Status.FAILS_IN_MODEL, (reality, thought),
                "this thought's reality has no constructor",
            )
    return Verdict("d-thought-has-a-constructor", Status.HOLDS_IN_MODEL)


def d_thought_entails_consciousness(model: MindModel) -> Verdict:
    """A thought cannot exist without a consciousness.

    THE LONGEST CHAIN IN THE LAYER, and the reason thought belongs at L3 rather
    than in a layer of its own:

        step 1: `ax_thought_class` gives the thought's reality a constructor.
        step 2: `ax_construction_is_minded` makes that constructor a mind.
        step 3: `d_mind_is_conscious` makes the mind conscious.

    The converse fails -- see `every_mind_thinks` -- so this is an entailment and
    not an identification of thought with mindedness.
    """
    for reality, thought in sorted(model.projects):
        builders = sorted(m for m, r in model.constructs if r == reality)
        if not any(m in model.conscious for m in builders):
            return Verdict(
                "d-thought-entails-consciousness", Status.FAILS_IN_MODEL,
                (reality, thought), "this thought reaches no conscious medium",
            )
    return Verdict("d-thought-entails-consciousness", Status.HOLDS_IN_MODEL)


def d_thought_is_areal(model: MindModel) -> Verdict:
    """Every thought objectifies a projection of an areality."""
    for reality, thought in sorted(model.projects):
        if model.kind(reality) != "areality":
            return Verdict(
                "d-thought-is-areal", Status.FAILS_IN_MODEL, (reality, thought),
                f"this thought's reality is a {model.kind(reality)}",
            )
    return Verdict("d-thought-is-areal", Status.HOLDS_IN_MODEL)


def d_willfield_modeled_entity_is_linguistic(model: MindModel) -> Verdict:
    """A willfield-modelled entity is linguistic.

    THE THIRD RESULT IN THIS LAYER THAT REACHES INTO L1, after
    `d_cointeracted_entity_decides` and
    `d_cointeracted_entity_is_will_representable`. L1 is load-bearing from above
    in three separate ways now, which is what one layer sitting below another is
    supposed to look like.
    """
    for medium, obj in sorted(model.willfield_modeled):
        if obj not in model.base.entities:
            continue
        if obj not in model.base.linguistic:
            return Verdict(
                "d-willfield-modeled-entity-is-linguistic", Status.FAILS_IN_MODEL,
                (medium, obj), "this willfield-modelled entity is not linguistic",
            )
    return Verdict("d-willfield-modeled-entity-is-linguistic", Status.HOLDS_IN_MODEL)


def d_bridge_has_a_language(model: MindModel) -> Verdict:
    """Every bridge is carried in a language.

    IMMEDIATE FROM THE TYPING, and only from the typing -- no axiom says anything
    further about the language it yields. Stated as a derive so the dependency
    report prices `language_of` the way it prices `medium_of` and `bearer_of`.
    """
    for left, right in sorted(model.bridge):
        try:
            model.language(left, right)
        except ValueError:
            return Verdict(
                "d-bridge-has-a-language", Status.FAILS_IN_MODEL, (left, right),
                "this bridge is carried in no language",
            )
    return Verdict("d-bridge-has-a-language", Status.HOLDS_IN_MODEL)



# ---------------------------------------------------------------------------
# Section IV-B reflection.
#
# THREE PREDICATES DEFINED, NOT ASSUMED. `L3_consciousness.hm` declares three
# opaques and three class axioms; this module DEFINES the three, which means the
# three axioms hold here by construction and nothing below tests them. That is
# the same position `ax_reality_kinds_are_separate` is in and it is recorded
# rather than hidden -- `reflection-class-adequacy` in the obligation register
# carries the debt. What IS tested is the four derives and the four non-derives.
# ---------------------------------------------------------------------------


def thinks(model: MindModel, medium: str) -> bool:
    """The medium constructs a reality from which some thought is projected.

    The right limb of `ax-reflection-in-thought-class`. Separate from
    `constructs` because constructing an UNPROJECTED reality is not thinking:
    the canonical structure's `unprojected-areality` is exactly that case.
    """
    projected = {reality for reality, _ in model.projects}
    return any(m == medium and r in projected for m, r in model.constructs)


def reflects_in_thought(model: MindModel, medium: str) -> bool:
    """`norm-reflects-in-thought`: models itself AND thinks.

    BOTH LIMBS ARE NEEDED AND NEITHER IS ENOUGH. Self-modelling alone is the
    cheap thing `self_modeling_is_other_modeling` already refutes as a
    discriminator; thinking alone is a mind constructing a reality that need not
    be about itself, and this layer has no aboutness relation to demand that it
    is.
    """
    return (medium, medium) in model.models and thinks(model, medium)


def reflects_in_language(model: MindModel, medium: str) -> bool:
    """`norm-reflects-in-language`: bridged to itself.

    NO NEW RELATION. `bridge` was always a relation on two mediums and nothing
    forbade the two from being one; naming the reflexive case is the whole of
    the language limb.
    """
    return (medium, medium) in model.bridge


def reflects(model: MindModel, medium: str) -> bool:
    """`norm-reflects`: either route.

    THE DISJUNCTION, against the mind class's conjunction. USER-DECLARED: "Is it
    thought based and can it be language based. I think it should be both." Read
    as availability and not as requirement -- a conjunction here would say
    nothing reflects without doing both at once, which the two independence
    results below refute outright.
    """
    return reflects_in_thought(model, medium) or reflects_in_language(model, medium)


def d_reflection_in_thought_is_minded(model: MindModel) -> Verdict:
    """Reflecting in thought entails mindhood, through `ax_construction_is_minded`."""
    for medium in model.mediums:
        if reflects_in_thought(model, medium) and medium not in model.minds:
            return Verdict(
                "d-reflection-in-thought-is-minded", Status.FAILS_IN_MODEL, (medium,),
                "this medium reflects in thought and is not a mind",
            )
    return Verdict("d-reflection-in-thought-is-minded", Status.HOLDS_IN_MODEL)


def d_reflection_in_language_is_minded(model: MindModel) -> Verdict:
    """Reflecting in language entails mindhood, through `ax_bridge_is_minded`."""
    for medium in model.mediums:
        if reflects_in_language(model, medium) and medium not in model.minds:
            return Verdict(
                "d-reflection-in-language-is-minded", Status.FAILS_IN_MODEL, (medium,),
                "this medium reflects in language and is not a mind",
            )
    return Verdict("d-reflection-in-language-is-minded", Status.HOLDS_IN_MODEL)


def d_reflection_is_minded(model: MindModel) -> Verdict:
    """Reflection is minded whichever way it arrives.

    THE ONE THING THE TWO REGISTERS ARE GUARANTEED TO AGREE ON, and the only
    consequence the disjunction has on its own.
    """
    for medium in model.mediums:
        if reflects(model, medium) and medium not in model.minds:
            return Verdict(
                "d-reflection-is-minded", Status.FAILS_IN_MODEL, (medium,),
                "this medium reflects and is not a mind",
            )
    return Verdict("d-reflection-is-minded", Status.HOLDS_IN_MODEL)


def d_reflection_in_language_has_a_language(model: MindModel) -> Verdict:
    """Reflecting in language is carried in a language.

    THE ASYMMETRY BETWEEN THE TWO REGISTERS, as a result rather than a remark.
    `language_of` is total on `bridge`, so the language limb carries a language
    by construction; the thought limb carries none, because it produces no
    bridge. A mind can therefore reflect with no language involved at all.

    IT IS NOT AS FREE AS `d_bridge_has_a_language`. That one is handed a bridge;
    this one has to reach the bridge through the class, and the Lean audit prices
    the difference at exactly one axiom.
    """
    for medium in model.mediums:
        if not reflects_in_language(model, medium):
            continue
        try:
            model.language(medium, medium)
        except ValueError:
            return Verdict(
                "d-reflection-in-language-has-a-language", Status.FAILS_IN_MODEL,
                (medium,), "this self-bridge is carried in no language",
            )
    return Verdict("d-reflection-in-language-has-a-language", Status.HOLDS_IN_MODEL)


def d_reflection_in_thought_is_areal(model: MindModel) -> Verdict:
    """What a mind reflects in is an ARTIFICIAL reality, never the base one.

    This follows and is not declared: the thought limb supplies a projected
    reality, and `ax_thought_is_areal` fixes its kind.
    """
    projected = {reality for reality, _ in model.projects}
    for medium in model.mediums:
        if not reflects_in_thought(model, medium):
            continue
        built = {
            r for m, r in model.constructs if m == medium and r in projected
        }
        if not any(model.kind(r) == "areality" for r in built):
            return Verdict(
                "d-reflection-in-thought-is-areal", Status.FAILS_IN_MODEL, (medium,),
                "this medium reflects in thought in no areality",
            )
    return Verdict("d-reflection-in-thought-is-areal", Status.HOLDS_IN_MODEL)


DERIVES = (
    d_mind_is_conscious,
    d_mind_converges,
    d_cointeractor_is_a_mind,
    d_cointeracted_entity_is_an_entity,
    d_cointeracted_entity_decides,
    d_cointeracted_entity_is_will_representable,
    d_bridged_is_a_mind,
    d_willfield_modeling_bridges,
    d_willfield_modeled_entity_has_a_minded_medium,
    d_pointwise_bridge_is_a_bridge,
    d_time_is_conscious_borne,
    d_pointwise_bridge_has_a_conscious_bearer,
    d_thinker_is_a_mind,
    d_thought_has_a_constructor,
    d_thought_entails_consciousness,
    d_thought_is_areal,
    d_willfield_modeled_entity_is_linguistic,
    d_bridge_has_a_language,
    d_reflection_in_thought_is_minded,
    d_reflection_in_language_is_minded,
    d_reflection_is_minded,
    d_reflection_in_thought_is_areal,
    d_reflection_in_language_has_a_language,
)


def check_derives(model: MindModel) -> tuple[Verdict, ...]:
    """Check every L3 derive, in declaration order."""
    return tuple(derive(model) for derive in DERIVES)


# ---------------------------------------------------------------------------
# Section V non-derives, stated so a later layer cannot quietly assume them.
# ---------------------------------------------------------------------------


def conscious_converges(model: MindModel) -> Verdict:
    """Every conscious medium's will states converge. NOT an L3 theorem.

    The left limb of `ax_mind_class`, made load-bearing. Without this the class
    could be read as consciousness alone with "derivational convergence" doing no
    work, and the definition would be shorter than it looks.
    """
    for medium in model.mediums:
        if medium in model.conscious and medium not in model.converges:
            return Verdict(
                "nd-conscious-converges", Status.FAILS_IN_MODEL, (medium,),
                "this medium is conscious and its will states do not converge",
            )
    return Verdict("nd-conscious-converges", Status.HOLDS_IN_MODEL)


def convergence_is_conscious(model: MindModel) -> Verdict:
    """Every converged medium is conscious. NOT an L3 theorem, and the key limb.

    A convergence of will states is a structural fact about a chain. If
    convergence sufficed for consciousness, this layer would have derived
    consciousness from L2's ordering, which it does not and should not. This is
    the check that no such derivation is hiding here.
    """
    for medium in model.mediums:
        if medium in model.converges and medium not in model.conscious:
            return Verdict(
                "nd-convergence-is-conscious", Status.FAILS_IN_MODEL, (medium,),
                "this medium's will states converge and it is not conscious",
            )
    return Verdict("nd-convergence-is-conscious", Status.HOLDS_IN_MODEL)


def self_modeling_is_other_modeling(model: MindModel) -> Verdict:
    """A mind that models itself models something else. NOT an L3 theorem.

    THE CHEAPNESS RESULT AT L3, and the formal content of "Most human minds model
    only themselves, some exhibit extremely high sensational theories of mind".

    It is the fourth member of a family the layers share: creation is cheap at L0,
    where a rival creates a realm it does not inhabit; deciding is cheap at L1,
    where an opaque decider decides and cannot be occupied from the inside;
    self-ascription is cheap at L2, where a profile represents as creator with an
    externally sourced invariant will; and self-modelling is cheap here. Each
    layer's discriminator survives because the obvious candidate is available to
    things that do not qualify. That the family has a fourth member is evidence
    the shape is real. It is not evidence that any of the four is true.
    """
    for medium in model.mediums:
        if (medium, medium) not in model.models:
            continue
        if not any(left == medium and right != medium for left, right in model.models):
            return Verdict(
                "nd-self-modeling-is-other-modeling", Status.FAILS_IN_MODEL, (medium,),
                "this mind models itself and models nothing else",
            )
    return Verdict("nd-self-modeling-is-other-modeling", Status.HOLDS_IN_MODEL)


def bridge_is_pointwise(model: MindModel) -> Verdict:
    """Every bridge holds at some index of the chain. NOT an L3 theorem.

    THE TIME RESULT, and the formal content of "Hard to concretize in real time,
    easier to do across time". A structure satisfying every axiom can carry a
    bridge that lands at no index at all.

    WHAT IT DOES NOT ESTABLISH. Nothing about whether real minds work this way,
    and nothing about difficulty: difficulty is not a predicate here, and "hard"
    and "easier" are not formalized anywhere in this layer. The pair of structures
    -- one whose bridge lands nowhere, one whose bridge lands at an index -- is
    the whole of what is shown, and what it shows is that the axioms do not
    choose.
    """
    for left, right in sorted(model.bridge):
        if not any(a == left and b == right for a, b, _ in model.bridge_at):
            return Verdict(
                "nd-bridge-is-pointwise", Status.FAILS_IN_MODEL, (left, right),
                "this bridge holds at no index of the chain",
            )
    return Verdict("nd-bridge-is-pointwise", Status.HOLDS_IN_MODEL)


def bridge_is_symmetric(model: MindModel) -> Verdict:
    """A bridge holds back the way it came. NOT an L3 theorem, and a finding.

    A bridge is produced by `ax_bridge_via_willfield`, and willfield modelling is
    something ONE medium does to ONE entity. Nothing gives the entity's medium the
    return path, so an unusually high theory of mind comes out as an ASYMMETRIC
    capacity: the modelling mind reaches the other, and the other is not thereby
    given a way back.

    The declaration's phrase "between our minds" reads symmetric, and this
    formalization is deliberately weaker than the phrase. Symmetry could be added
    in one line. It is not, because nothing here supports it.
    """
    for left, right in sorted(model.bridge):
        if (right, left) not in model.bridge:
            return Verdict(
                "nd-bridge-is-symmetric", Status.FAILS_IN_MODEL, (left, right),
                "this bridge runs one way and not the other",
            )
    return Verdict("nd-bridge-is-symmetric", Status.HOLDS_IN_MODEL)


def every_entity_is_minded(model: MindModel) -> Verdict:
    """Every entity's medium is a mind. NOT an L3 theorem.

    THE SUBSTANTIVE HALF OF nd-mind-is-evaluative, and the reason the seam is
    called `medium_of`. Handing every entity a mind is the largest unearned claim
    available at this layer and the cheapest to make: a single rename would have
    made it true by typing. It is refused, and refuted, because L1's class is a
    decision-making class and nothing in L0, L1 or L2 mentions consciousness.
    """
    for obj, medium in model.medium_of:
        if medium not in model.minds:
            return Verdict(
                "nd-every-entity-is-minded", Status.FAILS_IN_MODEL, (obj, medium),
                "this entity is situated in a medium that is not a mind",
            )
    return Verdict("nd-every-entity-is-minded", Status.HOLDS_IN_MODEL)


def every_mind_pair_is_bridged(model: MindModel) -> Verdict:
    """Any two minds are bridged. NOT an L3 theorem, and that keeps L1's problem open.

    L1 leaves open whether there is a first perspective language does not carry. A
    layer above that bridged every pair of minds linguistically would have
    answered that question by assertion, from a layer with no better access to it.
    This is the check that this layer did not do so.
    """
    for left in model.mediums:
        if left not in model.minds:
            continue
        for right in model.mediums:
            if right == left or right not in model.minds:
                continue
            if (left, right) not in model.bridge and (right, left) not in model.bridge:
                return Verdict(
                    "nd-every-mind-pair-is-bridged", Status.FAILS_IN_MODEL, (left, right),
                    "these two minds have no bridge in either direction",
                )
    return Verdict("nd-every-mind-pair-is-bridged", Status.HOLDS_IN_MODEL)


def cointeraction_is_forced(model: MindModel) -> Verdict:
    """Every mind cointeracts with something. NOT an L3 theorem, deliberately.

    Tyler wrote that minds "CAN cointeract" and capitalised the CAN. A capacity is
    not a relation that holds. `canonical_model` exhibits all three kinds -- a
    mind cointeracting with itself, with another mind, and with a willful entity
    -- and `solitary_model` exhibits a mind doing none of the three. The axioms
    admit all three and force none, which is the correct rendering of "can".
    """
    for medium in model.mediums:
        if medium not in model.minds:
            continue
        reaches = any(left == medium for left, _ in model.cointeracts)
        reaches = reaches or any(right == medium for _, right in model.cointeracts)
        reaches = reaches or any(left == medium for left, _ in model.cointeracts_entity)
        if not reaches:
            return Verdict(
                "nd-cointeraction-is-forced", Status.FAILS_IN_MODEL, (medium,),
                "this mind cointeracts with nothing at all",
            )
    return Verdict("nd-cointeraction-is-forced", Status.HOLDS_IN_MODEL)




def consciousness_is_timed(model: MindModel) -> Verdict:
    """Every conscious medium bears a position of the chain. NOT an L3 theorem.

    THE CONVERSE OF THE TIME AXIOM, and the direction the declaration DENIES: it
    is time happening to consciousness. A structure satisfying every axiom can
    carry a conscious medium that bears nothing at all.

    THE AXIOM WOULD BE EMPTY WITHOUT THIS. An asymmetry asserted in one direction
    and unrefuted in the other is a preference about phrasing; the countermodel is
    what makes the priority a fact about the structures.
    """
    borne = {medium for _, medium in model.bearer_of}
    for medium in model.mediums:
        if medium in model.conscious and medium not in borne:
            return Verdict(
                "nd-consciousness-is-timed", Status.FAILS_IN_MODEL, (medium,),
                "this medium is conscious and bears no position of the chain",
            )
    return Verdict("nd-consciousness-is-timed", Status.HOLDS_IN_MODEL)


def every_mind_thinks(model: MindModel) -> Verdict:
    """Every mind constructs a reality. NOT an L3 theorem.

    USER-DECLARED: "a reality one CAN construct with their mind". The same shape
    as `cointeraction_is_forced`, for the same reason -- a capacity is not a
    relation that holds -- and the layer has to exhibit a mind that does not
    think rather than merely decline to require one.
    """
    for medium in model.mediums:
        if medium not in model.minds:
            continue
        if not any(m == medium for m, _ in model.constructs):
            return Verdict(
                "nd-every-mind-thinks", Status.FAILS_IN_MODEL, (medium,),
                "this mind constructs no reality at all",
            )
    return Verdict("nd-every-mind-thinks", Status.HOLDS_IN_MODEL)


def thought_is_linguistic(model: MindModel) -> Verdict:
    """A structure with a thought has a language. NOT an L3 theorem.

    WHY THIS ONE MATTERS MOST. If thinking were linguistic by fiat the language
    grounding would be free, and a free grounding grounds nothing. Language is
    earned by bridging BETWEEN TWO MINDS, not by one mind thinking: a solitary
    thinker has thoughts and no language, and that is a substantive commitment.

    It is also the reason the calculus downstream is a calculus of what a bridge
    is made of rather than a calculus of thought.
    """
    if model.thoughts and not model.language_of:
        return Verdict(
            "nd-thought-is-linguistic", Status.FAILS_IN_MODEL,
            tuple(sorted(model.thoughts)),
            "these thoughts exist in a structure carrying no language at all",
        )
    return Verdict("nd-thought-is-linguistic", Status.HOLDS_IN_MODEL)


def areality_is_thought(model: MindModel) -> Verdict:
    """Every areality is projected by some thought. NOT an L3 theorem.

    `ax_thought_is_areal` runs one way only. The taxonomy is Tyler's
    independently of this layer, and defining areality as whatever thought
    projects would make the placement a tautology.
    """
    for reality in model.realities:
        if model.kind(reality) != "areality":
            continue
        if not any(r == reality for r, _ in model.projects):
            return Verdict(
                "nd-areality-is-thought", Status.FAILS_IN_MODEL, (reality,),
                "this areality is projected by no thought",
            )
    return Verdict("nd-areality-is-thought", Status.HOLDS_IN_MODEL)



def thought_reflection_is_linguistic(model: MindModel) -> Verdict:
    """Reflecting in thought entails reflecting in language. NOT an L3 theorem.

    THE LIMB THAT MAKES "BOTH" MEAN SOMETHING. If this held, the language limb
    would be redundant and the class could have been stated with thought alone.
    """
    for medium in model.mediums:
        if reflects_in_thought(model, medium) and not reflects_in_language(model, medium):
            return Verdict(
                "nd-thought-reflection-is-linguistic", Status.FAILS_IN_MODEL, (medium,),
                "this medium reflects in thought and is bridged to no one, itself included",
            )
    return Verdict("nd-thought-reflection-is-linguistic", Status.HOLDS_IN_MODEL)


def language_reflection_is_thoughtful(model: MindModel) -> Verdict:
    """Reflecting in language entails reflecting in thought. NOT an L3 theorem.

    The other half of the same fact. With both refuted the two registers are
    independent in BOTH directions, which is what a disjunction is for.
    """
    for medium in model.mediums:
        if reflects_in_language(model, medium) and not reflects_in_thought(model, medium):
            return Verdict(
                "nd-language-reflection-is-thoughtful", Status.FAILS_IN_MODEL, (medium,),
                "this medium is bridged to itself and constructs no thought-bearing reality",
            )
    return Verdict("nd-language-reflection-is-thoughtful", Status.HOLDS_IN_MODEL)


def self_modeling_is_reflection(model: MindModel) -> Verdict:
    """Modelling oneself is reflecting. NOT an L3 theorem.

    SELF-MODELLING WAS ALREADY CHEAP and this says the cheapness survives the new
    class: reflection is strictly stronger in both registers, so naming it did
    not rename something the layer already had.
    """
    for medium in model.mediums:
        if (medium, medium) in model.models and not reflects(model, medium):
            return Verdict(
                "nd-self-modeling-is-reflection", Status.FAILS_IN_MODEL, (medium,),
                "this medium models itself and reflects in neither register",
            )
    return Verdict("nd-self-modeling-is-reflection", Status.HOLDS_IN_MODEL)


def every_mind_reflects(model: MindModel) -> Verdict:
    """Every mind reflects. NOT an L3 theorem.

    The same shape as `every_mind_thinks`, for the same reason: reflection is a
    capacity some minds exercise, and this layer keeps declining to make its
    interesting predicates universal on the mind class.
    """
    for medium in model.mediums:
        if medium in model.minds and not reflects(model, medium):
            return Verdict(
                "nd-every-mind-reflects", Status.FAILS_IN_MODEL, (medium,),
                "this mind reflects in neither register",
            )
    return Verdict("nd-every-mind-reflects", Status.HOLDS_IN_MODEL)


# ---------------------------------------------------------------------------
# Canonical structures.
# ---------------------------------------------------------------------------


def canonical_model() -> MindModel:
    """The four mediums L3 is about, over L1's canonical entity structure.

        self-modeling-mind     conscious, converges   -> MIND, models only itself
        high-tom-mind          conscious, converges   -> MIND, models another,
                                                         willfield-models an entity
        unconverged-medium     conscious only         -> not a mind
        converged-nonconscious converges only         -> not a mind

    The last two are the countermodels that separate the conjuncts of
    `ax_mind_class`. The first is the cheapness result. The second is the one
    Tyler's fifth commitment is about, and it reaches its bridge by willfield
    modelling rather than by stipulation.

    ALL THREE COINTERACTIONS ARE PRESENT: `self-modeling-mind` with itself,
    `high-tom-mind` with `self-modeling-mind`, and `high-tom-mind` with the entity
    `deciding-program`. `solitary_model` shows a mind with none of the three, so
    the pair renders "CAN" as a capacity rather than as a relation that holds.

    THE ENTITY `nonlinguistic-subject` IS SITUATED IN A MEDIUM THAT IS NOT A MIND.
    That is what refutes `every_entity_is_minded`, and it is deliberate: L1's
    class is a decision-making class, and mindhood is not a prize for membership.

    NAMING IS NOT INTERPRETATION. No medium here is called a person, a human or a
    machine, and none should be. `high-tom-mind` is named for the structural
    property it has, not for anyone who has it, and L3 licenses no reading of its
    carrier -- exactly as L1 licenses none of its objects and L0 none of its
    realms.
    """
    return MindModel(
        name="canonical",
        mediums=(
            "self-modeling-mind",
            "high-tom-mind",
            "unconverged-medium",
            "converged-nonconscious",
        ),
        base=entity.canonical_model(),
        conscious=frozenset(
            {"self-modeling-mind", "high-tom-mind", "unconverged-medium"}
        ),
        converges=frozenset(
            {"self-modeling-mind", "high-tom-mind", "converged-nonconscious"}
        ),
        minds=frozenset({"self-modeling-mind", "high-tom-mind"}),
        models=frozenset(
            {
                ("self-modeling-mind", "self-modeling-mind"),
                ("high-tom-mind", "high-tom-mind"),
                ("high-tom-mind", "self-modeling-mind"),
            }
        ),
        cointeracts=frozenset(
            {
                ("self-modeling-mind", "self-modeling-mind"),
                ("high-tom-mind", "self-modeling-mind"),
            }
        ),
        cointeracts_entity=frozenset({("high-tom-mind", "deciding-program")}),
        willfield_modeled=frozenset({("high-tom-mind", "deciding-program")}),
        bridge=frozenset({("high-tom-mind", "self-modeling-mind")}),
        bridge_at=frozenset(),
        medium_of=(
            ("deciding-program", "self-modeling-mind"),
            ("nonlinguistic-subject", "converged-nonconscious"),
        ),
        bearer_of=(
            ("past", "self-modeling-mind"),
            ("present", "high-tom-mind"),
            ("future", "self-modeling-mind"),
        ),
        realities=(
            "thought-reality",
            "unprojected-areality",
            "dream-reality",
            "possible-reality",
            "ground-reality",
        ),
        thoughts=("a-thought",),
        kind_of=(
            ("thought-reality", "areality"),
            ("unprojected-areality", "areality"),
            ("dream-reality", "surreality"),
            ("possible-reality", "preality"),
            ("ground-reality", "base-reality"),
        ),
        constructs=frozenset({("high-tom-mind", "thought-reality")}),
        projects=frozenset({("thought-reality", "a-thought")}),
        language_of=(("high-tom-mind", "self-modeling-mind", "bridge-language"),),
    )


def concretized_model() -> MindModel:
    """The canonical structure with its one bridge landing at an index.

    The other half of the time result. It differs from `canonical_model` in
    exactly one pair, and it satisfies every axiom too, so the axioms do not
    choose between a bridge that never concretizes at an instant and one that
    does. That undecidedness IS the formal content of "hard to concretize in real
    time, easier to do across time" -- and it is all of it, because difficulty is
    not a predicate anywhere in this layer.
    """
    base = canonical_model()
    return MindModel(
        name="concretized",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=frozenset({("high-tom-mind", "self-modeling-mind", "present")}),
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def solitary_model() -> MindModel:
    """Two minds, cointeracting with nothing and bridged to nothing.

    The structure that renders "CAN". It satisfies every axiom, so nothing in the
    theory requires a mind to reach anything at all, and a reading on which minds
    necessarily cointeract is refuted rather than merely unsupported.

    IT CARRIES TWO MINDS AND NOT ONE, because it does a second job: with two minds
    and no bridge between them it also refutes `every_mind_pair_is_bridged`, which
    a one-mind structure could not do vacuously-honestly. The canonical structure
    cannot do that job, since its two minds ARE bridged, in one direction.

    It stands over L1's `linguistic_model`, whose only entity is
    `deciding-program`, so the seam has exactly one value to give.
    """
    return MindModel(
        name="solitary",
        mediums=("solitary-mind", "unreached-mind"),
        base=entity.linguistic_model(),
        conscious=frozenset({"solitary-mind", "unreached-mind"}),
        converges=frozenset({"solitary-mind", "unreached-mind"}),
        minds=frozenset({"solitary-mind", "unreached-mind"}),
        models=frozenset(
            {("solitary-mind", "solitary-mind"), ("unreached-mind", "unreached-mind")}
        ),
        cointeracts=frozenset(),
        cointeracts_entity=frozenset(),
        willfield_modeled=frozenset(),
        bridge=frozenset(),
        bridge_at=frozenset(),
        medium_of=(("deciding-program", "solitary-mind"),),
        bearer_of=(
            ("past", "solitary-mind"),
            ("present", "solitary-mind"),
            ("future", "solitary-mind"),
        ),
        realities=("private-reality",),
        thoughts=("private-thought",),
        kind_of=(("private-reality", "areality"),),
        constructs=frozenset({("solitary-mind", "private-reality")}),
        projects=frozenset({("private-reality", "private-thought")}),
        language_of=(),
    )



def self_bridged_model() -> MindModel:
    """The solitary structure with `unreached-mind` bridged to ITSELF.

    THE FIRST STRUCTURE IN THIS MODULE CARRYING A SELF-BRIDGE, and it exists
    because no previous one did: the canonical structure's single bridge runs
    between two distinct mediums, so the language limb of reflection was
    uninhabited in every structure here until now.

    `unreached-mind` constructs nothing, which is what makes it the witness for
    `language_reflection_is_thoughtful`. `solitary-mind` still constructs
    `private-reality`, so `ax_thought_class` survives.

    IT IS NOT `solitary_model` WITH A FIELD CHANGED IN PLACE. That structure is
    the witness for `every_mind_pair_is_bridged` and for `thought_is_linguistic`,
    and the second turns on its having NO language at all -- which a self-bridge
    would destroy, since `language_of` must be total on `bridge`.
    """
    base = solitary_model()
    return MindModel(
        name="self-bridged",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=frozenset({("unreached-mind", "unreached-mind")}),
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=(("unreached-mind", "unreached-mind", "inner-language"),),
    )


def reflective_model() -> MindModel:
    """The canonical structure with `high-tom-mind` also bridged to itself.

    THE JOINTLY-REFLECTING STRUCTURE. A disjunction is satisfied by either
    disjunct and that does not make the two CO-satisfiable; this is the structure
    that shows they are. Without it "both" would be a claim about availability
    with no witness that anything ever takes both routes.

    NAMING IS NOT INTERPRETATION here either. `high-tom-mind` reflecting in both
    registers is a structural fact about one carrier in one finite structure, and
    it licenses no reading of anyone who has the property.
    """
    base = canonical_model()
    return MindModel(
        name="reflective",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge | {("high-tom-mind", "high-tom-mind")},
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of + (
            ("high-tom-mind", "high-tom-mind", "inner-language"),
        ),
    )


def without_mind_class() -> MindModel:
    """`unconverged-medium` declared a mind without its will states converging."""
    base = canonical_model()
    return MindModel(
        name="without-mind-class",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds | {"unconverged-medium"},
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_cointeraction_is_minded() -> MindModel:
    """`unconverged-medium`, which is not a mind, made to cointeract."""
    base = canonical_model()
    return MindModel(
        name="without-cointeraction-is-minded",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts | {("unconverged-medium", "self-modeling-mind")},
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_entity_cointeraction_is_willful() -> MindModel:
    """A mind made to cointeract with `opaque-decider`, which is not an entity.

    The structure that prices the third kind. `opaque-decider` decides and cannot
    be occupied from the inside, so L1 keeps it out of the class. Deleting this
    axiom lets a mind cointeract with it, and the damage is exactly where the
    axiom was doing work: `d_cointeracted_entity_is_an_entity` fails, and so does
    `d_cointeracted_entity_is_will_representable`, while
    `d_cointeracted_entity_decides` SURVIVES -- because `opaque-decider` does in
    fact decide. The axiom is what buys membership, not decision-making, and this
    structure is where the difference between the two shows.
    """
    base = canonical_model()
    return MindModel(
        name="without-entity-cointeraction-is-willful",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity | {("high-tom-mind", "opaque-decider")},
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_bridge_is_minded() -> MindModel:
    """A bridge reaching `unconverged-medium`, which is not a mind."""
    base = canonical_model()
    return MindModel(
        name="without-bridge-is-minded",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge | {("high-tom-mind", "unconverged-medium")},
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=(
            *base.language_of,
            ("high-tom-mind", "unconverged-medium", "unminded-language"),
        ),
    )


def without_bridge_via_willfield() -> MindModel:
    """Willfield modelling that reaches no bridge.

    `deciding-program`, whose willfield `high-tom-mind` models, is re-situated in
    `converged-nonconscious`, and no bridge runs there. Deleting the axiom does
    not leave the rest standing: both results that name the seam fail here, and
    the second fails because the entity's medium is not a mind -- which is the
    point of `d_willfield_modeled_entity_has_a_minded_medium`.

    THE WITNESS IS A LINGUISTIC ENTITY, AND HAS TO BE. Since
    `ax_language_reaches_the_entity` was added, willfield-modelling a
    non-linguistic entity breaks TWO axioms at once, and a structure that breaks
    two prices neither. `deciding-program` is linguistic in L1's canonical
    structure, so the only thing this structure is missing is the bridge.
    """
    base = canonical_model()
    return MindModel(
        name="without-bridge-via-willfield",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=(
            ("deciding-program", "converged-nonconscious"),
            ("nonlinguistic-subject", "converged-nonconscious"),
        ),
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_bridge_at_refines() -> MindModel:
    """A bridge at an index between two minds that are not bridged at all."""
    base = canonical_model()
    return MindModel(
        name="without-bridge-at-refines",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=frozenset({("self-modeling-mind", "high-tom-mind", "present")}),
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_consciousness_precedes_time() -> MindModel:
    """`present` borne by `converged-nonconscious`, which is not conscious.

    The structure that prices the time clause. Deleting the axiom lets a position
    of the chain exist with no consciousness bearing it -- which is time standing
    on its own, exactly what the declaration denies.
    """
    base = canonical_model()
    return MindModel(
        name="without-consciousness-precedes-time",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=(
            ("past", "self-modeling-mind"),
            ("present", "converged-nonconscious"),
            ("future", "self-modeling-mind"),
        ),
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


def without_construction_is_minded() -> MindModel:
    """`unconverged-medium`, which is not a mind, made to construct a reality.

    Deleting the axiom lets something that is not a mind think, and the damage is
    exactly where the axiom was doing work: `d_thinker_is_a_mind` fails, while
    `ax_thought_class` SURVIVES, because the reality still has a constructor. The
    axiom buys mindedness, not construction, and this is where the difference
    shows.
    """
    base = canonical_model()
    return MindModel(
        name="without-construction-is-minded",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs | {("unconverged-medium", "thought-reality")},
        projects=base.projects,
        language_of=base.language_of,
    )


def without_thought_class() -> MindModel:
    """A thought projecting `unprojected-areality`, which no medium constructs.

    The reality is still areal, so `ax_thought_is_areal` survives and only the
    class constraint fails. A thought here objectifies a projection of something
    no mind ever built, which is the reading the axiom exists to exclude.
    """
    base = canonical_model()
    return MindModel(
        name="without-thought-class",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects | {("unprojected-areality", "a-thought")},
        language_of=base.language_of,
    )


def without_thought_is_areal() -> MindModel:
    """A thought projecting `dream-reality`, whose kind is surreality.

    The reality is constructed by a mind, so both other thought axioms survive and
    only the placement fails. This is the structure that shows commitment 9 is a
    commitment: without it, a thought could objectify a projection of a dream, a
    possibility or the base reality, and the taxonomy would say nothing about
    where thought sits in it.
    """
    base = canonical_model()
    return MindModel(
        name="without-thought-is-areal",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled,
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=base.medium_of,
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs | {("high-tom-mind", "dream-reality")},
        projects=base.projects | {("dream-reality", "a-thought")},
        language_of=base.language_of,
    )


def without_language_reaches_the_entity() -> MindModel:
    """`nonlinguistic-subject` willfield-modelled, and not linguistic.

    THE STRUCTURE THAT PRICES THE LANGUAGE GROUNDING. To isolate the failure the
    subject is re-situated in `self-modeling-mind`, so that the bridge the
    modelling determines runs between two minds and the bridge axioms survive.
    What is left is the one thing the axiom says: a willfield modelled this well
    determines a LINGUISTIC bridge, and here it lands on an entity L1 does not
    call linguistic.

    Deleting the axiom is what would let L3 mean something by "language" that L1
    does not, which is the drift the axiom exists to prevent.
    """
    base = canonical_model()
    return MindModel(
        name="without-language-reaches-the-entity",
        mediums=base.mediums,
        base=base.base,
        conscious=base.conscious,
        converges=base.converges,
        minds=base.minds,
        models=base.models,
        cointeracts=base.cointeracts,
        cointeracts_entity=base.cointeracts_entity,
        willfield_modeled=base.willfield_modeled | {("high-tom-mind", "nonlinguistic-subject")},
        bridge=base.bridge,
        bridge_at=base.bridge_at,
        medium_of=(
            ("deciding-program", "self-modeling-mind"),
            ("nonlinguistic-subject", "self-modeling-mind"),
        ),
        bearer_of=base.bearer_of,
        realities=base.realities,
        thoughts=base.thoughts,
        kind_of=base.kind_of,
        constructs=base.constructs,
        projects=base.projects,
        language_of=base.language_of,
    )


MODELS = (
    canonical_model,
    concretized_model,
    solitary_model,
    self_bridged_model,
    reflective_model,
)
INDEPENDENCE_MODELS = (
    without_mind_class,
    without_cointeraction_is_minded,
    without_entity_cointeraction_is_willful,
    without_bridge_is_minded,
    without_bridge_via_willfield,
    without_bridge_at_refines,
    without_consciousness_precedes_time,
    without_construction_is_minded,
    without_thought_class,
    without_thought_is_areal,
    without_language_reaches_the_entity,
)


def mind_refuted_by(claim: str, verdict: Verdict, model: MindModel) -> str:
    """Report a conclusive refutation, or raise if the structure cannot refute.

    A structure only refutes a universal claim when it satisfies every axiom of
    the theory, and the theory here includes L1's. A failure inside a non-model
    shows nothing, so this raises rather than returning a softer result.
    """
    _name(claim, "claim")
    if not is_model(model):
        raise NotAMindModel(
            f"{model.name!r} fails {', '.join(failed_axioms(model))} and so refutes nothing"
        )
    if verdict.status is not Status.FAILS_IN_MODEL:
        raise ValueError("a refutation requires a failure to point at")
    return (
        f"REFUTED: {claim} is not a consequence of the L3 axioms. "
        f"Countermodel {model.name!r} satisfies all {len(AXIOMS)} axioms, and every "
        f"L1 axiom below them, and fails at "
        f"{', '.join(verdict.witness)} ({verdict.note})."
    )
