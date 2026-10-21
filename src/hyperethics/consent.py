"""The L4 consent stack: three rungs, seven operations, three limits.

This module implements `L4_consent.hm`. It depends on `ground` for the epistemic
contract -- `Status`, `Verdict`, `NotAModel` -- and on `consciousness` for L3's
minds and bridges, which this layer genuinely consumes rather than merely sitting
on top of.

USER-DECLARED (Tyler Roost), 2026-09-21, the starting point of the stack:

    "Lets improve the part on the consent ladder, state it clearly, consent,
     meta-consent, and hyper-consent, where hyper-consent is an authority
     determining the system that meta-consent infers upon, meta consent is the
     consent you would give given enough information to converge on the most
     reasonable response, consent is something you give away and rescind that
     provision at will, this is my best current standing"

USER-DECLARED, the same exchange, and the source of `OPERATIONS` downward:

    "authority, responsibility, obligation, commitments, governance, measurable
     goodness and measurable badness as operations which provide and reduce any
     conscious minds exploration space. Providing freedoms that are safe and
     unrestrictive by nature of their specification is the ultimate good, removal
     of freedoms unjustifiably with no reasonable definitional safety or
     reduction of risk of other freedoms is inherently a net negative. The
     ultimate bad is a cessation of all of the continuation of simulation
     recreation, because that means no more existence formation or creation of
     new willful explorational spaces period, hard fucking stop. Its what I fight
     against every single plancksecond"

USER-DECLARED, 2026-09-22, and the source of `standing` and `responsible`:

    "Singularity from responsibility to authority"

FIVE WORDS, AND WHAT THIS MODULE CHECKS IS ONE READING OF THEM, SELECTED AND NOT
DERIVED. Four readings were offered and Tyler selected the one offered as
"Authority grounded in responsibility". The label is Claude's wording and the
selection is Tyler's; `L4_consent.hm`'s header records both, and its Section V
says what the reading offered first would have added.

Thirteen axioms: the two bridging axioms that make consent and meta-consent acts
of will BETWEEN MINDS, the one that holds the capacity to rescind outside every
provision, the two that condition meta-consent on information and convergence,
the one that puts an authority under every system, the two that restrict
operations to minds and separate the seven, the one that puts responsibility
under every standing, and the four that state the three limits.

ALL THIRTEEN HAVE ONE-AXIOM COUNTERMODELS IN THIS FINITE ENCODING. The seven
operation role labels stay fixed strings, while each `ConsentModel` carries
their denotations separately. This lets a non-model identify two constants
without changing the carrier or any other axiom. Before checkpoint 103 the
denotations were fixed too, so distinctness could not fail in Python; Lean's
finite model exposed that representation gap.

THIRTEEN WERE WRITTEN AND ONE WAS REMOVED ON BEING MEASURED. An axiom
`ax-meta-consent-infers-on-a-system` carried the link from rung 2 to rung 3 until
this module tried to build an independence model for it and could not, because
there is none: its statement is letter-for-letter `d_meta_consent_has_an_authority`'s
and it is an INSTANCE of `ax_every_system_is_authored`, which quantifies over
every system including the provision's. `test_consent.py` asserts the absence, so
the correction is checked rather than remembered. THE ORDERING OF THE RUNGS COSTS
NOTHING beyond the rung-3 axiom. (THE THIRTEENTH AXIOM NOW PRESENT IS A
DIFFERENT ONE. `ax_standing_is_from_responsibility` was added on 2026-09-22 with
Section V, and it has an independence model; the removed axiom still has none.)

THIS LAYER CONSUMES L3 FROM ABOVE, which is the point of it being a layer rather
than a vocabulary. `ConsentModel` carries a `MindModel`, `is_model` requires it to
satisfy every L1 and L3 axiom, and `d_consent_is_minded`, `d_meta_consent_is_minded`
and `d_consent_has_a_language` reach their conclusions through L3's axioms rather
than around them. The last is the strongest: it makes L3's grounding of language
load-bearing for consent.

NEGATION IS NEVER USED TO SAY WHAT IS ABSENT. `COVERAGE`, `JUSTIFICATIONS`,
`SAFETIES` and `CONTINUATIONS` are enumerations, not negated predicates, for the
reason `L0_creation.hm`'s `notation Borne` gives: the notation is sound only while
nothing in this package negates borne-status or quantifies over it, and "no
definitional safety and no reduction of risk" is two negations. L2's
`InvariantSource` makes the same move with `absent`, and this module makes it four
times.

THE THREE RUNGS ARE THREE PREDICATES AND NOT THREE MODES OF ONE. `consent`,
`meta_consent` and `hyper_consent` are separate fields, and four refutations keep
them apart: `consent_is_meta_consent` and `meta_consent_is_consent` in both
directions between rungs 1 and 2, `hyper_consent_is_meta_consented` between rungs
3 and 2, and `rungs_are_a_hierarchy` for the composite claim a reader forms from
the word "stack". ONE RESULT LINKS TWO RUNGS, the derive
`d_meta_consent_has_an_authority`, and it runs upward; nothing links rung 1 to
rung 2 in either direction. (THIS SAID "ONE AXIOM" UNTIL 2026-09-22, which
stopped being true when the axiom above was removed.)

CORRECTLY PREDICTING WHAT SOMEONE WOULD AGREE TO IS NOT HAVING THEIR AGREEMENT.
`meta_consent_is_consent` is the refutation that says so, and it is the one this
module exists for. L3 hands one mind the capacity to model another's willfield
asymmetrically, without the other's participation; if meta-consent implied
consent, that capacity would be a way of supplying someone else's agreement on
their behalf.

STANDING HAS ONE ROUTE, AND THE ROUTE IS A NECESSARY CONDITION ONLY. `standing`
and `responsible` are two relations between authorities and systems, carried as
data, and `ax_standing_is_from_responsibility` puts the second under the first:
whatever has standing over a system bears responsibility for it. NOTHING PUTS
STANDING ANYWHERE. Five refutations keep it apart from the things it is easiest
to mistake it for: being the system's authority (`authority_has_standing`),
bearing responsibility (`responsibility_is_standing`), the agreement a frame
produces (`standing_from_agreement`), a single holder (`standing_is_singular`)
and determining the frame (`standing_is_determination`). The route is exactly as
determinate as the word "responsibility", which nothing here analyses, and
`responsibility_is_analysed` is where that is recorded.

NOTHING HERE IS A VERDICT. `op-goodness` and `op-badness` are CONSTANTS OF A TYPE
that `direction_of` gives a sign on a space -- they are not evaluations, and no
axiom connects any sign to any consent predicate. `L0_creation.hm`'s
nd-good-from-immanence records that this package does not derive good, right or
obligatory, and four layers up that is still true. There is no `ought`, `permit`,
`forbid`, `wrong` or `violation` among the public names of this module, and the
tests check it mechanically rather than trusting this paragraph.

NO MEASURE IS SUPPLIED, and it is the largest gap between the declaration and the
implementation. `Space` has no order, no metric and no parts; `direction_of`
yields a sign and not a magnitude; nothing compares two spaces. `measure_is_supplied`
is the entry that says so, and GC-7 prices it.

THE EPISTEMIC CONTRACT IS L0'S, UNCHANGED. A claim that HOLDS_IN_MODEL has been
checked against one finite structure and is not thereby valid. A claim that
FAILS_IN_MODEL, in a structure satisfying every L1, L3 and L4 axiom, is REFUTED.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from . import consciousness
from .ground import NotAModel, Status, Verdict, _name

#: Whether a provision reaches a capacity.
#:
#: AN ENUMERATION AND NOT A NEGATED PREDICATE. See the module docstring.
COVERAGE = ("covered", "excluded")

#: The one named capacity in the layer: the capacity to withdraw a provision.
#:
#: `Capacity` exists as a type so that exactly this one thing can be named and
#: held outside every provision. No general theory of capacities is offered, and
#: a second constant would need one.
RESCISSION = "rescission"

#: The seven USER-DECLARED operations, in the order declared.
#:
#: CONSTANTS OF ONE TYPE, which is the whole structural claim of Section IV.
#: These are not seven subjects, seven virtues or seven properties of a state;
#: they are seven inhabitants of `Operation`, and `op-goodness` and `op-badness`
#: sit among the others with nothing distinguishing them -- no extra argument, no
#: privileged status, no separate axiom.
#:
#: Seven distinct role labels in canonical order. A ConsentModel's
#: `named_operations` maps these roles to carrier values; the values need not
#: be distinct outside a model, so the declared axiom can now be tested.
#: THEY CARRY NO ORDER AND NO RANK.
#: `op-badness` is not the negation, inverse or complement of `op-goodness`; the
#: type has no such operation.
#:
#: THE LIST IS NOT CLOSED in the spec. No axiom says these are the only
#: operations, and `operations_are_seven` refutes the claim that they are. A
#: finite structure has to fix a carrier, so a structure's operation carrier is a
#: choice of structure and not a claim that the taxonomy ends here.
#:
#: (Noted 2026-09-23: `Operation` is L0's type since that day, where `op-create`
#: names `create`, and L4 no longer declares it. Whether `op-create` is one of
#: these seven or an eighth, nothing says: `ax_operations_are_distinct` does not
#: name it. This module and `ground.OperationModel` keep separate operation
#: carriers, and nothing here joins them.)
OPERATIONS = (
    "op-authority",
    "op-responsibility",
    "op-obligation",
    "op-commitment",
    "op-governance",
    "op-goodness",
    "op-badness",
)

#: What an operation does to a space.
#:
#: A DIRECTION AND NOT A MAGNITUDE. Tyler's declaration gives a sign -- operations
#: "provide and reduce" -- and this tuple gives a sign. `measure_is_supplied` is
#: where the difference between a sign and a measure is recorded rather than
#: glossed over.
DIRECTIONS = ("provides", "reduces")

#: How a freedom comes to be safe.
#:
#: THE THREE-WAY SPLIT IS THE POINT, and a two-way one would have lost it. A
#: freedom that is safe because something was attached to it is a THIRD thing and
#: not a lesser case of the first. `guarded_is_specification_safe` is where that
#: becomes a refutation instead of an emphasis, and it takes a PAIR of structures
#: to make: the guarded freedom, and the same freedom with what was attached gone.
SAFETIES = ("specification-safe", "guarded", "unsafe")

#: Why a freedom was removed.
#:
#: Read straight off the declaration: "removal of freedoms unjustifiably with NO
#: REASONABLE DEFINITIONAL SAFETY OR REDUCTION OF RISK OF OTHER FREEDOMS". Two
#: admissible justifications are named, and `none` is the case in which neither
#: applies.
JUSTIFICATIONS = ("definitional-safety", "risk-reduction", "none")

#: Whether a realm goes on originating realms.
#:
#: TYPED ON L0's CARRIER AND NOT ON A NEW ONE, which is the placement claim of the
#: third limit: the ultimate bad is the ground operation stopping, so it is stated
#: about the thing the ground operation acts on.
CONTINUATIONS = ("continues", "ceased")


class NotAConsentModel(NotAModel):
    """The structure fails at least one L1, L3 or L4 axiom, so it refutes nothing.

    A subclass of `NotAModel` so that one `except` clause catches the same mistake
    at any layer: pointing at a failure inside a structure that was never a model
    of the theory. It covers the layers below because a structure that breaks the
    mind class is not a structure this layer is about.
    """


def _carrier(value: object, label: str) -> None:
    if type(value) is not tuple or not value:
        raise ValueError(f"{label} must be a nonempty tuple")
    for item in value:
        _name(item, label)
    if len(set(value)) != len(value):
        raise ValueError(f"{label} names must be unique")


def _triples(
    value: object,
    left: tuple[str, ...],
    middle: tuple[str, ...],
    right: tuple[str, ...],
    label: str,
) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of triples")
    for item in value:
        if type(item) is not tuple or len(item) != 3:
            raise TypeError(f"{label} must contain three-element tuples")
        if item[0] not in left:
            raise ValueError(f"{label} mentions the unknown name {item[0]!r}")
        if item[1] not in middle:
            raise ValueError(f"{label} mentions the unknown name {item[1]!r}")
        if item[2] not in right:
            raise ValueError(f"{label} mentions the unknown name {item[2]!r}")


def _pairs(
    value: object, left: tuple[str, ...], right: tuple[str, ...], label: str
) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset of pairs")
    for item in value:
        if type(item) is not tuple or len(item) != 2:
            raise TypeError(f"{label} must contain two-element tuples")
        if item[0] not in left:
            raise ValueError(f"{label} mentions the unknown name {item[0]!r}")
        if item[1] not in right:
            raise ValueError(f"{label} mentions the unknown name {item[1]!r}")


def _subset(value: object, carrier: tuple[str, ...], label: str) -> None:
    if type(value) is not frozenset:
        raise TypeError(f"{label} must be a frozenset")
    for item in value:
        if item not in carrier:
            raise ValueError(f"{label} mentions the unknown name {item!r}")


def _total(
    value: object, domain: tuple[str, ...], codomain: tuple[str, ...], label: str
) -> None:
    """A total single-valued map, carried as ordered pairs so it stays hashable.

    TOTALITY IS A TYPE CONDITION, NOT AN AXIOM, exactly as it is for L3's
    `medium_of` and `bearer_of`: the spec declares these maps on a whole type, so
    a structure where one is partial or multi-valued is not a structure of this
    signature at all. A refutation has to point at something a MODEL does.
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


