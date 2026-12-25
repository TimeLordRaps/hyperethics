# Historical six-slot transition interface; not a current L2 point model.
"""Native six-will state and evidence-bound transitions.

This module implements the owner-form state

``W_a(t) = <P_a(t), N_a(t), F_a(t), I_a(t), V_a(t), R_a(t)>``

without identifying it with the operational derivative/coefficient view in
``hyperethics.will``.  The latter remains an ``ADOPTED_INTERFACE``.  In
particular, a protected direction is not silently made equal to a derivative,
an intrinsic invariant is not treated as an immutable program constant, and a
relational structure is not collapsed to one response coefficient.

The checker here establishes a small executable fact: an accepted change is
bound to one exact predecessor, changes the component named by its effect, and
records the before/after meanings in retained evidence.  It does *not* infer
morality, consciousness, free consent, or the true origin of a will.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass, replace
from enum import Enum
from typing import ClassVar, TypeAlias

from .legacy_will import LEGACY_WILL_SCHEMA, NativeComponent, NativeWill


def _nonempty(value: str, field: str) -> None:
    if type(value) is not str or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")


def _digest(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(encoded.encode("ascii")).hexdigest()


@dataclass(frozen=True, slots=True)
class Meaning:
    """A versioned meaning, not merely a stable field name."""

    definition_id: str
    semantic_version: str
    content_digest: str

    def __post_init__(self) -> None:
        _nonempty(self.definition_id, "definition_id")
        _nonempty(self.semantic_version, "semantic_version")
        _nonempty(self.content_digest, "content_digest")


class AdaptationTimescale(str, Enum):
    IMMEDIATE = "immediate"
    EPISODIC = "episodic"
    DEVELOPMENTAL = "developmental"


@dataclass(frozen=True, slots=True)
class ContextualAdaptation:
    """Variable will with environment, timescale, and self/social distinctions."""

    environment_id: str
    environment_version: str
    timescale: AdaptationTimescale
    self_adaptation: Meaning
    social_adaptation: Meaning
    self_representation: Meaning
    social_reception: Meaning

    def __post_init__(self) -> None:
        _nonempty(self.environment_id, "environment_id")
        _nonempty(self.environment_version, "environment_version")
        if type(self.timescale) is not AdaptationTimescale:
            raise TypeError("timescale must be an AdaptationTimescale")
        for name in (
            "self_adaptation",
            "social_adaptation",
            "self_representation",
            "social_reception",
        ):
            if type(getattr(self, name)) is not Meaning:
                raise TypeError(f"{name} must be a Meaning")


class RelationTarget(str, Enum):
    COMPONENT = "component"
    AGENT = "agent"
    HUMAN = "human"


@dataclass(frozen=True, slots=True, order=True)
class CoherenceRelation:
    """One named relation retained with its target class and meaning."""

    relation_id: str
    target_kind: RelationTarget
    target_id: str
    meaning: Meaning

    def __post_init__(self) -> None:
        _nonempty(self.relation_id, "relation_id")
        _nonempty(self.target_id, "target_id")
        if type(self.target_kind) is not RelationTarget:
            raise TypeError("target_kind must be a RelationTarget")
        if type(self.meaning) is not Meaning:
            raise TypeError("meaning must be a Meaning")
        if self.target_kind is RelationTarget.COMPONENT:
            try:
                NativeComponent(self.target_id)
            except ValueError as error:
                raise ValueError("component relation target must name a NativeComponent") from error


@dataclass(frozen=True, slots=True)
class RelationalWill:
    """Coherence among components and with agents/humans."""

    relations: tuple[CoherenceRelation, ...]

    def __post_init__(self) -> None:
        if type(self.relations) is not tuple or any(
            type(item) is not CoherenceRelation for item in self.relations
        ):
            raise TypeError("relations must be a tuple of CoherenceRelation values")
        identities = [(item.relation_id, item.target_kind, item.target_id) for item in self.relations]
        if len(identities) != len(set(identities)):
            raise ValueError("relational-will identities must be unique")

    def targets(self, kind: RelationTarget) -> tuple[str, ...]:
        if type(kind) is not RelationTarget:
            raise TypeError("kind must be a RelationTarget")
        return tuple(item.target_id for item in self.relations if item.target_kind is kind)


@dataclass(frozen=True, slots=True)
class WillIdentity:
    entity_id: str
    lineage_id: str
    source_revision: str

    def __post_init__(self) -> None:
        _nonempty(self.entity_id, "entity_id")
        _nonempty(self.lineage_id, "lineage_id")
        _nonempty(self.source_revision, "source_revision")


class WillEffect(str, Enum):
    HISTORICAL_EVIDENCE = "historical_evidence_update"
    PRESENT_DECISION = "present_decision"
    FUTURE_CONSTRAINT = "future_constraint_update"
    INVARIANT_REVISION = "invariant_revision"
    CONTEXTUAL_ADAPTATION = "contextual_adaptation"
    RELATIONAL_CHANGE = "relational_change"


EFFECT_COMPONENT: dict[WillEffect, NativeComponent] = {
    WillEffect.HISTORICAL_EVIDENCE: NativeComponent.EVIDENTIAL_PAST,
    WillEffect.PRESENT_DECISION: NativeComponent.LIVE_AGENCY,
    WillEffect.FUTURE_CONSTRAINT: NativeComponent.PROTECTED_DIRECTION,
    WillEffect.INVARIANT_REVISION: NativeComponent.CONSERVED_AGENCY,
    WillEffect.CONTEXTUAL_ADAPTATION: NativeComponent.CONTEXTUAL_ADAPTATION,
    WillEffect.RELATIONAL_CHANGE: NativeComponent.COHERENCE_RELATIONS,
}


WillValue: TypeAlias = Meaning | ContextualAdaptation | RelationalWill


@dataclass(frozen=True, slots=True)
class WillChange:
    """A proposal bound to an exact state and one declared effect."""

    proposal_id: str
    effect: WillEffect
    source_state_digest: str
    expected_before_digest: str
    replacement: WillValue
    actor_id: str
    authority_id: str
    evidence_digest: str

    def __post_init__(self) -> None:
        for name in (
            "proposal_id",
            "source_state_digest",
            "expected_before_digest",
            "actor_id",
            "authority_id",
            "evidence_digest",
        ):
            _nonempty(getattr(self, name), name)
        if type(self.effect) is not WillEffect:
            raise TypeError("effect must be a WillEffect")
        expected_type: type[object] = Meaning
        if self.effect is WillEffect.CONTEXTUAL_ADAPTATION:
            expected_type = ContextualAdaptation
        elif self.effect is WillEffect.RELATIONAL_CHANGE:
            expected_type = RelationalWill
        if type(self.replacement) is not expected_type:
            raise TypeError(f"{self.effect.value} replacement must be a {expected_type.__name__}")


@dataclass(frozen=True, slots=True)
class WillTransitionEvidence:
    proposal_id: str
    effect: WillEffect
    component: NativeComponent
    source_state_digest: str
    target_semantic_digest: str
    before_digest: str
    after_digest: str
    actor_id: str
    authority_id: str
    evidence_digest: str


@dataclass(frozen=True, slots=True)
class SixWillState:
    """One historical six-component state with identity and retained provenance."""

    schema: ClassVar[str] = LEGACY_WILL_SCHEMA

    identity: WillIdentity
    revision: int
    evidential_past: Meaning
    live_agency: Meaning
    protected_direction: Meaning
    conserved_agency: Meaning
    contextual_adaptation: ContextualAdaptation
    coherence_relations: RelationalWill
    provenance: tuple[WillTransitionEvidence, ...] = ()

    def __post_init__(self) -> None:
        if type(self.identity) is not WillIdentity:
            raise TypeError("identity must be a WillIdentity")
        if type(self.revision) is not int or self.revision < 0:
            raise ValueError("revision must be a nonnegative integer")
        for name in (
            "evidential_past",
            "live_agency",
            "protected_direction",
            "conserved_agency",
        ):
            if type(getattr(self, name)) is not Meaning:
                raise TypeError(f"{name} must be a Meaning")
        if type(self.contextual_adaptation) is not ContextualAdaptation:
            raise TypeError("contextual_adaptation must be ContextualAdaptation")
        if type(self.coherence_relations) is not RelationalWill:
            raise TypeError("coherence_relations must be RelationalWill")
        if type(self.provenance) is not tuple or any(
            type(item) is not WillTransitionEvidence for item in self.provenance
        ):
            raise TypeError("provenance must be a tuple of WillTransitionEvidence")

    def component(self, name: NativeComponent) -> WillValue:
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

    def native_view(self) -> NativeWill[WillValue]:
        """Project to the owner-form tuple; this is not the operational view."""
        return NativeWill(
            self.evidential_past,
            self.live_agency,
            self.protected_direction,
            self.conserved_agency,
            self.contextual_adaptation,
            self.coherence_relations,
        )

    @property
    def digest(self) -> str:
        return _digest(asdict(self))

    @property
    def semantic_digest(self) -> str:
        """Digest identity, revision, and all six meanings, excluding history."""
        return _digest(
            {
                "identity": asdict(self.identity),
                "revision": self.revision,
                "evidential_past": asdict(self.evidential_past),
                "live_agency": asdict(self.live_agency),
                "protected_direction": asdict(self.protected_direction),
                "conserved_agency": asdict(self.conserved_agency),
                "contextual_adaptation": asdict(self.contextual_adaptation),
                "coherence_relations": asdict(self.coherence_relations),
            }
        )


def value_digest(value: WillValue) -> str:
    if not isinstance(value, (Meaning, ContextualAdaptation, RelationalWill)):
        raise TypeError("value must be a native will value")
    return _digest(asdict(value))


def propose_change(
    state: SixWillState,
    *,
    proposal_id: str,
    effect: WillEffect,
    replacement: WillValue,
    actor_id: str,
    authority_id: str,
    evidence_digest: str,
) -> WillChange:
    """Construct a proposal bound to the exact current state and component value."""
    if type(state) is not SixWillState:
        raise TypeError("state must be a SixWillState")
    if type(effect) is not WillEffect:
        raise TypeError("effect must be a WillEffect")
    component = EFFECT_COMPONENT[effect]
    return WillChange(
        proposal_id=proposal_id,
        effect=effect,
        source_state_digest=state.digest,
        expected_before_digest=value_digest(state.component(component)),
        replacement=replacement,
        actor_id=actor_id,
        authority_id=authority_id,
        evidence_digest=evidence_digest,
    )


def apply_change(state: SixWillState, change: WillChange) -> SixWillState:
    """Apply one exact, non-stale effect and retain its actual before/after evidence."""
    if type(state) is not SixWillState or type(change) is not WillChange:
        raise TypeError("apply_change takes SixWillState and WillChange")
    if change.source_state_digest != state.digest:
        raise ValueError("change is not bound to this exact predecessor state")
    component = EFFECT_COMPONENT[change.effect]
    before = state.component(component)
    before_digest = value_digest(before)
    if change.expected_before_digest != before_digest:
        raise ValueError("change's expected component meaning is stale")
    after_digest = value_digest(change.replacement)

    field = {
        NativeComponent.EVIDENTIAL_PAST: "evidential_past",
        NativeComponent.LIVE_AGENCY: "live_agency",
        NativeComponent.PROTECTED_DIRECTION: "protected_direction",
        NativeComponent.CONSERVED_AGENCY: "conserved_agency",
        NativeComponent.CONTEXTUAL_ADAPTATION: "contextual_adaptation",
        NativeComponent.COHERENCE_RELATIONS: "coherence_relations",
    }[component]
    provisional = replace(state, revision=state.revision + 1, **{field: change.replacement})
    evidence = WillTransitionEvidence(
        proposal_id=change.proposal_id,
        effect=change.effect,
        component=component,
        source_state_digest=state.digest,
        target_semantic_digest=provisional.semantic_digest,
        before_digest=before_digest,
        after_digest=after_digest,
        actor_id=change.actor_id,
        authority_id=change.authority_id,
        evidence_digest=change.evidence_digest,
    )
    return replace(provisional, provenance=state.provenance + (evidence,))


@dataclass(frozen=True, slots=True)
class WillObservation:
    observer_id: str
    state_digest: str
    revision: int
    values: tuple[tuple[NativeComponent, WillValue], ...]


def observe_will(
    state: SixWillState,
    *,
    observer_id: str,
    components: tuple[NativeComponent, ...],
) -> WillObservation:
    """Return an explicit projection, retaining observer and source-state identity."""
    if type(state) is not SixWillState:
        raise TypeError("state must be a SixWillState")
    _nonempty(observer_id, "observer_id")
    if type(components) is not tuple or any(type(item) is not NativeComponent for item in components):
        raise TypeError("components must be a tuple of NativeComponent values")
    if len(components) != len(set(components)):
        raise ValueError("observation components must be unique")
    return WillObservation(
        observer_id=observer_id,
        state_digest=state.digest,
        revision=state.revision,
        values=tuple((component, state.component(component)) for component in components),
    )
