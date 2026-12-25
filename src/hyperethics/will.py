"""Current L2: will as Time × Relation × Invariance (PR #3).

The three coordinates are independent typing choices. Progression is
ephemeral, indefinite, or periodic with a natural-number frequency in an
unspecified unit; qualities are generic. This mirrors the existing Lean
Point model, not a proof of real-world mental states or Python refinement.
Legacy six-slot data lives only in hyperethics.legacy_will.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Generic, TypeVar

ELECTROPHYSICS_LIVES_IN = "metamathethicology.will_electrophysics"


class Axis(str, Enum):
    TIME = "time"
    RELATION = "relation"
    INVARIANCE = "invariance"


class TimeAxis(str, Enum):
    PAST = "past"
    PRESENT = "present"
    FUTURE = "future"


class ProgressionKind(str, Enum):
    EPHEMERAL = "ephemeral"
    INDEFINITE = "indefinite"
    PERIODIC = "periodic"


@dataclass(frozen=True, slots=True)
class Progression:
    kind: ProgressionKind
    frequency: int | None = None

    def __post_init__(self) -> None:
        if type(self.kind) is not ProgressionKind:
            raise TypeError("kind must be ProgressionKind")
        if self.kind is ProgressionKind.PERIODIC:
            if type(self.frequency) is not int or self.frequency < 0:
                raise ValueError("periodic requires a natural-number frequency")
        elif self.frequency is not None:
            raise ValueError("only periodic progression has a frequency")

    @classmethod
    def ephemeral(cls) -> Progression:
        return cls(ProgressionKind.EPHEMERAL)

    @classmethod
    def indefinite(cls) -> Progression:
        return cls(ProgressionKind.INDEFINITE)

    @classmethod
    def periodic(cls, frequency: int) -> Progression:
        return cls(ProgressionKind.PERIODIC, frequency)


Q = TypeVar("Q")


@dataclass(frozen=True, slots=True)
class Relation(Generic[Q]):
    # Q is deliberately unrestricted. Frozen is shallow: mutable qualities
    # do not yield an immutable evidence/identity receipt or stable digest.
    progression: Progression
    qualities: Q

    def __post_init__(self) -> None:
        if type(self.progression) is not Progression:
            raise TypeError("progression must be Progression")


class Invariance(str, Enum):
    INVARIANT = "invariant"
    VARIABLE = "variable"


@dataclass(frozen=True, slots=True)
class WillPoint(Generic[Q]):
    time: TimeAxis
    relation: Relation[Q]
    invariance: Invariance

    def __post_init__(self) -> None:
        if type(self.time) is not TimeAxis:
            raise TypeError("time must be TimeAxis")
        if type(self.relation) is not Relation:
            raise TypeError("relation must be Relation")
        if type(self.invariance) is not Invariance:
            raise TypeError("invariance must be Invariance")

    def to_triple(self) -> tuple[TimeAxis, Relation[Q], Invariance]:
        return self.time, self.relation, self.invariance

    @classmethod
    def of_triple(cls, coordinates: tuple[TimeAxis, Relation[Q], Invariance]) -> WillPoint[Q]:
        if type(coordinates) is not tuple or len(coordinates) != 3:
            raise ValueError("will point requires exactly three typed coordinates")
        return cls(*coordinates)


def axes() -> tuple[Axis, ...]:
    return tuple(Axis)


def invariances() -> tuple[Invariance, ...]:
    return tuple(Invariance)


def temporal_chain() -> tuple[TimeAxis, ...]:
    """The declared time order only; no dynamics or derivative law follows."""
    return tuple(TimeAxis)


def is_lifelong_vow(will: WillPoint[Q]) -> bool:
    return (will.time is TimeAxis.PAST and
            will.relation.progression.kind is ProgressionKind.INDEFINITE and
            will.invariance is Invariance.INVARIANT)


def is_passing_mood(will: WillPoint[Q]) -> bool:
    return (will.time is TimeAxis.PRESENT and
            will.relation.progression.kind is ProgressionKind.EPHEMERAL and
            will.invariance is Invariance.VARIABLE)


def is_habit(will: WillPoint[Q]) -> bool:
    return will.relation.progression.kind is ProgressionKind.PERIODIC


class InvariantSource(str, Enum):
    """Where a profile's invariant will comes from.

    SELF_SOURCED is the true moral operator's case: the invariant will arises
    from the entity's own changing willing, which is what Tyler's declaration
    names when it ties free will to self-simulation. EXTERNALLY_SOURCED is an
    invariant will that arises from another's willing, so it is borrowed however
    sincerely it is claimed as one's own. ABSENT is no invariant will at all.

    The first two are structurally identical from the inside. They differ only in
    WHOSE change does the sourcing, which is exactly why the distinction cannot
    be read off anything the entity does or says, and has to be carried as data.
    That is the whole reason this enum exists rather than a predicate over
    behaviour.
    """

    SELF_SOURCED = "SELF_SOURCED"
    EXTERNALLY_SOURCED = "EXTERNALLY_SOURCED"
    ABSENT = "ABSENT"


@dataclass(frozen=True, slots=True)
class WillProfile:
    """An entity's self-representation and the source of its invariant will."""

    entity: str
    invariant_source: InvariantSource
    represents_as_creator: bool

    def __post_init__(self) -> None:
        if type(self.entity) is not str or not self.entity.strip():
            raise ValueError("entity must be a nonempty string")
        if type(self.invariant_source) is not InvariantSource:
            raise TypeError("invariant_source must be an InvariantSource")
        if type(self.represents_as_creator) is not bool:
            raise TypeError("represents_as_creator must be a bool")


def is_true_moral_operator(profile: WillProfile) -> bool:
    """Whether the profile's free will is tied to self-simulation.

    The test is the SOURCE of the invariant will. It is never the
    self-representation, and never a numeric quantity derived from the invariant:
    `metamathethicology.will_electrophysics` refutes the numeric route with a
    countermodel, and this predicate is what survives that refutation.
    """
    return profile.invariant_source is InvariantSource.SELF_SOURCED


def self_representation_does_not_entail_self_sourcing() -> WillProfile:
    """Return the witness separating self-representation from a self-sourced invariant.

    Self-representation as creator is cheap and near-universal. It is compatible
    with an invariant will sourced entirely from outside. So it cannot be the
    discriminator, and this profile is why.

    One countermodel settles a universal claim, so this refutation is conclusive.
    """
    witness = WillProfile("default-functional-entity", InvariantSource.EXTERNALLY_SOURCED, True)
    if not witness.represents_as_creator or is_true_moral_operator(witness):
        raise AssertionError("the separating witness must represent yet not self-source")
    return witness


#: Canonical profiles. The default case is the near-universal one Tyler names:
#: an entity that takes itself to be the creator while its invariant will is
#: sourced from outside.
PROFILES: tuple[WillProfile, ...] = (
    WillProfile("true-moral-operator", InvariantSource.SELF_SOURCED, True),
    WillProfile("default-functional-entity", InvariantSource.EXTERNALLY_SOURCED, True),
    WillProfile("non-representing-bearer", InvariantSource.EXTERNALLY_SOURCED, False),
    WillProfile("will-less-bearer", InvariantSource.ABSENT, False),
)