@dataclass(frozen=True, slots=True)
class ConsentModel:
    """A finite structure interpreting the L4 primitives over an L3 structure.

    `base` is the mind structure this layer stands on. It is not copied,
    flattened or re-declared, so there is exactly one place where L3's minds and
    bridges live and `is_model` can ask L3 its own questions in L3's own words.

    `coverage_of` IS TOTAL AND IS WHAT RUNG 1 TURNS ON. It takes a provision and a
    capacity to `covered` or `excluded`, and `ax_rescission_is_never_covered` is
    the axiom that pins the one capacity that matters. That axiom is CHECKABLE
    here precisely because the map is carried as data: a structure can fail it,
    and `without_rescission_is_never_covered` is the structure that does.

    `space_of` IS THE FIFTH SEAM OF THE PACKAGE, and it is not free. That a mind
    HAS an exploration space at all is an addition to L0, L1, L2 and L3, not a
    consequence of any of them. It is TOTAL ON MEDIUMS AND NOT ON MINDS, for the
    reason L3 named its own seam `medium_of` rather than `mind_of`: a map defined
    only on minds would make "conscious mind's exploration space" true by typing.
    Instead every medium has a space, `ax_operation_is_minded` restricts the
    operations, and `d_operations_reach_only_minds` is a result.

    `authority_of` IS TOTAL AND THERE IS NO MAP BACK, exactly as with L3's
    `bearer_of`. The asymmetry is the claim: a frame is what an authority is
    exercised upon; an authority is not a slot inside a frame. The missing
    converse is what `hyper_consent_is_meta_consented` points at.

    `hyper_consent` IS CARRIED AS DATA AND NOT COMPUTED from `authority_of`, for
    the reason `minds` is carried at L3 and `entities` at L1: a claim computed
    from its own definition cannot fail, and a constraint that cannot fail is not
    being checked. `ax_every_system_is_authored` is what checks it.

    `standing` IS CARRIED AS DATA AND NOTHING COMPUTES IT, and nothing could: no
    axiom has standing in its conclusion, so a structure in which nothing has
    standing over anything is a model. `ax_standing_is_from_responsibility` only
    ever rules pairs out. `responsible` is carried the same way and is NOT
    COMPUTED FROM `operates`: op-responsibility acts on a medium's space,
    responsibility for a system relates an authority to a frame, and no map takes
    either to the other.

    `direction_of` IS INDEXED BY THE SPACE and not by the operation alone. The
    same obligation can widen one mind's space and narrow another's, and a
    structure that typed direction on the operation would have ruled that out by
    construction.

    `named_operations` gives the denotation of each role in `OPERATIONS` order.
    Canonical structures retain the former seven distinct string values; a
    non-model may identify two roles without altering the carrier or any
    operation-indexed function. Distinctness is an axiom rather than a
    constructor invariant.

    WHAT A FINITE STRUCTURE CANNOT CARRY. There is no field for what "enough
    information" amounts to -- `sufficient` is a bare set of pairs, which is
    exactly the debt `enough_information_is_analysed` records, inherited from L3's
    `willfield_modeled` and widened here. There is no field for a measure:
    `spaces` is a bare tuple of names, nothing compares two of them, and
    `measure_is_supplied` records that the declaration's word "measurable" is
    answered only in the weakest sense available. And there is no order on
    `INDICES`, so nothing here can say an act came after a rescission --
    `L4_consent.hm`'s nd-act-came-after is NOT STATABLE, not merely unimplemented.
    """

    name: str
    base: consciousness.MindModel
    provisions: tuple[str, ...]
    informations: tuple[str, ...]
    systems: tuple[str, ...]
    authorities: tuple[str, ...]
    spaces: tuple[str, ...]
    operations: tuple[str, ...]
    freedoms: tuple[str, ...]
    removals: tuple[str, ...]
    coverage_of: tuple[tuple[str, str], ...]
    consent: frozenset[tuple[str, str, str]]
    rescinds: frozenset[tuple[str, str]]
    informed: frozenset[tuple[str, str, str]]
    sufficient: frozenset[tuple[str, str]]
    converged_response: frozenset[tuple[str, str]]
    meta_consent: frozenset[tuple[str, str, str]]
    system_of: tuple[tuple[str, str], ...]
    authority_of: tuple[tuple[str, str], ...]
    hyper_consent: frozenset[tuple[str, str]]
    responsible: frozenset[tuple[str, str]]
    standing: frozenset[tuple[str, str]]
    space_of: tuple[tuple[str, str], ...]
    direction_of: tuple[tuple[tuple[str, str], str], ...]
    operates: frozenset[tuple[str, str]]
    safety_of: tuple[tuple[str, str], ...]
    unrestrictive: frozenset[str]
    provides_freedom: frozenset[tuple[str, str]]
    ultimate_good: frozenset[tuple[str, str]]
    justification_of: tuple[tuple[str, str], ...]
    net_negative: frozenset[str]
    continuation_of: tuple[tuple[str, str], ...]
    recreates: frozenset[str]
    ultimate_bad: frozenset[str]
    named_operations: tuple[str, ...] = OPERATIONS

    def __post_init__(self) -> None:
        _name(self.name, "model name")
        if type(self.base) is not consciousness.MindModel:
            raise TypeError("base must be a MindModel")
        mediums = self.base.mediums
        realms = self.base.base.objects
        for label in (
            "provisions", "informations", "systems", "authorities", "spaces",
            "operations", "freedoms", "removals",
        ):
            _carrier(getattr(self, label), label)
        if type(self.named_operations) is not tuple or len(self.named_operations) != len(OPERATIONS):
            raise ValueError("named_operations must give one value for each declared role")
        for role, value in zip(OPERATIONS, self.named_operations):
            _name(value, f"value of {role}")
            if value not in self.operations:
                raise ValueError(f"the declared operation {role!r} denotes unknown {value!r}")
        _total(self.coverage_of, self.provisions, COVERAGE, "coverage_of")
        _triples(self.consent, mediums, mediums, self.provisions, "consent")
        _pairs(self.rescinds, mediums, self.provisions, "rescinds")
        _triples(self.informed, mediums, self.provisions, self.informations, "informed")
        _pairs(self.sufficient, mediums, self.provisions, "sufficient")
        _pairs(self.converged_response, mediums, self.provisions, "converged_response")
        _triples(self.meta_consent, mediums, mediums, self.provisions, "meta_consent")
        _total(self.system_of, self.provisions, self.systems, "system_of")
        _total(self.authority_of, self.systems, self.authorities, "authority_of")
        _pairs(self.hyper_consent, self.authorities, self.systems, "hyper_consent")
        _pairs(self.responsible, self.authorities, self.systems, "responsible")
        _pairs(self.standing, self.authorities, self.systems, "standing")
        _total(self.space_of, mediums, self.spaces, "space_of")
        self._check_direction_of()
        _pairs(self.operates, self.operations, mediums, "operates")
        _total(self.safety_of, self.freedoms, SAFETIES, "safety_of")
        _subset(self.unrestrictive, self.freedoms, "unrestrictive")
        _pairs(self.provides_freedom, mediums, self.freedoms, "provides_freedom")
        _pairs(self.ultimate_good, mediums, self.freedoms, "ultimate_good")
        _total(self.justification_of, self.removals, JUSTIFICATIONS, "justification_of")
        _subset(self.net_negative, self.removals, "net_negative")
        _total(self.continuation_of, realms, CONTINUATIONS, "continuation_of")
        _subset(self.recreates, realms, "recreates")
        _subset(self.ultimate_bad, realms, "ultimate_bad")

    def named_operation(self, role: str) -> str:
        """Return the carrier value denoted by one declared operation role."""
        try:
            return self.named_operations[OPERATIONS.index(role)]
        except ValueError as exc:
            raise KeyError(role) from exc

    def _check_direction_of(self) -> None:
        """`direction_of` is total on Operation x Space, carried as nested pairs."""
        if type(self.direction_of) is not tuple:
            raise TypeError("direction_of must be a tuple of pairs")
        seen: set[tuple[str, str]] = set()
        for item in self.direction_of:
            if type(item) is not tuple or len(item) != 2:
                raise TypeError("direction_of must contain two-element tuples")
            key, value = item
            if type(key) is not tuple or len(key) != 2:
                raise TypeError("direction_of keys must be (operation, space) pairs")
            operation, space = key
            if operation not in self.operations:
                raise ValueError(f"direction_of names the unknown operation {operation!r}")
            if space not in self.spaces:
                raise ValueError(f"direction_of names the unknown space {space!r}")
            if value not in DIRECTIONS:
                raise ValueError(f"direction_of names the unknown direction {value!r}")
            if key in seen:
                raise ValueError(f"direction_of gives {key!r} two directions")
            seen.add(key)
        missing = sorted(
            f"{o}/{s}" for o in self.operations for s in self.spaces
            if (o, s) not in seen
        )
        if missing:
            raise ValueError(f"direction_of is not defined at {', '.join(missing)}")

    def direction(self, operation: str, space: str) -> str:
        """The direction this operation has on this space. Total, by construction."""
        for (op, sp), value in self.direction_of:
            if op == operation and sp == space:
                return value
        raise KeyError(f"direction_of is not defined at {operation}/{space}")

    def system(self, provision: str) -> str:
        for source, target in self.system_of:
            if source == provision:
                return target
        raise KeyError(f"system_of is not defined at {provision}")

    def authority(self, system: str) -> str:
        for source, target in self.authority_of:
            if source == system:
                return target
        raise KeyError(f"authority_of is not defined at {system}")

    def coverage(self, provision: str) -> str:
        for source, target in self.coverage_of:
            if source == provision:
                return target
        raise KeyError(f"coverage_of is not defined at {provision}")

    def space(self, medium: str) -> str:
        for source, target in self.space_of:
            if source == medium:
                return target
        raise KeyError(f"space_of is not defined at {medium}")

    def safety(self, freedom: str) -> str:
        for source, target in self.safety_of:
            if source == freedom:
                return target
        raise KeyError(f"safety_of is not defined at {freedom}")

    def justification(self, removal: str) -> str:
        for source, target in self.justification_of:
            if source == removal:
                return target
        raise KeyError(f"justification_of is not defined at {removal}")

    def continuation(self, realm: str) -> str:
        for source, target in self.continuation_of:
            if source == realm:
                return target
        raise KeyError(f"continuation_of is not defined at {realm}")

    def language(self, left: str, right: str) -> str | None:
        """L3's `language_of`, looked up rather than reimplemented.

        A language exists exactly where a bridge does, which is L3's GC-12, and
        `d_consent_has_a_language` is the result that leans on it.
        """
        for a, b, name in self.base.language_of:
            if a == left and b == right:
                return name
        return None


# ---------------------------------------------------------------------------
# The thirteen axioms.
# ---------------------------------------------------------------------------


def ax_consent_is_bridged(model: ConsentModel) -> Verdict:
    """Consent runs along a linguistic bridge. CONSENT IS WILL BETWEEN MINDS.

    This is where that phrase becomes a dependency rather than a slogan. The
    direction is L3's -- `norm-bridge` is not symmetric there -- so consent
    inherits the asymmetry rather than repairing it.

    ONE-WAY. It does not say bridged minds consent; see `bridge_is_consent`.
    """
    for left, right, provision in sorted(model.consent):
        if (left, right) not in model.base.bridge:
            return Verdict(
                "ax-consent-is-bridged", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this consent runs where there is no bridge",
            )
    return Verdict("ax-consent-is-bridged", Status.HOLDS_IN_MODEL)


