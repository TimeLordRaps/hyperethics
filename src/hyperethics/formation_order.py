"""FRAME: partial degrees and temporal comparisons on declared aspects.

The ordering compares sets of affected aspects, not amounts of suffering or
human worth. The aspect meanings and comparability finding are assumptions.
Unknown membership ranges over both possibilities; conflict is not an unknown
completion. See docs/innocence_and_formation.md for the semantic boundaries.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from .formation import (
    Evidence,
    EvidenceState,
    History,
    _all,
    _json_value,
    _position,
    assess_history,
)
from .ground import _name
from .will import WillProfile


@dataclass(frozen=True, slots=True)
class Aspect:
    """A named, defined comparison criterion; no physical unit or weight."""

    key: str
    definition: str

    def __post_init__(self) -> None:
        _name(self.key, "aspect key")
        _name(self.definition, "aspect definition")


Findings = tuple[tuple[str, Evidence], ...]


def _axis(findings: Findings, keys: set[str], name: str) -> None:
    if type(findings) is not tuple:
        raise TypeError(f"{name} must be a tuple of findings")
    seen = set()
    for pair in findings:
        if type(pair) is not tuple or len(pair) != 2:
            raise TypeError(f"{name} must contain key/evidence pairs")
        key, finding = pair
        _name(key, f"{name} key")
        if key in seen or key not in keys:
            raise ValueError(f"{name} has a duplicate or unknown aspect: {key}")
        if type(finding) is not Evidence:
            raise TypeError(f"{name} values must be Evidence")
        seen.add(key)
    if seen != keys:
        raise ValueError(f"{name} must explicitly cover every declared aspect")


@dataclass(frozen=True, slots=True)
class Snapshot:
    """A position in a history, with separately supplied aspect findings.

    corruption concerns current corruption by unnecessary authority-induced
    chaos for each aspect; exposure concerns encountering that chaos in that
    aspect. Exposure need not corrupt. Neither is read off a will's source.
    Optional will observations must bind the existing entity-to-medium seam.
    """

    history: History
    position: int
    aspects: tuple[Aspect, ...]
    corruption: Findings
    exposure: Findings
    will_profile: WillProfile | None = None

    def __post_init__(self) -> None:
        if type(self.history) is not History:
            raise TypeError("history must be a History")
        _position(self.position)
        if (type(self.aspects) is not tuple or not self.aspects
                or any(type(a) is not Aspect for a in self.aspects)):
            raise TypeError("aspects must be a nonempty tuple of Aspect values")
        keys = {a.key for a in self.aspects}
        if len(keys) != len(self.aspects):
            raise ValueError("duplicate aspect keys")
        _axis(self.corruption, keys, "corruption")
        _axis(self.exposure, keys, "exposure")
        if self.will_profile is not None:
            if type(self.will_profile) is not WillProfile:
                raise TypeError("will_profile must be a WillProfile or None")
            mind_model = self.history.base.base
            if self.will_profile.entity not in mind_model.base.entities:
                raise ValueError("will profile must name an existing entity")
            if mind_model.medium(self.will_profile.entity) != self.history.subject:
                raise ValueError("will profile entity has a different medium from this subject")


@dataclass(frozen=True, slots=True)
class Comparison:
    """Comparability evidence bound to the exact pair, not inferred from labels."""

    left: Snapshot
    right: Snapshot
    basis: Evidence

    def __post_init__(self) -> None:
        if type(self.left) is not Snapshot or type(self.right) is not Snapshot:
            raise TypeError("left and right must be Snapshots")
        if type(self.basis) is not Evidence:
            raise TypeError("basis must be Evidence about this exact pair")
        if frozenset(self.left.aspects) != frozenset(self.right.aspects):
            raise ValueError("comparison requires identical declared aspect meanings")


class Order(str, Enum):
    LESS_AFFECTED = "LESS_AFFECTED"
    MORE_AFFECTED = "MORE_AFFECTED"
    EQUAL = "EQUAL"
    INCOMPARABLE = "INCOMPARABLE"
    UNKNOWN = "UNKNOWN"
    CONFLICTED = "CONFLICTED"
    NOT_COMPARABLE = "NOT_COMPARABLE"

    def __bool__(self) -> bool:
        raise TypeError("Order has no truth value; compare it explicitly")


@dataclass(frozen=True, slots=True)
class AxisOrder:
    order: Order
    possible: tuple[Order, ...] = ()

    def __bool__(self) -> bool:
        raise TypeError("AxisOrder has no truth value")


@dataclass(frozen=True, slots=True)
class ComparisonResult:
    comparison: Comparison
    corruption: AxisOrder
    exposure: AxisOrder

    def __bool__(self) -> bool:
        raise TypeError("ComparisonResult has no truth value")


def _compare_axis(left: Findings, right: Findings) -> AxisOrder:
    """Exact completion semantics in linear time and at most four live states.

    Each state records whether any left-only and right-only member exists.
    This avoids enumerating exponentially many full sets. Unknown memberships
    are independent here; dependence between aspect findings is not modeled.
    """
    if any(e.state is EvidenceState.CONFLICTED for _, e in left + right):
        return AxisOrder(Order.CONFLICTED)
    choices = {
        EvidenceState.SUPPORTED: (True,), EvidenceState.REFUTED: (False,),
        EvidenceState.UNKNOWN: (False, True),
    }
    rhs = dict(right)
    flags = {(False, False)}
    for key, finding in left:
        flags = {
            (has_left or (lhs and not rhs_value), has_right or (rhs_value and not lhs))
            for has_left, has_right in flags
            for lhs in choices[finding.state] for rhs_value in choices[rhs[key].state]
        }
    meaning = {
        (False, False): Order.EQUAL, (True, False): Order.MORE_AFFECTED,
        (False, True): Order.LESS_AFFECTED, (True, True): Order.INCOMPARABLE,
    }
    possible = tuple(sorted((meaning[flag] for flag in flags), key=lambda o: o.value))
    return AxisOrder(possible[0] if len(possible) == 1 else Order.UNKNOWN, possible)


def _same_coordinate(left: Findings, right: Findings) -> AxisOrder:
    """One unknown membership cannot vary independently of itself."""
    rhs = dict(right)
    for key, finding in left:
        states = {finding.state, rhs[key].state}
        if (EvidenceState.CONFLICTED in states
                or states == {EvidenceState.SUPPORTED, EvidenceState.REFUTED}):
            return AxisOrder(Order.CONFLICTED)
    return AxisOrder(Order.EQUAL, (Order.EQUAL,))


def compare_snapshots(comparison: Comparison) -> ComparisonResult:
    if type(comparison) is not Comparison:
        raise TypeError("comparison must be a Comparison")
    gates = {
        EvidenceState.UNKNOWN: Order.UNKNOWN,
        EvidenceState.CONFLICTED: Order.CONFLICTED,
        EvidenceState.REFUTED: Order.NOT_COMPARABLE,
    }
    if comparison.basis.state in gates:
        result = AxisOrder(gates[comparison.basis.state])
        return ComparisonResult(comparison, result, result)
    algorithm = _compare_axis
    if (comparison.left.history == comparison.right.history
            and comparison.left.position == comparison.right.position):
        algorithm = _same_coordinate
    return ComparisonResult(
        comparison,
        algorithm(comparison.left.corruption, comparison.right.corruption),
        algorithm(comparison.left.exposure, comparison.right.exposure),
    )


def _history_consistency(snapshot: Snapshot) -> EvidenceState:
    """One-way contradiction check; absence of contradiction is not agreement."""
    if (assess_history(snapshot.history).innocence is EvidenceState.SUPPORTED
            and any(e.state is EvidenceState.SUPPORTED for _, e in snapshot.corruption)):
        return EvidenceState.CONFLICTED
    return EvidenceState.UNKNOWN


def trajectory_report(comparison: Comparison) -> dict[str, object]:
    """Separate current state, local restoration and the unaltered history.

    A restoration is an observed transition on one declared aspect, not a
    treatment outcome, causal explanation, or deletion of historical effects.
    """
    result = compare_snapshots(comparison)
    before, after = comparison.left, comparison.right
    if before.history != after.history:
        raise ValueError("a trajectory must use the same exact history")
    if before.position >= after.position:
        raise ValueError("the first snapshot must be earlier than the second")
    old, new = dict(before.corruption), dict(after.corruption)
    restored = []
    acquired = []
    if comparison.basis.state is EvidenceState.SUPPORTED:
        for key in sorted(old):
            if old[key].state is EvidenceState.SUPPORTED and new[key].state is EvidenceState.REFUTED:
                restored.append(key)
            if old[key].state is EvidenceState.REFUTED and new[key].state is EvidenceState.SUPPORTED:
                acquired.append(key)
    complement = {
        EvidenceState.SUPPORTED: EvidenceState.REFUTED,
        EvidenceState.REFUTED: EvidenceState.SUPPORTED,
        EvidenceState.UNKNOWN: EvidenceState.UNKNOWN,
        EvidenceState.CONFLICTED: EvidenceState.CONFLICTED,
    }
    current = _all(tuple(complement[e.state] for _, e in after.corruption))
    will_changed = EvidenceState.UNKNOWN
    if (comparison.basis.state is EvidenceState.SUPPORTED
            and before.will_profile is not None and after.will_profile is not None):
        if before.will_profile.entity != after.will_profile.entity:
            raise ValueError("will trajectory must refer to the same entity")
        will_changed = (EvidenceState.SUPPORTED
                        if before.will_profile.invariant_source != after.will_profile.invariant_source
                        else EvidenceState.REFUTED)
    preservation = assess_history(after.history).innocence
    consistency = EvidenceState.UNKNOWN
    if EvidenceState.CONFLICTED in (_history_consistency(before), _history_consistency(after)):
        consistency = EvidenceState.CONFLICTED
    return {
        "classification": "FRAME", "comparison": _json_value(comparison),
        "corruption_order": result.corruption.order.value,
        "possible_corruption_orders": [o.value for o in result.corruption.possible],
        "exposure_order": result.exposure.order.value,
        "restored_aspects": restored, "newly_corrupted_aspects": acquired,
        "current_uncorrupted": current.value,
        "historical_preservation": preservation.value,
        "history_consistency": consistency.value,
        "invariant_source_changed": will_changed.value,
        "causal_explanation": "UNKNOWN", "net_order": "UNKNOWN",
        "limits": (
            "Current state concerns only declared aspects at this position. Historical preservation "
            "concerns the whole history scope; source observations do not establish causes or worth."
        ),
    }
