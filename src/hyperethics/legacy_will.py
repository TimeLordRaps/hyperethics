"""Legacy six-slot will interface, retained only to reproduce pre-2026-12-13 data.

The active L2 is Time × Relation × Invariance. No automatic conversion from
this schema supplies a point, derivative model, causal law, or moral standing.
Use this module explicitly for historical records only.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import Generic, TypeVar

LEGACY_WILL_SCHEMA = "six-component-pre-2026-12-13"

class Component(str, Enum):
    """Historical six-component schema (retired 2026-12-13).

    USER-DECLARED (Tyler Roost): will splits into past, present, future,
    relational (social relation to other agents), invariant, and variable.
    """

    PAST = "past"
    PRESENT = "present"
    FUTURE = "future"
    RELATIONAL = "relational"
    INVARIANT = "invariant"
    VARIABLE = "variable"


class NativeComponent(str, Enum):
    """The owner-form six-will taxonomy.

    This is deliberately a different type from :class:`Component`.  The latter
    is the operational L1 tensor; these are the six semantic obligations the
    tensor is being used to represent.  The correspondence below is adopted at
    the interface and is not an identity theorem.
    """

    EVIDENTIAL_PAST = "evidential_past"
    LIVE_AGENCY = "live_agency"
    PROTECTED_DIRECTION = "protected_direction"
    CONSERVED_AGENCY = "conserved_agency"
    CONTEXTUAL_ADAPTATION = "contextual_adaptation"
    COHERENCE_RELATIONS = "coherence_relations"


@dataclass(frozen=True, slots=True)
class WillCorrespondence:
    """One explicit, non-equational interface correspondence."""

    native: NativeComponent
    operational: Component
    status: str
    rationale: str

    def __post_init__(self) -> None:
        if self.status != "ADOPTED_INTERFACE":
            raise ValueError("will correspondence status must be ADOPTED_INTERFACE")
        if type(self.native) is not NativeComponent or type(self.operational) is not Component:
            raise TypeError("will correspondence endpoints must use their declared enum types")
        if type(self.rationale) is not str or not self.rationale.strip():
            raise ValueError("will correspondence needs a rationale")


WILL_CONCORDANCE: tuple[WillCorrespondence, ...] = (
    WillCorrespondence(NativeComponent.EVIDENTIAL_PAST, Component.PAST,
                       "ADOPTED_INTERFACE", "accumulated evidence is the retained past"),
    WillCorrespondence(NativeComponent.LIVE_AGENCY, Component.PRESENT,
                       "ADOPTED_INTERFACE", "present rate is the live exercise of agency"),
    WillCorrespondence(NativeComponent.PROTECTED_DIRECTION, Component.FUTURE,
                       "ADOPTED_INTERFACE", "future rate represents the protected attractor"),
    WillCorrespondence(NativeComponent.CONSERVED_AGENCY, Component.INVARIANT,
                       "ADOPTED_INTERFACE", "the invariant coefficient constrains self-change"),
    WillCorrespondence(NativeComponent.CONTEXTUAL_ADAPTATION, Component.VARIABLE,
                       "ADOPTED_INTERFACE", "the driving input carries contextual variation"),
    WillCorrespondence(NativeComponent.COHERENCE_RELATIONS, Component.RELATIONAL,
                       "ADOPTED_INTERFACE", "the relational coefficient links other agents"),
)


def operational_component(native: NativeComponent) -> Component:
    """Return the adopted operational representative of one native component."""
    if type(native) is not NativeComponent:
        raise TypeError("operational_component takes a NativeComponent")
    return next(item.operational for item in WILL_CONCORDANCE if item.native is native)


T = TypeVar("T")


@dataclass(frozen=True, slots=True)
class NativeWill(Generic[T]):
    """A typed owner-form will ``<P,N,F,I,V,R>`` without numeric assumptions."""

    evidential_past: T
    live_agency: T
    protected_direction: T
    conserved_agency: T
    contextual_adaptation: T
    coherence_relations: T

    def component(self, name: NativeComponent) -> T:
        if type(name) is not NativeComponent:
            raise TypeError("component takes a NativeComponent")
        return {
            NativeComponent.EVIDENTIAL_PAST: self.evidential_past,
            NativeComponent.LIVE_AGENCY: self.live_agency,
            NativeComponent.PROTECTED_DIRECTION: self.protected_direction,
            NativeComponent.CONSERVED_AGENCY: self.conserved_agency,
            NativeComponent.CONTEXTUAL_ADAPTATION: self.contextual_adaptation,
            NativeComponent.COHERENCE_RELATIONS: self.coherence_relations,
        }[name]


def operational_view(will: NativeWill[T]) -> dict[Component, T]:
    """Expose the adopted view without equating either taxonomy."""
    if not isinstance(will, NativeWill):
        raise TypeError("operational_view takes a NativeWill")
    return {item.operational: will.component(item.native) for item in WILL_CONCORDANCE}


class Role(str, Enum):
    """How a component enters a will.

    This is the layer's structural claim about the tensor, and it is will-native:
    the six components do not all play the same part. Three of them are what a
    will is DOING; two are dispositions governing how it responds; one is what it
    is responding to. Nothing electrical is needed to say this, and saying it is
    what makes an electrical reading available to a field that wants one.
    """

    STATE = "state"
    COEFFICIENT = "coefficient"
    DRIVING = "driving"


#: Each component's role. STATE for the temporal three, COEFFICIENT for the two
#: dispositions, DRIVING for the one applied term.
ROLE_OF: dict[Component, Role] = {
    Component.PAST: Role.STATE,
    Component.PRESENT: Role.STATE,
    Component.FUTURE: Role.STATE,
    Component.RELATIONAL: Role.COEFFICIENT,
    Component.INVARIANT: Role.COEFFICIENT,
    Component.VARIABLE: Role.DRIVING,
}


def role_of(component: Component) -> Role:
    """The declared role of a component."""
    if type(component) is not Component:
        raise TypeError("role_of takes a Component")
    return ROLE_OF[component]


def components_with_role(role: Role) -> tuple[Component, ...]:
    """Every component playing a given role, in declaration order."""
    if type(role) is not Role:
        raise TypeError("components_with_role takes a Role")
    return tuple(c for c in Component if ROLE_OF[c] is role)


def temporal_chain() -> tuple[Component, ...]:
    """The historical three temporal slots, in old declared order.

    This is the layer's one non-stipulated structural claim. Past, present and
    future are not three separately posited components: given accumulated will,
    the present is its rate of change and the future is the rate of change of
    that. They are the three derivatives of a single accumulating quantity, and
    that is why they are ordered rather than merely listed.

    The claim is made here, about will, and owes nothing to any other field. A
    field that reads this chain onto a physical state chain is borrowing THIS,
    not supplying it.
    """
    return (Component.PAST, Component.PRESENT, Component.FUTURE)


# ---------------------------------------------------------------------------
# The moral-operator discriminator.
# ---------------------------------------------------------------------------