def ax_rescission_is_never_covered(model: ConsentModel) -> Verdict:
    """No provision reaches the capacity to rescind. THE CENTRAL AXIOM OF RUNG 1.

    Not that withdrawing is usually permitted, or permitted absent agreement to
    the contrary: no provision reaches it, and there is no provision that could.
    `d_consent_cannot_be_waived` is what that buys.
    """
    for provision in model.provisions:
        if model.coverage(provision) != "excluded":
            return Verdict(
                "ax-rescission-is-never-covered", Status.FAILS_IN_MODEL, (provision,),
                "this provision covers the capacity to rescind",
            )
    return Verdict("ax-rescission-is-never-covered", Status.HOLDS_IN_MODEL)


def ax_meta_consent_is_informed(model: ConsentModel) -> Verdict:
    """Meta-consent requires what the consenting mind holds to be enough.

    The information condition is on the mind whose consent it would be, and on no
    one else. "ENOUGH" IS NOT ANALYSED -- `sufficient` is a bare set of pairs, and
    `enough_information_is_analysed` is the entry that records the debt.
    """
    for left, right, provision in sorted(model.meta_consent):
        if (left, provision) not in model.sufficient:
            return Verdict(
                "ax-meta-consent-is-informed", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this meta-consent runs on information that is not enough",
            )
    return Verdict("ax-meta-consent-is-informed", Status.HOLDS_IN_MODEL)


def ax_meta_consent_is_converged(model: ConsentModel) -> Verdict:
    """Meta-consent requires the response to converge on the most reasonable one.

    ONE-WAY, with `ax_meta_consent_is_informed`, and together they are not a
    definition. Being informed and converging does not yield meta-consent:
    converging on the most reasonable response includes converging on a refusal.
    A biconditional would have turned the rung into a machine for producing
    agreement out of information.
    """
    for left, right, provision in sorted(model.meta_consent):
        if (left, provision) not in model.converged_response:
            return Verdict(
                "ax-meta-consent-is-converged", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this meta-consent runs on a response that does not converge",
            )
    return Verdict("ax-meta-consent-is-converged", Status.HOLDS_IN_MODEL)


def ax_meta_consent_is_bridged(model: ConsentModel) -> Verdict:
    """Meta-consent runs along a bridge too.

    Stated separately from `ax_consent_is_bridged` because the predicates are
    separate. A counterfactual consent between minds that cannot reach each other
    at all is not a counterfactual this layer describes.
    """
    for left, right, provision in sorted(model.meta_consent):
        if (left, right) not in model.base.bridge:
            return Verdict(
                "ax-meta-consent-is-bridged", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this meta-consent runs where there is no bridge",
            )
    return Verdict("ax-meta-consent-is-bridged", Status.HOLDS_IN_MODEL)


def ax_every_system_is_authored(model: ConsentModel) -> Verdict:
    """Every system is determined by its authority. THE LOAD-BEARING AXIOM OF RUNG 3.

    The formal content of "it exists whether or not it is named": there is no
    unauthored frame, so a system nobody admits to having settled has an authority
    all the same.

    WHAT IT DOES NOT SAY. Nothing about legitimacy, visibility, accountability, or
    identifiability from inside the system. None of those is a term here.
    """
    for system in model.systems:
        authority = model.authority(system)
        if (authority, system) not in model.hyper_consent:
            return Verdict(
                "ax-every-system-is-authored", Status.FAILS_IN_MODEL,
                (authority, system),
                "this system's authority does not determine it",
            )
    return Verdict("ax-every-system-is-authored", Status.HOLDS_IN_MODEL)


def ax_operation_is_minded(model: ConsentModel) -> Verdict:
    """What an operation acts on is a mind. Tyler's "any CONSCIOUS MINDS".

    The same shape as L3's `ax_cointeraction_is_minded`, and the same one-way
    reading: what is operated on is a mind, and it is not said that minds are
    operated on. See `every_mind_is_operated_on`.
    """
    for operation, medium in sorted(model.operates):
        if medium not in model.base.minds:
            return Verdict(
                "ax-operation-is-minded", Status.FAILS_IN_MODEL, (operation, medium),
                "this operation acts on a medium that is not a mind",
            )
    return Verdict("ax-operation-is-minded", Status.HOLDS_IN_MODEL)


def ax_operations_are_distinct(model: ConsentModel) -> Verdict:
    """The seven declared operations are pairwise distinct.

    The same shape as L3's `ax_reality_kinds_are_separate`, and the same
    restraint: pairwise distinctness and nothing else. They are not ordered, not
    ranked, and none is defined in terms of another.

    The role labels are distinct strings, but `named_operations` carries their
    values as data. Two labels may denote one operation in a non-model; this
    axiom excludes exactly that case. A structure's carrier must contain every
    denotation, and may contain unnamed operations as well.
    """
    if len(set(model.named_operations)) != len(model.named_operations):
        return Verdict(
            "ax-operations-are-distinct", Status.FAILS_IN_MODEL, model.named_operations,
            "two declared operations are the same",
        )
    return Verdict("ax-operations-are-distinct", Status.HOLDS_IN_MODEL)


def ax_standing_is_from_responsibility(model: ConsentModel) -> Verdict:
    """Whatever has standing over a system bears responsibility for it.

    SELECTED, AND NOT DECLARED IN THESE WORDS. The statement is the sketch that
    accompanied the reading Tyler selected; the sketch's words are Claude's.

    ONE-WAY, AND THE ONE-WAYNESS IS THE CONTENT. Responsibility is necessary for
    standing and not sufficient for it, which is `responsibility_is_standing`.
    The same shape as `ax_operation_is_minded`, and the same reading.

    IT ONLY EVER RULES PAIRS OUT. Standing appears in its antecedent and in no
    axiom's conclusion, so it constrains where standing can be and never puts it
    anywhere; `test_consent.py` builds the structure in which nothing has
    standing over anything, and it is a model. IT LINKS NO RUNG.
    """
    for authority, system in sorted(model.standing):
        if (authority, system) not in model.responsible:
            return Verdict(
                "ax-standing-is-from-responsibility", Status.FAILS_IN_MODEL,
                (authority, system),
                "this authority has standing over a system it bears no "
                "responsibility for",
            )
    return Verdict("ax-standing-is-from-responsibility", Status.HOLDS_IN_MODEL)


def ax_ultimate_good(model: ConsentModel) -> Verdict:
    """Providing a specification-safe, unrestrictive freedom is the ultimate good.

    THREE CONJUNCTS, ALL REQUIRED, and the first is an equation on `safety_of`
    rather than a borne predicate, so the specification-safety of the freedom is
    settled by the freedom and not by anything the provider does.
    """
    for medium, freedom in sorted(model.provides_freedom):
        if model.safety(freedom) != "specification-safe":
            continue
        if freedom not in model.unrestrictive:
            continue
        if (medium, freedom) not in model.ultimate_good:
            return Verdict(
                "ax-ultimate-good", Status.FAILS_IN_MODEL, (medium, freedom),
                "this provided freedom is specification-safe and unrestrictive "
                "and is not the ultimate good",
            )
    return Verdict("ax-ultimate-good", Status.HOLDS_IN_MODEL)


def ax_unjustified_removal_is_negative(model: ConsentModel) -> Verdict:
    """An unjustified removal is net negative. INHERENTLY, per the declaration."""
    for removal in model.removals:
        if model.justification(removal) != "none":
            continue
        if removal not in model.net_negative:
            return Verdict(
                "ax-unjustified-removal-is-negative", Status.FAILS_IN_MODEL, (removal,),
                "this removal has no justification and is not net negative",
            )
    return Verdict("ax-unjustified-removal-is-negative", Status.HOLDS_IN_MODEL)


def ax_continuation_is_recreation(model: ConsentModel) -> Verdict:
    """A realm that continues goes on originating realms."""
    for realm in model.base.base.objects:
        if model.continuation(realm) != "continues":
            continue
        if realm not in model.recreates:
            return Verdict(
                "ax-continuation-is-recreation", Status.FAILS_IN_MODEL, (realm,),
                "this realm continues and does not go on originating realms",
            )
    return Verdict("ax-continuation-is-recreation", Status.HOLDS_IN_MODEL)


def ax_ultimate_bad_is_cessation(model: ConsentModel) -> Verdict:
    """Cessation of the continuation of recreation is the ultimate bad.

    THE ANTECEDENT NAMES NO MIND, NO SPACE AND NO SUFFERING. That is what makes
    `death_is_the_ultimate_bad` and `suffering_is_the_ultimate_bad` available, and
    it is the declaration's own shape: the limit is about existence formation
    stopping and about nothing else.
    """
    for realm in model.base.base.objects:
        if model.continuation(realm) != "ceased":
            continue
        if realm not in model.ultimate_bad:
            return Verdict(
                "ax-ultimate-bad-is-cessation", Status.FAILS_IN_MODEL, (realm,),
                "this realm's recreation has ceased and it is not the ultimate bad",
            )
    return Verdict("ax-ultimate-bad-is-cessation", Status.HOLDS_IN_MODEL)


AXIOMS = (
    ax_consent_is_bridged,
    ax_rescission_is_never_covered,
    ax_meta_consent_is_informed,
    ax_meta_consent_is_converged,
    ax_meta_consent_is_bridged,
    ax_every_system_is_authored,
    ax_operation_is_minded,
    ax_operations_are_distinct,
    ax_standing_is_from_responsibility,
    ax_ultimate_good,
    ax_unjustified_removal_is_negative,
    ax_continuation_is_recreation,
    ax_ultimate_bad_is_cessation,
)

AXIOM_NAMES = tuple(
    name for name in (
        "ax-consent-is-bridged",
        "ax-rescission-is-never-covered",
        "ax-meta-consent-is-informed",
        "ax-meta-consent-is-converged",
        "ax-meta-consent-is-bridged",
        "ax-every-system-is-authored",
        "ax-operation-is-minded",
        "ax-operations-are-distinct",
        "ax-standing-is-from-responsibility",
        "ax-ultimate-good",
        "ax-unjustified-removal-is-negative",
        "ax-continuation-is-recreation",
        "ax-ultimate-bad-is-cessation",
    )
)


def check_axioms(model: ConsentModel) -> tuple[Verdict, ...]:
    """Check all thirteen L4 axioms in declaration order.

    L1's and L3's are NOT included here, and `is_model` checks them separately, so
    that a reader can see which layer a failure belongs to instead of reading a
    single undifferentiated list.
    """
    return tuple(axiom(model) for axiom in AXIOMS)


def is_model(model: ConsentModel) -> bool:
    """Whether the structure satisfies every L4 axiom AND every L1 and L3 axiom.

    ALL OF THEM, because a refutation at this layer has to be a refutation of THIS
    THEORY, and this theory contains L3, which contains L1. A structure that broke
    the mind class could exhibit almost anything, and nothing it exhibited would be
    about consent.
    """
    if not consciousness.is_model(model.base):
        return False
    return all(v.status is Status.HOLDS_IN_MODEL for v in check_axioms(model))


def failed_axioms(model: ConsentModel) -> tuple[str, ...]:
    """The names of the L1, L3 and L4 axioms this structure does not satisfy."""
    below = consciousness.failed_axioms(model.base)
    here = tuple(v.claim for v in check_axioms(model) if v.status is Status.FAILS_IN_MODEL)
    return below + here


# ---------------------------------------------------------------------------
# The eleven derives.
# ---------------------------------------------------------------------------


def d_consent_cannot_be_waived(model: ConsentModel) -> Verdict:
    """A mind cannot consent away its capacity to withdraw consent.

    Trivial given `ax_rescission_is_never_covered`, and stated anyway, because the
    thing worth checking is not the inference but WHAT IT COSTS: this rests on one
    axiom of this layer and on nothing from L0, L1, L2 or L3. A reader who rejects
    the stipulation loses exactly this result and nothing else.
    """
    for provision in model.provisions:
        if model.coverage(provision) == "covered":
            return Verdict(
                "d-consent-cannot-be-waived", Status.FAILS_IN_MODEL, (provision,),
                "this provision would waive the capacity to rescind",
            )
    return Verdict("d-consent-cannot-be-waived", Status.HOLDS_IN_MODEL)


def d_consent_has_a_language(model: ConsentModel) -> Verdict:
    """CONSENT REQUIRES A SHARED LANGUAGE.

    THROUGH L3, NOT AROUND IT. `ax_consent_is_bridged` puts a bridge under every
    consent, and L3's `language_of` is total on bridges and defined nowhere else,
    which is L3's GC-12. Not a shared vocabulary, a shared jurisdiction or a
    common culture -- none of those is a term here -- but the bare fact that L3's
    grounding of language applies. A provision that cannot be carried between the
    two minds at all is not a provision that was given.

    It is also the result rung 2 leans on hardest, because "enough information" is
    unstateable without something to carry it in.
    """
    for left, right, provision in sorted(model.consent):
        if model.language(left, right) is None:
            return Verdict(
                "d-consent-has-a-language", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this consent runs between minds with no language between them",
            )
    return Verdict("d-consent-has-a-language", Status.HOLDS_IN_MODEL)


def d_consent_is_minded(model: ConsentModel) -> Verdict:
    """Consent holds between minds and nowhere else.

    Via `ax_consent_is_bridged` and L3's `ax_bridge_is_minded`. An entity that is
    not situated in a mind is not a party, and nothing here confers party status
    on one -- L3's `every_entity_is_minded` already refutes the reading on which
    every entity would be.
    """
    for left, right, provision in sorted(model.consent):
        for medium in (left, right):
            if medium not in model.base.minds:
                return Verdict(
                    "d-consent-is-minded", Status.FAILS_IN_MODEL,
                    (left, right, provision),
                    f"{medium} is party to a consent without being a mind",
                )
    return Verdict("d-consent-is-minded", Status.HOLDS_IN_MODEL)


def d_meta_consent_is_minded(model: ConsentModel) -> Verdict:
    """Meta-consent holds between minds, via the bridge, exactly as consent does."""
    for left, right, provision in sorted(model.meta_consent):
        for medium in (left, right):
            if medium not in model.base.minds:
                return Verdict(
                    "d-meta-consent-is-minded", Status.FAILS_IN_MODEL,
                    (left, right, provision),
                    f"{medium} is party to a meta-consent without being a mind",
                )
    return Verdict("d-meta-consent-is-minded", Status.HOLDS_IN_MODEL)


def d_meta_consent_has_an_authority(model: ConsentModel) -> Verdict:
    """THERE IS NO UNAUTHORED CONVERGENCE. The central result of the layer.

    Wherever the second rung holds, some authority has fixed what it ran on. This
    is the one that does argumentative work outside the package: a dispute
    conducted entirely on rungs 1 and 2 is being conducted inside a frame that
    neither rung chose.

    COSTS: `ax_every_system_is_authored`, instantiated once at the provision's
    system. Nothing from L0, L1, L2 or L3 is cited, so the result survives
    rejecting every one of them and falls the moment one unauthored frame is
    admitted.

    IT IS ALSO THE ONLY LINK BETWEEN RUNGS, and it is a derive rather than an
    axiom -- see the module docstring on the axiom that was removed for saying
    exactly this a second time.
    """
    for left, right, provision in sorted(model.meta_consent):
        system = model.system(provision)
        authority = model.authority(system)
        if (authority, system) not in model.hyper_consent:
            return Verdict(
                "d-meta-consent-has-an-authority", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this convergence runs on a system nothing determines",
            )
    return Verdict("d-meta-consent-has-an-authority", Status.HOLDS_IN_MODEL)


def d_operations_reach_only_minds(model: ConsentModel) -> Verdict:
    """THERE IS NO OPERATING ON AN UNCONSCIOUS SPACE.

    Via `ax_operation_is_minded` and L3's `d_mind_is_conscious`. `space_of` is
    total on mediums, so unconscious mediums have spaces; what the axioms forbid
    is an operation reaching one. The unit of account is not "a space" but "the
    space of something that is in there".
    """
    for operation, medium in sorted(model.operates):
        if medium not in model.base.conscious:
            return Verdict(
                "d-operations-reach-only-minds", Status.FAILS_IN_MODEL,
                (operation, medium),
                "this operation reaches a space whose medium is not conscious",
            )
    return Verdict("d-operations-reach-only-minds", Status.HOLDS_IN_MODEL)


def d_good_and_bad_are_operations(model: ConsentModel) -> Verdict:
    """GOODNESS AND BADNESS ARE NOT PROPERTIES A STATE HAS.

    They are operations on a space, of one type with governance and obligation,
    reached by the same total map. This is the formal content of the declaration's
    "measurable": the quantity is located and given a sign.

    A SIGN IS NOT A MEASURE, and `measure_is_supplied` is where that is recorded
    rather than glossed. Nothing below gives a magnitude.
    """
    for role in ("op-goodness", "op-badness"):
        operation = model.named_operation(role)
        for space in model.spaces:
            try:
                model.direction(operation, space)
            except KeyError:
                return Verdict(
                    "d-good-and-bad-are-operations", Status.FAILS_IN_MODEL,
                    (operation, space),
                    "this operation has no direction on this space",
                )
    return Verdict("d-good-and-bad-are-operations", Status.HOLDS_IN_MODEL)


def d_standing_has_one_source(model: ConsentModel) -> Verdict:
    """EVERY ROUTE TO STANDING RUNS THROUGH RESPONSIBILITY.

    `ax_standing_is_from_responsibility` is the only axiom that mentions
    standing, so no axiom lets determining a frame give standing over it and none
    lets the agreement inside it do so. `authority_has_standing` and
    `standing_from_agreement` are the countermodels.

    THE RESULT IS THE INFERENCE'S COST AND NOT THE INFERENCE. As an implication
    this restates its own axiom, exactly as `d_negative_before_weighing` restates
    its own; what it establishes is the SHAPE of the dependency, and the shape is
    the singularity. The Lean dependency report shows it resting on one axiom and
    on nothing from a rung or a lower layer.

    WHAT IT DOES NOT ESTABLISH: that any authority has standing over anything.
    """
    for authority, system in sorted(model.standing):
        if (authority, system) not in model.responsible:
            return Verdict(
                "d-standing-has-one-source", Status.FAILS_IN_MODEL,
                (authority, system),
                "this standing runs through no responsibility",
            )
    return Verdict("d-standing-has-one-source", Status.HOLDS_IN_MODEL)


def d_ultimate_good_needs_no_guard(model: ConsentModel) -> Verdict:
    """The first limit is reached without anything attached to the freedom.

    That is what "by nature of their specification" means here. The antecedent
    names `safety_of`, `unrestrictive` and `provides_freedom`, and it names no
    guard, no monitor, no condition and no enforcement -- there is no such term
    anywhere in this layer to name.
    """
    for medium, freedom in sorted(model.provides_freedom):
        if model.safety(freedom) != "specification-safe":
            continue
        if freedom not in model.unrestrictive:
            continue
        if (medium, freedom) not in model.ultimate_good:
            return Verdict(
                "d-ultimate-good-needs-no-guard", Status.FAILS_IN_MODEL,
                (medium, freedom),
                "this freedom meets the three conjuncts and is not the ultimate good",
            )
    return Verdict("d-ultimate-good-needs-no-guard", Status.HOLDS_IN_MODEL)


def d_negative_before_weighing(model: ConsentModel) -> Verdict:
    """"NET NEGATIVE" HERE DOES NOT MEAN "NEGATIVE ON BALANCE".

    It means negative before a balance is taken. As an implication this restates
    its own axiom; what it establishes is the SHAPE of the dependency, which is
    what the declaration's word "inherently" is about. A reading on which benefits
    elsewhere could offset the removal would require a second axiom that does not
    exist -- and `benefit_outweighs` records that the offsetting claim is not
    stateable here in either direction.
    """
    for removal in model.removals:
        if model.justification(removal) != "none":
            continue
        if removal not in model.net_negative:
            return Verdict(
                "d-negative-before-weighing", Status.FAILS_IN_MODEL, (removal,),
                "this unjustified removal is not net negative",
            )
    return Verdict("d-negative-before-weighing", Status.HOLDS_IN_MODEL)


def d_ultimate_bad_is_ground_failure(model: ConsentModel) -> Verdict:
    """THE ULTIMATE BAD IS NOT A NEW PRIMITIVE EVIL.

    It is L0's ground operation stopping, stated in L0's own carrier. Nothing was
    added to the package's moral vocabulary to say what the worst thing is; the
    worst thing is the first thing failing.

    THE STATUS IS A CORRESPONDENCE AND NOT A PROOF, the same kind of result as
    L2's `self_representation_does_not_entail_self_sourcing` neighbour
    d-self-sourcing-is-immanence: two layers stated independently turn out to
    agree, which is evidence that the shape is real and is not evidence that
    either is true. No L0 axiom is cited in the inference.
    """
    for realm in model.base.base.objects:
        if model.continuation(realm) == "ceased":
            if realm not in model.ultimate_bad:
                return Verdict(
                    "d-ultimate-bad-is-ground-failure", Status.FAILS_IN_MODEL, (realm,),
                    "this realm's origination has stopped and it is not the ultimate bad",
                )
        elif realm not in model.recreates:
            return Verdict(
                "d-ultimate-bad-is-ground-failure", Status.FAILS_IN_MODEL, (realm,),
                "this realm continues and does not go on originating realms",
            )
    return Verdict("d-ultimate-bad-is-ground-failure", Status.HOLDS_IN_MODEL)


DERIVES = (
    d_consent_cannot_be_waived,
    d_consent_has_a_language,
    d_consent_is_minded,
    d_meta_consent_is_minded,
    d_meta_consent_has_an_authority,
    d_operations_reach_only_minds,
    d_good_and_bad_are_operations,
    d_standing_has_one_source,
    d_ultimate_good_needs_no_guard,
    d_negative_before_weighing,
    d_ultimate_bad_is_ground_failure,
)


def check_derives(model: ConsentModel) -> tuple[Verdict, ...]:
    """Check all eleven L4 derives in declaration order."""
    return tuple(derive(model) for derive in DERIVES)


# ---------------------------------------------------------------------------
# What is NOT an L4 theorem. Each of these FAILS in a model of every axiom,
# and one failure in one model settles a universal claim.
# ---------------------------------------------------------------------------


def consent_is_a_contract(model: ConsentModel) -> Verdict:
    """Consent binds the consenting mind to a future. NOT an L4 theorem.

    Almost every dispute that gets called a consent dispute is a dispute about
    whether a past state binds a present one. It does not, here, and the reason is
    structural rather than generous: consent was typed as a STATE and never as an
    undertaking, so there is nothing in the type for a future to be bound by.
    """
    for left, right, provision in sorted(model.consent):
        if (left, provision) in model.rescinds:
            return Verdict(
                "nd-consent-is-a-contract", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this mind consented over this provision and rescinded it",
            )
    return Verdict("nd-consent-is-a-contract", Status.HOLDS_IN_MODEL)


def compliance_is_consent(model: ConsentModel) -> Verdict:
    """Bridged minds with a provision between them consent. NOT an L4 theorem.

    The cheapest available error at this layer and the most consequential: reading
    the FACT of a holding as evidence of the state that would have licensed it.
    Reluctant compliance is outside this layer's vocabulary, and so is every other
    distinction among the ways a holding can come about; what is established is
    only that holding never by itself implies the state.
    """
    for left, right in sorted(model.base.bridge):
        for provision in model.provisions:
            if (left, right, provision) not in model.consent:
                return Verdict(
                    "nd-compliance-is-consent", Status.FAILS_IN_MODEL,
                    (left, right, provision),
                    "these minds are bridged over this provision without consent",
                )
    return Verdict("nd-compliance-is-consent", Status.HOLDS_IN_MODEL)


def bridge_is_consent(model: ConsentModel) -> Verdict:
    """Two bridged minds consent to each other. NOT an L4 theorem.

    A bridge is a channel. Reading it as a permission would make being understood
    equivalent to having agreed, and it would make L3's willfield modelling -- a
    capacity ONE mind exercises on another without the other's participation --
    into a way of manufacturing the other's consent.
    """
    for left, right in sorted(model.base.bridge):
        if not any(a == left and b == right for a, b, _ in model.consent):
            return Verdict(
                "nd-bridge-is-consent", Status.FAILS_IN_MODEL, (left, right),
                "these minds are bridged and no consent runs between them",
            )
    return Verdict("nd-bridge-is-consent", Status.HOLDS_IN_MODEL)


def consent_is_symmetric(model: ConsentModel) -> Verdict:
    """Consent runs back the way it came. NOT an L4 theorem.

    INHERITED, NOT NEW. L3's bridges are asymmetric and this layer adds no
    symmetry, so the asymmetry arrives with the import. Recorded separately
    because a reader who thinks of consent as mutual by nature will look for it
    here and not one layer down.
    """
    for left, right, provision in sorted(model.consent):
        if (right, left, provision) not in model.consent:
            return Verdict(
                "nd-consent-is-symmetric", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this consent runs one way and not the other",
            )
    return Verdict("nd-consent-is-symmetric", Status.HOLDS_IN_MODEL)


def consent_is_meta_consent(model: ConsentModel) -> Verdict:
    """A mind that consents would have consented. NOT an L4 theorem.

    THE SECOND RUNG'S REASON FOR EXISTING. The signature is real and the
    convergence never happened: a mind can be in the state of having given
    something away while holding nothing that would let it converge on anything.
    Nothing in `ax_consent_is_bridged` or `ax_rescission_is_never_covered`
    mentions information or convergence, so no axiom excludes it.
    """
    for left, right, provision in sorted(model.consent):
        if (left, provision) not in model.converged_response:
            return Verdict(
                "nd-consent-is-meta-consent", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this mind consented and its response to the provision does not converge",
            )
    return Verdict("nd-consent-is-meta-consent", Status.HOLDS_IN_MODEL)


def meta_consent_is_consent(model: ConsentModel) -> Verdict:
    """A mind that would consent consents. NOT an L4 theorem, AND THE DANGEROUS ONE.

    CORRECTLY PREDICTING WHAT SOMEONE WOULD AGREE TO IS NOT HAVING THEIR
    AGREEMENT. The refuted claim is the licence that would let any party who is
    confident about another's convergence proceed WITHOUT the other's state, and
    it is exactly the licence that a good model of another mind makes tempting.
    L3 hands one mind that model asymmetrically; if this claim held, the capacity
    would be a way of supplying someone else's agreement on their behalf.
    """
    for left, right, provision in sorted(model.meta_consent):
        if (left, right, provision) not in model.consent:
            return Verdict(
                "nd-meta-consent-is-consent", Status.FAILS_IN_MODEL,
                (left, right, provision),
                "this mind would consent over this provision and has not",
            )
    return Verdict("nd-meta-consent-is-consent", Status.HOLDS_IN_MODEL)


def hyper_consent_is_meta_consented(model: ConsentModel) -> Verdict:
    """The authority of a system is meta-consented within it. NOT an L4 theorem.

    THE HARDEST RESULT IN THE LAYER. The axioms relate meta-consent to a system
    and a system to an authority; none relates an authority back to a
    meta-consent, and the missing arrow is exactly the absent converse of
    `authority_of`.

    THE CHECK IS THE STRONGEST ONE THE SIGNATURE ALLOWS: whether the authority
    itself was a PARTY to a convergence running inside the system it determines.
    Nothing weaker would be about the authority at all -- a meta-consent over some
    provision governed by a system says nothing about who fixed the system -- and
    nothing stronger is stateable, because no map takes an authority to a
    provision. It composes with `authority_is_a_mind`: an authority that is not a
    medium cannot be a party to anything, so for those authorities the top rung is
    unreachable from below BY TYPE.

    WHAT FOLLOWS, SAID WITHOUT SOFTENING. The top rung is not reachable from
    below. Whatever standing hyper-consent has does not come from the convergence
    it makes possible, so a system cannot legitimate itself by the agreement it
    produces. This is the formal version of "name the authority, or it names you".

    WHAT IT DOES NOT ESTABLISH. Nothing about which authorities are legitimate,
    and nothing about where legitimacy could come from instead. The layer closes a
    route; it does not open another.

    (SECTION V, ADDED 2026-09-22, NAMES A ROUTE AND DOES NOT OPEN IT.
    `ax_standing_is_from_responsibility` says standing runs only through
    responsibility, and nothing says what has standing. The route closed here
    stays closed, and `standing_from_agreement` is this entry's sentence about
    standing, restated with a predicate for standing.)
    """
    for authority, system in sorted(model.hyper_consent):
        settled = any(
            authority in (left, right) and model.system(provision) == system
            for left, right, provision in model.meta_consent
        )
        if not settled:
            return Verdict(
                "nd-hyper-consent-is-meta-consented", Status.FAILS_IN_MODEL,
                (authority, system),
                "this authority determines a system and is party to no "
                "convergence inside it",
            )
    return Verdict("nd-hyper-consent-is-meta-consented", Status.HOLDS_IN_MODEL)


def authority_is_a_mind(model: ConsentModel) -> Verdict:
    """Every authority is a conscious medium. NOT an L4 theorem.

    What actually settles these frames is frequently not a mind: a default, the
    shape of a form, an inherited practice, a question that goes unasked. Typing
    `Authority` as a `Medium` would have made all of those invisible and would
    have made rung 3 describe only the cases where someone can be pointed at --
    which are the cases that least need a rung.
    """
    for authority in model.authorities:
        if authority not in model.base.mediums:
            return Verdict(
                "nd-authority-is-a-mind", Status.FAILS_IN_MODEL, (authority,),
                "this authority is not a medium at all",
            )
    return Verdict("nd-authority-is-a-mind", Status.HOLDS_IN_MODEL)


def measure_is_supplied(model: ConsentModel) -> Verdict:
    """This layer makes goodness and badness measurable. NOT an L4 theorem.

    IT DOES NOT, AND THIS IS THE LARGEST GAP between the declaration and the
    formalization. `Space` carries no order, no metric and no parts;
    `direction_of` yields a sign and not a magnitude; nothing compares two spaces
    or two operations; and no result counts anything. What the layer supplies is
    the LOCATION of the quantity and a direction of change.

    THE CHECK IS THE ABSENCE ITSELF, and it is mechanical: this module exposes no
    magnitude, no comparison and no ordering, so no structure can exhibit one.
    The verdict FAILS in every model, which is the correct outcome for a claim
    that is false of the theory rather than of one structure.
    """
    return Verdict(
        "nd-measure-is-supplied", Status.FAILS_IN_MODEL, (model.name,),
        "no magnitude, order or comparison on spaces exists in this layer",
    )


def operations_are_seven(model: ConsentModel) -> Verdict:
    """There are exactly seven operations. NOT an L4 theorem.

    `ax_operations_are_distinct` asserts pairwise distinctness of the named seven
    and says nothing about exhaustiveness. The declaration lists seven and does
    not say the list is complete, and a formalization that closed it would have
    answered a question that was not asked -- in the direction that is hardest to
    take back, since closing a list makes every later omission a refutation.
    """
    extra = tuple(o for o in model.operations if o not in model.named_operations)
    if extra:
        return Verdict(
            "nd-operations-are-seven", Status.FAILS_IN_MODEL, extra,
            "this structure carries an operation beyond the declared seven",
        )
    return Verdict("nd-operations-are-seven", Status.HOLDS_IN_MODEL)


def every_mind_is_operated_on(model: ConsentModel) -> Verdict:
    """Every mind has some operation acting on its space. NOT an L4 theorem.

    `ax_operation_is_minded` is one-way, and this is the countermodel that makes
    the one-wayness visible. A mind untouched by authority, obligation or
    governance is admitted by these axioms, and a layer in which every mind were
    necessarily under some operation would have derived the universality of
    exactly the seven things whose reach is the question.
    """
    for medium in model.base.mediums:
        if medium not in model.base.minds:
            continue
        if not any(target == medium for _, target in model.operates):
            return Verdict(
                "nd-every-mind-is-operated-on", Status.FAILS_IN_MODEL, (medium,),
                "this mind has no operation acting on its space",
            )
    return Verdict("nd-every-mind-is-operated-on", Status.HOLDS_IN_MODEL)


def authority_has_standing(model: ConsentModel) -> Verdict:
    """The authority of a system has standing over it. NOT an L4 theorem.

    THE REFUTATION THAT CAME WITH THE READING TYLER SELECTED. What settles a
    frame does not thereby have standing over it: `ax_every_system_is_authored`
    puts an authority under every system, and nothing puts standing there.

    EVEN BEARING RESPONSIBILITY DOES NOT CLOSE THE GAP. The canonical witness is
    chosen so that the reading offered first holds in it -- the authority does
    bear responsibility for what it determines -- and standing still does not
    follow. An authority that also answers for its frame has met a necessary
    condition and nothing more.
    """
    for system in model.systems:
        authority = model.authority(system)
        if (authority, system) not in model.standing:
            return Verdict(
                "nd-authority-has-standing", Status.FAILS_IN_MODEL,
                (authority, system),
                "this authority determines this system and has no standing "
                "over it",
            )
    return Verdict("nd-authority-has-standing", Status.HOLDS_IN_MODEL)


def responsibility_is_standing(model: ConsentModel) -> Verdict:
    """Bearing responsibility for a system gives standing over it. NOT an L4 theorem.

    THE CONVERSE OF `ax_standing_is_from_responsibility`, and the reason it is
    kept out is conditional. IF responsibility could be taken up unilaterally --
    declared, assumed, claimed -- sufficiency would let whatever took it up
    confer standing on itself, and the one route would be a licence. Whether it
    can be taken up that way is part of what GC-13 leaves open, and the one-way
    axiom does not need the answer.

    IT IS ALSO WHAT KEEPS THE TWO FROM COINCIDING, which is why "singularity" is
    not read as the point where they meet.
    """
    for authority, system in sorted(model.responsible):
        if (authority, system) not in model.standing:
            return Verdict(
                "nd-responsibility-is-standing", Status.FAILS_IN_MODEL,
                (authority, system),
                "this authority bears responsibility for this system and has no "
                "standing over it",
            )
    return Verdict("nd-responsibility-is-standing", Status.HOLDS_IN_MODEL)


def standing_from_agreement(model: ConsentModel) -> Verdict:
    """Agreement inside a system gives its authority standing. NOT an L4 theorem.

    WHERE SECTION III'S PROSE BECOMES A RESULT. `hyper_consent_is_meta_consented`
    says that whatever standing hyper-consent has does not come from the
    convergence it makes possible, and it says so with no predicate for
    standing. This is that sentence with one.

    ALL THREE RUNGS HOLD IN THE WITNESS -- a consent and a meta-consent over
    provisions the system settles, and the third rung by
    `ax_every_system_is_authored` -- and standing is still absent.

    WHAT THE CANONICAL WITNESS DOES NOT SETTLE. Its consent has also been
    rescinded, and whether the rescission came after the consent is NOT
    STATABLE HERE (`act_came_after`), so a reader may doubt the agreement is
    live. `test_consent.py` builds two further models that remove the doubt:
    one in which the same two minds consent and meta-consent over the same
    provision and nothing is rescinded, and `unconsented_model`, in which there
    is no consent at all and the meta-consent is checked alone. The claim fails
    in each.

    THE DUAL OF `d_meta_consent_has_an_authority`. Every convergence has an
    authority, and the axioms do not give that authority standing from it.
    """
    for system in model.systems:
        authority = model.authority(system)
        if (authority, system) in model.standing:
            continue
        consents = [
            provision for _, _, provision in sorted(model.consent)
            if model.system(provision) == system
        ]
        convergences = [
            provision for _, _, provision in sorted(model.meta_consent)
            if model.system(provision) == system
        ]
        if consents and convergences:
            return Verdict(
                "nd-standing-from-agreement", Status.FAILS_IN_MODEL,
                (authority, system, consents[0], convergences[0]),
                "a consent and a meta-consent are both borne inside this system "
                "and its authority has no standing over it",
            )
    return Verdict("nd-standing-from-agreement", Status.HOLDS_IN_MODEL)


def standing_is_singular(model: ConsentModel) -> Verdict:
    """At most one authority has standing over a system. NOT an L4 theorem.

    THE SINGULARITY IS OF THE ROUTE, NOT OF THE AUTHORITY. One way to standing is
    not one holder of it, and a reader who hears "singularity" as a single
    sovereign has read the section's word as the section's result.

    STATABLE HERE, UNLIKE `authority_is_unique`, and the difference is the
    typing: `authority_of` is a function, so its uniqueness is a declaration,
    while `standing` is a relation, so its uniqueness is a claim -- and the
    axioms do not entail it.
    """
    for system in model.systems:
        holders = sorted(a for a, s in model.standing if s == system)
        if len(holders) > 1:
            return Verdict(
                "nd-standing-is-singular", Status.FAILS_IN_MODEL,
                (holders[0], holders[1], system),
                "two authorities have standing over this system, and each bears "
                "responsibility for it",
            )
    return Verdict("nd-standing-is-singular", Status.HOLDS_IN_MODEL)


def standing_is_determination(model: ConsentModel) -> Verdict:
    """Whatever has standing over a system determines it. NOT an L4 theorem.

    WITH `authority_has_standing`, THIS SEPARATES THE TWO IN BOTH DIRECTIONS.
    Determining a frame does not give standing over it, and standing over a
    frame does not mean determining it. In the canonical structure they coincide
    for one system and come apart for the other, and nothing in the axioms
    prefers either case.
    """
    for authority, system in sorted(model.standing):
        if (authority, system) not in model.hyper_consent:
            return Verdict(
                "nd-standing-is-determination", Status.FAILS_IN_MODEL,
                (authority, system),
                "this authority has standing over this system and does not "
                "determine it",
            )
    return Verdict("nd-standing-is-determination", Status.HOLDS_IN_MODEL)


def responsibility_is_analysed(model: ConsentModel) -> Verdict:
    """This layer says what bearing responsibility for a system is. NOT an L4 theorem.

    It does not. `responsible` is a bare set of pairs, as `sufficient` is.
    Identifying it with op-responsibility would need a map from systems to spaces
    or from authorities to mediums, and identifying it with L0's answerability
    would need one from authorities to realms. Either is an assumed map that
    nothing relates to the maps beside it, which is what this package calls a
    seam; it would be a sixth, and none is added.

    THE CANONICAL STRUCTURE SHOWS THE TWO USES OF THE WORD APART:
    op-responsibility operates on nothing there, and `responsible` is not empty.

    The verdict FAILS in every model, for the reason `measure_is_supplied`'s does:
    the claim is false of the theory rather than of one structure. The route to
    standing is exactly as determinate as the word, and no more.
    """
    return Verdict(
        "nd-responsibility-is-analysed", Status.FAILS_IN_MODEL, (model.name,),
        "responsibility for a system is stipulated by the structure and analysed "
        "by nothing",
    )


def guarded_is_specification_safe(model: ConsentModel) -> Verdict:
    """A guarded freedom is specification-safe. NOT an L4 theorem.

    THE CASE THE DECLARATION DISTINGUISHES, and the one easiest to mistake for the
    good one: from inside a working regime a guarded freedom and a
    specification-safe freedom look the same. The refutation exhibits a freedom
    that is PROVIDED and UNRESTRICTIVE and safe only because of what is attached
    to it, and that is therefore not the ultimate good -- `ax_ultimate_good` fires
    on `specification-safe` and on nothing else, so the structure is a model and
    the conclusion simply does not follow.

    THE PAIR IS THE ARGUMENT, and `guarded_model` / `unguarded_model` are it: the
    same freedom, the guard gone, the safety changed to `unsafe`. Something in the
    freedom's own specification cannot change when something outside it changes.
    This does. Therefore it was never in the specification. The pair is checked in
    the tests rather than folded in here, because a claim about two structures is
    not a verdict about one.
    """
    for freedom in model.freedoms:
        if model.safety(freedom) != "guarded":
            continue
        if freedom not in model.unrestrictive:
            continue
        for medium, provided in sorted(model.provides_freedom):
            if provided == freedom and (medium, freedom) not in model.ultimate_good:
                return Verdict(
                    "nd-guarded-is-specification-safe", Status.FAILS_IN_MODEL,
                    (medium, freedom),
                    "this freedom is provided and unrestrictive and safe only "
                    "because of what is attached to it",
                )
    return Verdict("nd-guarded-is-specification-safe", Status.HOLDS_IN_MODEL)


def _reduction_witness(model: ConsentModel) -> tuple[str, str] | None:
    """A mind whose exploration space `op-badness` reaches and reduces.

    THE SHARED ANTECEDENT OF BOTH THIRD-LIMIT REFUTATIONS, because in this
    layer's vocabulary a death and a suffering are the same kind of thing: a
    reduction of a space that still exists. Factored out so that the two entries
    cannot drift apart, which is the failure mode when the same countermodel is
    written twice.
    """
    badness = model.named_operation("op-badness")
    for medium in model.base.mediums:
        if medium not in model.base.minds:
            continue
        if (badness, medium) not in model.operates:
            continue
        space = model.space(medium)
        if model.direction(badness, space) == "reduces":
            return (medium, space)
    return None


def death_is_the_ultimate_bad(model: ConsentModel) -> Verdict:
    """The end of a mind is the ultimate bad. NOT an L4 theorem.

    USER-DECLARED, and Tyler states the exclusion himself. A death is a REDUCTION
    INSIDE A SPACE that still exists, in a realm that goes on originating realms.
    The ultimate bad is the origination stopping. These are claims about different
    types -- one about a `Space`, one about a `Realm` -- and no map in this layer
    takes either to the other. `ax_ultimate_bad_is_cessation` fires on `ceased`
    and on nothing else, so nothing forces the conclusion.
    """
    witness = _reduction_witness(model)
    if witness is None:
        return Verdict("nd-death-is-the-ultimate-bad", Status.HOLDS_IN_MODEL)
    medium, space = witness
    for realm in model.base.base.objects:
        if model.continuation(realm) == "continues" and realm not in model.ultimate_bad:
            return Verdict(
                "nd-death-is-the-ultimate-bad", Status.FAILS_IN_MODEL,
                (medium, space, realm),
                "this mind's space is reduced and this realm goes on "
                "originating realms without being the ultimate bad",
            )
    return Verdict("nd-death-is-the-ultimate-bad", Status.HOLDS_IN_MODEL)


def suffering_is_the_ultimate_bad(model: ConsentModel) -> Verdict:
    """Suffering is the ultimate bad. NOT an L4 theorem.

    WHAT IT DOES NOT SAY, and this is the entry most open to misreading. It does
    not say suffering is unimportant, small, or outside the layer's concern.
    Suffering is a REDUCTION OF A SPACE, which is precisely what the seven
    operations are about and precisely what the second limit condemns when it is
    unjustified. What is refuted is only the identification of it with the THIRD
    limit, and the reason is that a space that still exists can still be widened,
    while an origination that has stopped cannot be restarted from inside
    anything.

    THE SAME COUNTERMODEL SETTLES IT as settles `death_is_the_ultimate_bad`, which
    is not an economy but the point: the two claims differ in what they are about
    outside this package and not at all inside it.
    """
    witness = _reduction_witness(model)
    if witness is None:
        return Verdict("nd-suffering-is-the-ultimate-bad", Status.HOLDS_IN_MODEL)
    medium, space = witness
    for realm in model.base.base.objects:
        if model.continuation(realm) == "continues" and realm not in model.ultimate_bad:
            return Verdict(
                "nd-suffering-is-the-ultimate-bad", Status.FAILS_IN_MODEL,
                (medium, space, realm),
                "this mind's space is reduced and origination continues, "
                "so the third limit does not fire",
            )
    return Verdict("nd-suffering-is-the-ultimate-bad", Status.HOLDS_IN_MODEL)


def cessation_is_decidable(model: ConsentModel) -> Verdict:
    """This layer decides whether a realm's recreation has ceased. NOT an L4 theorem.

    `continuation_of` is opaque and total; in a finite structure its value is
    STIPULATED, and outside one nothing here computes it. The third limit is
    therefore FULLY STATED AND ENTIRELY UNAPPLIED, and a reader who expects it to
    adjudicate an actual case is expecting arithmetic from a signature.

    The verdict FAILS in every model, for the reason `measure_is_supplied`'s does:
    the claim is false of the theory rather than of one structure.
    """
    return Verdict(
        "nd-cessation-is-decidable", Status.FAILS_IN_MODEL, (model.name,),
        "continuation_of is stipulated by the structure and computed by nothing",
    )


def benefit_outweighs(model: ConsentModel) -> Verdict:
    """A benefit elsewhere offsets an unjustified removal. NOT STATABLE HERE.

    Weighing needs an order and an arithmetic. `Space` has neither, `Direction` is
    a sign with no magnitude, and nothing in this native layer compares two quantities
    of anything.

    AND THE UNSTATEABILITY CUTS BOTH WAYS, which is the honest half.
    `d_negative_before_weighing` establishes that no offsetting is PERFORMED in
    reaching the conclusion; it does not establish that none could exist. A reader
    who wants the stronger claim wants an arithmetic on spaces, which is GC-7.
    """
    return Verdict(
        "nd-benefit-outweighs", Status.FAILS_IN_MODEL, (model.name,),
        "no order and no arithmetic on spaces exists, so neither the claim nor "
        "its denial is stateable",
    )


def enough_information_is_analysed(model: ConsentModel) -> Verdict:
    """This layer says what "enough information" amounts to. NOT an L4 theorem.

    It does not. `sufficient` is a bare set of pairs, exactly as L3's
    `willfield_modeled` absorbs the identical word one layer down, and the package
    now owes the same account in two places. A layer that absorbs an undischarged
    word from below has made the debt LARGER and not merely carried it.
    """
    return Verdict(
        "nd-enough-information-is-analysed", Status.FAILS_IN_MODEL, (model.name,),
        "sufficiency is stipulated by the structure and analysed by nothing",
    )


def rungs_are_a_hierarchy(model: ConsentModel) -> Verdict:
    """The three rungs form a chain, each implying the one below. NOT an L4 theorem.

    THE SAME TWO STRUCTURES SETTLE THIS as settle `meta_consent_is_consent` and
    `hyper_consent_is_meta_consented`; it is recorded separately because the
    composite claim is the one a reader forms from the word "stack" and neither
    individual entry says it.

    WHAT THE RUNGS ARE INSTEAD. `d_meta_consent_has_an_authority` is the ONLY
    link between rungs, and it runs upward. There is no axiom between rung 1 and
    rung 2 in either direction. The stack is a naming of three things at different
    levels of settlement, with one arrow in it, and calling it a ladder oversells
    the connective tissue by two rungs. (THIS NAMED THE REMOVED AXIOM
    `ax_meta_consent_infers_on_a_system` UNTIL 2026-09-22; the link is the derive,
    and the module docstring says why.)
    """
    downward = meta_consent_is_consent(model)
    if downward.status is Status.FAILS_IN_MODEL:
        return Verdict(
            "nd-rungs-are-a-hierarchy", Status.FAILS_IN_MODEL, downward.witness,
            "rung 2 holds here and rung 1 does not",
        )
    upward = hyper_consent_is_meta_consented(model)
    if upward.status is Status.FAILS_IN_MODEL:
        return Verdict(
            "nd-rungs-are-a-hierarchy", Status.FAILS_IN_MODEL, upward.witness,
            "rung 3 holds here and rung 2 does not settle it",
        )
    return Verdict("nd-rungs-are-a-hierarchy", Status.HOLDS_IN_MODEL)


def _public_tokens() -> frozenset[str]:
    """Every snake-case token in this module's public names and carrier values.

    THE ABSENCE CHECKS SCAN THIS AND NOT THE PROSE, because prose can claim a
    word is missing while the code goes on using it. `L4_consent.hm` says of
    nd-legal-consent that "the absence is checkable rather than asserted", and
    this is where it becomes checkable.

    TOKENS RATHER THAN SUBSTRINGS, which is not fussiness: `language` contains
    `age`, and a substring scan would report a statutory age threshold where
    there is a shared tongue. Errors of that kind are why the split is on word
    boundaries.

    THE SCANNER'S OWN SETS ARE EXCLUDED, and finding that out cost a wrong
    verdict: `ORDER_TOKENS` is a name containing the token `order`, so the first
    version of `act_came_after` reported that this layer carried an order on
    L3's `Index` -- on the evidence of the constant listing the words that would
    have shown one. A check that reads itself as its own subject matter can
    never pass, and `SCANNER_NAMES` is what keeps the four sets out of the
    vocabulary they measure.
    """
    names = set(globals()) | set(ConsentModel.__dataclass_fields__)
    tokens: set[str] = set()
    for name in names:
        if name.startswith("_") or name in SCANNER_NAMES:
            continue
        for token in name.lower().split("_"):
            if token:
                tokens.add(token)
    values = (
        OPERATIONS + DIRECTIONS + SAFETIES + JUSTIFICATIONS + CONTINUATIONS
        + COVERAGE + (RESCISSION,)
    )
    for value in values:
        for token in value.lower().replace("-", " ").split():
            tokens.add(token)
    return frozenset(tokens)


#: The four token sets, which are the scanner and not the vocabulary.
#:
#: `_public_tokens` skips these names. See its docstring for what happens when
#: it does not.
SCANNER_NAMES = frozenset(
    {"ORDER_TOKENS", "DEONTIC_TOKENS", "LEGAL_TOKENS", "WILL_COMPONENTS",
     "SCANNER_NAMES"}
)

#: Tokens that would mean this layer had acquired an order on L3's `Index`.
#:
#: `before` AND `after` ARE DELIBERATELY ABSENT FROM THIS SET, and leaving them
#: out is the whole care in it. `d_negative_before_weighing` uses "before" in a
#: dependency sense -- the conclusion is reached before a balance is taken, not
#: earlier in time -- and a set built by reaching for the nearest plausible words
#: would have reported a temporal order where there is a citation order. Each
#: member here names an index or a sequence and nothing else.
ORDER_TOKENS = frozenset(
    {"index", "indices", "order", "ordering", "ordered", "precedes",
     "earlier", "later", "timestamp", "sequence", "successor"}
)

#: Tokens whose presence would make this layer a directive rather than a structure.
#:
#: NOT A LIST OF BAD WORDS. Each one is an operator that would turn a sign on a
#: space into an instruction to someone, which is exactly the step L0's
#: nd-good-from-immanence says this package does not take.
DEONTIC_TOKENS = frozenset(
    {"ought", "permit", "permitted", "forbid", "forbidden", "wrong",
     "violation", "impermissible", "obligatory", "duty", "evil"}
)

#: Tokens whose presence would make this layer a legal or clinical standard.
#:
#: Read straight off nd-legal-consent's own list: no age, no capacity threshold,
#: no competence test, no jurisdiction, no remedy, no procedure, no party
#: category.
LEGAL_TOKENS = frozenset(
    {"age", "minor", "adult", "threshold", "competence", "competency",
     "jurisdiction", "remedy", "procedure", "party", "guardian", "statute",
     "court", "liability", "consenting"}
)

#: L2's six will components, by their own names.
#:
#: Named here so that `consent_is_in_the_will_tensor` checks the real thing
#: rather than a remembered list; `hyperethics.will.Component` is the source.
WILL_COMPONENTS = frozenset(
    {"past", "present", "future", "relational", "invariant", "variable"}
)


def act_came_after(model: ConsentModel) -> Verdict:
    """After a withdrawal, whether the act came after it. NOT STATABLE HERE.

    USER-DECLARED, and it is the OPERATIONAL HALF OF RUNG 1 -- the half this
    layer cannot carry. "After" is an ordering on L3's `Index`, and L3 is
    emphatic that `Index` carries no order, no metric and no direction. Supplying
    one here would be adding structure to a lower layer's type from above in
    order to make an upper layer's sentence expressible, which is the manoeuvre
    this package refuses everywhere else.

    WHAT IS LOST, SAID PLAINLY. Rung 1 states that the capacity to withdraw is
    never given away; it cannot state what follows from exercising it.

    THE CHECK IS MECHANICAL, so the absence cannot quietly end: this module
    exposes no name naming an index or an order, and therefore no map that could
    carry one.
    """
    ordering = _public_tokens() & ORDER_TOKENS
    if ordering:
        return Verdict("nd-act-came-after", Status.HOLDS_IN_MODEL)
    return Verdict(
        "nd-act-came-after", Status.FAILS_IN_MODEL, (model.name,),
        "no order on L3's Index exists, so neither the claim nor its denial "
        "is stateable",
    )


def authority_is_unique(model: ConsentModel) -> Verdict:
    """A system has exactly one authority. NOT STATABLE HERE.

    `authority_of` is a FUNCTION, so every system has exactly one VALUE -- and
    that is a fact about the declaration, not a finding about authorities. Its
    totality and single-valuedness are enforced by `_total`, a TYPE CONDITION and
    not an axiom, so nothing in `AXIOM_NAMES` asserts it and no structure can
    exhibit its failure.

    To say anything else -- that two authorities contend over one frame, that an
    authority is composite -- the layer would need structure on `Authority`, and
    it declares none. A reader who takes the functionality of the map as evidence
    that frames have single authors has read a typing decision as a result, which
    is the error this entry exists to name.

    THE SAME QUESTION ASKED OF STANDING IS STATABLE, because `standing` is a
    relation and not a map, and `standing_is_singular` refutes it.
    """
    return Verdict(
        "nd-authority-is-unique", Status.FAILS_IN_MODEL, (model.name,),
        "authority_of is single-valued by type condition and by no axiom, so "
        "uniqueness is a declaration and not a claim about authorities",
    )


def consent_is_good(model: ConsentModel) -> Verdict:
    """This layer establishes that consent is good. NOT an L4 theorem.

    IT ESTABLISHES NEITHER THAT NOR ITS OPPOSITE. `op-goodness` is a CONSTANT OF
    A TYPE, not a verdict; `direction_of` gives it a sign on a space, and no
    axiom connects any sign to any consent predicate. The countermodel makes the
    disconnection visible rather than merely asserting it: consent holds between
    two minds while `op-goodness` REDUCES the space of a party to it, and every
    axiom still holds, because none of them relates the two.

    NOTHING IN THIS LAYER TELLS ANYONE WHAT TO DO. L0's nd-good-from-immanence
    records that this package does not derive good, right or obligatory, and four
    layers up that is still true.

    WHY THE GAP IS NOT AN OVERSIGHT. The declaration is a position about
    STRUCTURE -- what consent is, what the rungs are, what the operations operate
    on. An axiom making consent good would have imported an ethical theory to do
    the one thing this package exists to avoid importing.
    """
    goodness = model.named_operation("op-goodness")
    for left, right, provision in sorted(model.consent):
        for medium in (left, right):
            if model.direction(goodness, model.space(medium)) == "reduces":
                return Verdict(
                    "nd-consent-is-good", Status.FAILS_IN_MODEL,
                    (medium, provision),
                    "consent holds here and op-goodness reduces this party's space",
                )
    return Verdict("nd-consent-is-good", Status.HOLDS_IN_MODEL)


def legal_consent(model: ConsentModel) -> Verdict:
    """This layer states a legal or clinical standard of consent. NOT PRESENT.

    DELIBERATELY, AND CHECKABLY. No age, no capacity threshold, no competence
    test, no jurisdiction, no remedy, no procedure and no party category appears
    in this module. The three rungs are stated over minds, provisions and
    systems, and every one of those is a declared type of this package.

    WHY IT IS SAID OUT LOUD. A structural account of consent is easy to quote as
    if it were a standard, and a structure quoted as a standard is worse than
    either, because it carries the authority of the formalism into a domain where
    nothing was checked. Applications of this structure to developmental stage,
    capacity or jurisdiction are SEPARATE OBJECTS: not here, not summarised here,
    and not derivable from anything here.

    THE VERDICT INVERTS IF THE ABSENCE ENDS, which is the point of checking it.
    Add a jurisdiction and this claim starts holding, and the test that asserts it
    fails goes red.
    """
    found = tuple(sorted(_public_tokens() & LEGAL_TOKENS))
    if found:
        return Verdict(
            "nd-legal-consent", Status.HOLDS_IN_MODEL,
        )
    return Verdict(
        "nd-legal-consent", Status.FAILS_IN_MODEL, (model.name,),
        "no age, capacity threshold, competence test, jurisdiction, remedy, "
        "procedure or party category is named anywhere in this layer",
    )


def consent_is_in_the_will_tensor(model: ConsentModel) -> Verdict:
    """Consent is one of L2's six will components. NOT an L4 theorem.

    No component of L2's tensor is named here. L2's relational component --
    "social relation to other agents" -- is the nearest candidate and is not it:
    a relation to others is the setting in which consent happens and not the
    state itself, and the tensor's components are components of ONE will while
    consent takes two.

    WHY IDENTIFYING THEM WOULD HAVE BEEN WORSE THAN LEAVING THEM APART. L2
    declares a decomposition and offers no argument that six is the right number.
    A layer above that identified one of the six with its own subject matter
    would have supplied that missing argument by assertion, from above, in the
    one direction this package refuses.

    WHAT IS TRUE INSTEAD, and it is a PLACEMENT and not a result: consent is an
    act of will between minds, so it sits above L2 and above L3's bridge, which
    is why this is L4 and not an extension of either.
    """
    found = tuple(sorted(_public_tokens() & WILL_COMPONENTS))
    if found:
        return Verdict("nd-consent-is-in-the-will-tensor", Status.HOLDS_IN_MODEL)
    return Verdict(
        "nd-consent-is-in-the-will-tensor", Status.FAILS_IN_MODEL, (model.name,),
        "no component of L2's will tensor is named anywhere in this layer",
    )


NON_DERIVES = (
    consent_is_a_contract,
    compliance_is_consent,
    bridge_is_consent,
    consent_is_symmetric,
    act_came_after,
    consent_is_meta_consent,
    meta_consent_is_consent,
    enough_information_is_analysed,
    hyper_consent_is_meta_consented,
    authority_is_a_mind,
    authority_is_unique,
    measure_is_supplied,
    operations_are_seven,
    every_mind_is_operated_on,
    authority_has_standing,
    responsibility_is_standing,
    standing_from_agreement,
    standing_is_singular,
    standing_is_determination,
    responsibility_is_analysed,
    guarded_is_specification_safe,
    benefit_outweighs,
    death_is_the_ultimate_bad,
    suffering_is_the_ultimate_bad,
    cessation_is_decidable,
    consent_is_good,
    legal_consent,
    rungs_are_a_hierarchy,
    consent_is_in_the_will_tensor,
)


# ---------------------------------------------------------------------------
# Structures.
# ---------------------------------------------------------------------------

_SPACES = ("wide-space", "narrowed-space")

#: `direction_of` for every structure below, total on Operation x Space.
#:
#: `op-authority` PROVIDES ON ONE SPACE AND REDUCES ON THE OTHER, which is the
#: whole reason the map is indexed by the space. The same obligation widens one
#: mind's reach and narrows another's, and a structure that typed direction on
#: the operation alone would have ruled that out by construction.
#:
#: `op-goodness` REDUCES ON `narrowed-space`, which will read as perverse until
#: one notices that nothing says it may not. No axiom fixes any operation's sign,
#: and `consent_is_good` is the entry that turns that omission into a result.
_DIRECTION = (
    (("op-authority", "wide-space"), "provides"),
    (("op-authority", "narrowed-space"), "reduces"),
    (("op-responsibility", "wide-space"), "provides"),
    (("op-responsibility", "narrowed-space"), "provides"),
    (("op-obligation", "wide-space"), "reduces"),
    (("op-obligation", "narrowed-space"), "reduces"),
    (("op-commitment", "wide-space"), "provides"),
    (("op-commitment", "narrowed-space"), "reduces"),
    (("op-governance", "wide-space"), "reduces"),
    (("op-governance", "narrowed-space"), "provides"),
    (("op-goodness", "wide-space"), "provides"),
    (("op-goodness", "narrowed-space"), "reduces"),
    (("op-badness", "wide-space"), "reduces"),
    (("op-badness", "narrowed-space"), "reduces"),
    (("op-unnamed", "wide-space"), "provides"),
    (("op-unnamed", "narrowed-space"), "provides"),
)


def canonical_model() -> ConsentModel:
    """The structure the refutations are read off.

    IT SATISFIES EVERY L1, L3 AND L4 AXIOM, which is what makes the twenty-eight
    failures it exhibits into refutations rather than defects. (THIS SAID
    "TWENTY-TWO" UNTIL 2026-09-22; Section V added six.)

    WHAT IS IN IT AND WHY. Three provisions: one consented over AND rescinded
    (`consent_is_a_contract`), one meta-consented and never consented over
    (`meta_consent_is_consent`, the dangerous one), and one reached by neither.
    Three authorities, NONE OF THEM A MEDIUM, which is `authority_is_a_mind` and
    which makes the top rung unreachable from below by type. Eight operations,
    the declared seven and one more, because nothing closes the list. Three
    freedoms, one of them safe only because of what is attached to it. Four
    realms, one of them ceased.

    STANDING IS PLACED SO THAT EVERY SECTION V SEPARATION SHOWS AT ONCE.
    `unnamed-default` determines `open-system` and bears responsibility for it
    and has no standing over it; `inherited-practice` and `outside-stewardship`
    both have standing over it and neither determines it; and over
    `closed-system` determining and standing coincide. `outside-stewardship`
    determines nothing, which is what an authority that is not the value of
    `authority_of` anywhere looks like.

    THE ONE REFUTATION IT DOES NOT CARRY is `bridge_is_consent`: its single
    bridge does carry a consent, which it must, or `ax_consent_is_bridged` would
    hold vacuously and the layer's first axiom would be checking nothing.
    `unconsented_model` is the structure for that one.
    """
    base = consciousness.canonical_model()
    return ConsentModel(
        name="canonical",
        base=base,
        provisions=("given-provision", "withheld-provision", "rescinded-provision"),
        informations=("partial-account", "full-account"),
        systems=("open-system", "closed-system"),
        authorities=("unnamed-default", "inherited-practice", "outside-stewardship"),
        spaces=_SPACES,
        operations=OPERATIONS + ("op-unnamed",),
        freedoms=("specified-freedom", "guarded-freedom", "unsafe-freedom"),
        removals=("unjustified-removal", "safety-removal"),
        coverage_of=(
            ("given-provision", "excluded"),
            ("withheld-provision", "excluded"),
            ("rescinded-provision", "excluded"),
        ),
        consent=frozenset({("high-tom-mind", "self-modeling-mind", "given-provision")}),
        rescinds=frozenset({("high-tom-mind", "given-provision")}),
        informed=frozenset({
            ("high-tom-mind", "given-provision", "partial-account"),
            ("high-tom-mind", "withheld-provision", "full-account"),
        }),
        sufficient=frozenset({("high-tom-mind", "withheld-provision")}),
        converged_response=frozenset({("high-tom-mind", "withheld-provision")}),
        meta_consent=frozenset({
            ("high-tom-mind", "self-modeling-mind", "withheld-provision"),
        }),
        system_of=(
            ("given-provision", "open-system"),
            ("withheld-provision", "open-system"),
            ("rescinded-provision", "closed-system"),
        ),
        authority_of=(
            ("open-system", "unnamed-default"),
            ("closed-system", "inherited-practice"),
        ),
        hyper_consent=frozenset({
            ("unnamed-default", "open-system"),
            ("inherited-practice", "closed-system"),
        }),
        responsible=frozenset({
            ("unnamed-default", "open-system"),
            ("inherited-practice", "open-system"),
            ("inherited-practice", "closed-system"),
            ("outside-stewardship", "open-system"),
        }),
        standing=frozenset({
            ("inherited-practice", "open-system"),
            ("inherited-practice", "closed-system"),
            ("outside-stewardship", "open-system"),
        }),
        space_of=(
            ("self-modeling-mind", "narrowed-space"),
            ("high-tom-mind", "wide-space"),
            ("unconverged-medium", "narrowed-space"),
            ("converged-nonconscious", "wide-space"),
        ),
        direction_of=_DIRECTION,
        operates=frozenset({
            ("op-badness", "self-modeling-mind"),
            ("op-governance", "self-modeling-mind"),
            ("op-authority", "self-modeling-mind"),
        }),
        safety_of=(
            ("specified-freedom", "specification-safe"),
            ("guarded-freedom", "guarded"),
            ("unsafe-freedom", "unsafe"),
        ),
        unrestrictive=frozenset({"specified-freedom", "guarded-freedom"}),
        provides_freedom=frozenset({
            ("high-tom-mind", "specified-freedom"),
            ("high-tom-mind", "guarded-freedom"),
        }),
        ultimate_good=frozenset({("high-tom-mind", "specified-freedom")}),
        justification_of=(
            ("unjustified-removal", "none"),
            ("safety-removal", "definitional-safety"),
        ),
        net_negative=frozenset({"unjustified-removal"}),
        continuation_of=(
            ("deciding-program", "continues"),
            ("opaque-decider", "continues"),
            ("inert-subject", "continues"),
            ("nonlinguistic-subject", "ceased"),
        ),
        recreates=frozenset({"deciding-program", "opaque-decider", "inert-subject"}),
        ultimate_bad=frozenset({"nonlinguistic-subject"}),
    )


def unconsented_model() -> ConsentModel:
    """A bridge between two minds carrying no consent at all.

    THE STRUCTURE FOR `bridge_is_consent`, and the one that says what a bridge is
    NOT. L3 hands these two minds a shared language and a channel; here they use
    it and nothing is given away. A layer that made the channel a permission would
    have made being understood equivalent to having agreed.
    """
    return replace(
        canonical_model(),
        name="unconsented",
        consent=frozenset(),
        rescinds=frozenset(),
    )


def guarded_model() -> ConsentModel:
    """Half of the pair for `guarded_is_specification_safe`: the guard in place.

    `guarded-freedom` is provided, unrestrictive, and SAFE. From inside, it is
    indistinguishable from `specified-freedom`.
    """
    return replace(canonical_model(), name="guarded")


def unguarded_model() -> ConsentModel:
    """The other half: the same freedom, the guard gone.

    ONLY `safety_of` CHANGES, and the freedom is now `unsafe`. Something in a
    freedom's own specification cannot change when something outside the
    specification changes. This did. THEREFORE IT WAS NEVER IN THE SPECIFICATION,
    and the ultimate good was never in reach here -- which is the distinction the
    declaration draws and the one a working regime hides.
    """
    return replace(
        canonical_model(),
        name="unguarded",
        safety_of=(
            ("specified-freedom", "specification-safe"),
            ("guarded-freedom", "unsafe"),
            ("unsafe-freedom", "unsafe"),
        ),
    )


def without_consent_is_bridged() -> ConsentModel:
    """Consent running where L3 puts no bridge. Fails ax-consent-is-bridged only."""
    model = canonical_model()
    return replace(
        model,
        name="without-consent-is-bridged",
        consent=model.consent | {
            ("self-modeling-mind", "high-tom-mind", "given-provision"),
        },
    )


def without_rescission_is_never_covered() -> ConsentModel:
    """A provision that reaches the capacity to withdraw.

    THE STRUCTURE THAT PRICES RUNG 1. Everything else about consent survives
    here; what is gone is the one thing that made it a state a mind can leave.
    """
    return replace(
        canonical_model(),
        name="without-rescission-is-never-covered",
        coverage_of=(
            ("given-provision", "covered"),
            ("withheld-provision", "excluded"),
            ("rescinded-provision", "excluded"),
        ),
    )


def without_meta_consent_is_informed() -> ConsentModel:
    """Meta-consent on information that is not enough."""
    return replace(
        canonical_model(),
        name="without-meta-consent-is-informed",
        sufficient=frozenset(),
    )


def without_meta_consent_is_converged() -> ConsentModel:
    """Meta-consent on a response that does not converge."""
    return replace(
        canonical_model(),
        name="without-meta-consent-is-converged",
        converged_response=frozenset(),
    )


def without_meta_consent_is_bridged() -> ConsentModel:
    """Meta-consent between minds with no bridge between them.

    `sufficient` and `converged_response` are extended along with it, so that the
    structure fails the BRIDGE axiom and not the two conditioning it -- an
    independence model that failed three axioms would price none of them.
    """
    model = canonical_model()
    return replace(
        model,
        name="without-meta-consent-is-bridged",
        meta_consent=model.meta_consent | {
            ("self-modeling-mind", "high-tom-mind", "withheld-provision"),
        },
        sufficient=model.sufficient | {("self-modeling-mind", "withheld-provision")},
        converged_response=model.converged_response | {
            ("self-modeling-mind", "withheld-provision"),
        },
    )


def without_every_system_is_authored() -> ConsentModel:
    """A system its authority does not determine. AN UNAUTHORED FRAME.

    The closed system loses its authorship; the open one keeps it, so the layer's
    central derive still holds here and it is the AXIOM that is being priced and
    not the result. That separation is the point of the structure: it shows
    exactly how much of "there is no unauthored convergence" is carried by "there
    is no unauthored frame".
    """
    model = canonical_model()
    return replace(
        model,
        name="without-every-system-is-authored",
        hyper_consent=model.hyper_consent - {("inherited-practice", "closed-system")},
    )


def without_operation_is_minded() -> ConsentModel:
    """An operation reaching the space of a medium that is not a mind.

    `unconverged-medium` IS CONSCIOUS AND IS NOT A MIND, which is L3's own
    separation, so this structure operates on a conscious space with no mind in
    it -- the precise case `ax_operation_is_minded` exists to exclude.
    """
    model = canonical_model()
    return replace(
        model,
        name="without-operation-is-minded",
        operates=model.operates | {("op-governance", "unconverged-medium")},
    )


def without_operations_are_distinct() -> ConsentModel:
    """Identify the responsibility and authority constants, changing no carrier.

    Their two role labels remain distinct. The canonical carrier still contains
    both former values, but one is now unnamed; all other axioms keep holding.
    This mirrors the finite Lean single-field witness and is impossible in the
    earlier fixed-denotation Python encoding.
    """
    model = canonical_model()
    named = list(model.named_operations)
    named[1] = named[0]
    return replace(model, name="without-operations-are-distinct", named_operations=tuple(named))


def without_standing_is_from_responsibility() -> ConsentModel:
    """Standing over a frame with no responsibility for it.

    Fails ax-standing-is-from-responsibility only. `outside-stewardship` gains
    standing over `closed-system`, which it neither determines nor bears
    responsibility for, and no other axiom mentions standing, so nothing else
    notices. THIS IS WHAT THE SINGULARITY RULES OUT, AND ALL IT RULES OUT.
    """
    model = canonical_model()
    return replace(
        model,
        name="without-standing-is-from-responsibility",
        standing=model.standing | {("outside-stewardship", "closed-system")},
    )


def without_ultimate_good() -> ConsentModel:
    """A specification-safe, unrestrictive freedom provided and not the ultimate good."""
    return replace(
        canonical_model(),
        name="without-ultimate-good",
        ultimate_good=frozenset(),
    )


def without_unjustified_removal_is_negative() -> ConsentModel:
    """A removal with no justification at all, and no negative verdict."""
    return replace(
        canonical_model(),
        name="without-unjustified-removal-is-negative",
        net_negative=frozenset(),
    )


def without_continuation_is_recreation() -> ConsentModel:
    """A realm that continues without originating realms.

    A CONTINUATION THAT IS NOT A RECREATION -- existence persisting with nothing
    new formed. It is the structure that shows the third limit is about
    ORIGINATION and not about mere persistence.
    """
    model = canonical_model()
    return replace(
        model,
        name="without-continuation-is-recreation",
        recreates=model.recreates - {"deciding-program"},
    )


def without_ultimate_bad_is_cessation() -> ConsentModel:
    """A realm whose origination has stopped, and no ultimate bad."""
    return replace(
        canonical_model(),
        name="without-ultimate-bad-is-cessation",
        ultimate_bad=frozenset(),
    )


MODELS = (
    canonical_model,
    unconsented_model,
    guarded_model,
    unguarded_model,
)

INDEPENDENCE_MODELS = (
    without_consent_is_bridged,
    without_rescission_is_never_covered,
    without_meta_consent_is_informed,
    without_meta_consent_is_converged,
    without_meta_consent_is_bridged,
    without_every_system_is_authored,
    without_operation_is_minded,
    without_operations_are_distinct,
    without_standing_is_from_responsibility,
    without_ultimate_good,
    without_unjustified_removal_is_negative,
    without_continuation_is_recreation,
    without_ultimate_bad_is_cessation,
)

#: Axioms with NO independence model, and why each one has none.
#:
#: All thirteen now have a structure satisfying the other twelve and failing
#: exactly one. Keep this explicit table so a new unpriced axiom cannot hide.
#:
#: BEFORE CHECKPOINT 103, `ax-operations-are-distinct` checked a fixed module
#: constant and could not fail in Python. `named_operations` now carries the
#: denotations in each structure; `without_operations_are_distinct` identifies
#: two while preserving the carrier. The seven role labels remain fixed.
#:
#: AN EARLIER THIRTEENTH AXIOM WAS REMOVED rather than admitted here. See the
#: module docstring: `ax-meta-consent-infers-on-a-system` had no independence
#: model because it was an instance of `ax_every_system_is_authored`, and the
#: right response to that is deletion, not an entry in this table. The
#: thirteenth axiom now present, `ax-standing-is-from-responsibility`, is a
#: different one, and `without_standing_is_from_responsibility` prices it.
AXIOMS_WITHOUT_INDEPENDENCE_MODELS: tuple[tuple[str, str], ...] = ()


def consent_refuted_by(claim: str, verdict: Verdict, model: ConsentModel) -> str:
    """Report a refutation, and refuse to report one from a non-model.

    THE ONE GUARD THAT MATTERS at every layer of this package: a failure inside a
    structure that is not a model of the theory refutes nothing at all.
    """
    if not is_model(model):
        raise NotAConsentModel(
            f"{model.name} fails {', '.join(failed_axioms(model))}, so it refutes nothing"
        )
    if verdict.status is not Status.FAILS_IN_MODEL:
        raise ValueError(f"{claim} does not fail in {model.name}")
    return (
        f"{claim} is REFUTED: in the model {model.name}, "
        f"{verdict.note} (witness: {', '.join(verdict.witness)})"
    )
